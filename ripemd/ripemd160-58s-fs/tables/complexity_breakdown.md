# Step-by-Step Complexity Decomposition and Feed-Forward Verification (58-Step RIPEMD-160)

This note details the zero-uncharged-step complexity model and exact 5-word feed-forward cancellation for the 58-step RIPEMD-160 free-start collision in [abstract_58step_ripemd160_fs_practical_collision.md](../abstract_58step_ripemd160_fs_practical_collision.md).

## 1. Attack Structure and Cost Model

The attack uses a single-word message difference $\Delta m_{13} = +2^{16} \pmod{2^{32}}$ and a 4-word chaining-value difference $\Delta CV = (\texttt{ffffffb8}, \texttt{fdfffffe}, \texttt{fffffffc}, \texttt{00000000}, \texttt{fffffffc}) \pmod{2^{32}}$ chosen to align four twisted feed-forward tail-convolution modes simultaneously ($+0.807$ bits over the single dominant mode $2^{-45.307}$). Stage 1 fixes $(CV_1, CV_2)$ and 12 message words $\{m_0, \dots, m_7, m_9, m_{11}, m_{13}, m_{14}\}$ so that $L[0..7]$ and $R[0..9]$ follow a sparse signed prefix with 18 free bits in $Y_{10}$. Stage 2 searches the 4 remaining message words $\{m_8, m_{10}, m_{12}, m_{15}\}$ by inverting the inner loop to place $m_{15}$ (entering at $R[10]$) outside $m_{12}$ (entering at $R[15]$):

1. **Phase 0 (Setup per $(CV, m_8, m_{10})$ slice, 100% charged)**:
   - *Stage 0a*: Filter all $2^{18}$ $Y_{10}$-pinned $m_{15}$ candidates through $R[10..14]$ against the required state difference $\Delta R[14]$ ($A_{\mathrm{alive}} = 485$ surviving $m_{15}$ values).
   - *Stage 0b*: Run a disjoint 1,024-trial micro-probe per surviving $m_{15}$ to select the top-$K$ ($K = 48$, top 10%) hottest $m_{15}$ values and extract per-$m_{15}$ 100%-locked $Y_{15}$ bits.
   - *Stage 0c*: Enumerate $L[12..14]$-valid $m_{12}$ values ($2^{25.04}$ per $m_{10}$) once per $m_{10}$ in L3-resident chunks (peak memory $M_{\mathrm{peak}} = 0.50\text{ MiB}$, amortized cost $s_{0c} = 24.0 / K$).
2. **Phase 1 (Inner loop per `(kept m_15, valid m_12)` pair)**:
   - *Stage 1a*: Evaluate $R[15]$ on $M_1$ alone (1 branch step), check the 100%-locked $Y_{15}$ bits, and abort failing candidates before computing $M_2$ at $R[15]$ or $R[16..21]$; survivors pass through lossless $\Delta Y[15..19]$ early abort ($c_{\mathrm{EA}} = 1.608$ branch steps, 0 missed hits).
   - *Stage 1b*: Evaluate $L[15..18]$ only on $R[15..21]$ middle-zero hits ($8.0\,p_{R15..21}$).
   - *Stage 1c*: Evaluate the full 58-step pair only on full dual-branch middle-zero hits ($4r\,p_{\mathrm{FULL}}$ with $r = 58$).

Under middle-tail independence, the per-pair branch-step cost $S_{\mathrm{pair}}$, expected inner-pair count $N_{\mathrm{pairs}}$, and total equivalent 58-step compressions $T_{\mathrm{eq}}$ ($2r = 116$ branch steps per compression) are:

$$
S_{\mathrm{pair}} = s_{0a} + s_{0b} + s_{0c} + c_{\mathrm{EA}} + 8.0\,p_{R15..21} + 232\,p_{\mathrm{FULL}},
\qquad
N_{\mathrm{pairs}} = \frac{1}{p_{\mathrm{tail}}\,p_{\mathrm{FULL}}},
\qquad
T_{\mathrm{eq}} = T_{\mathrm{pre}} + \frac{S_{\mathrm{pair}}}{116}\,N_{\mathrm{pairs}}.
$$

## 2. Quantitative Parameters for 58-Step RIPEMD-160

| Parameter | Value | Notes |
| :--- | :---: | :--- |
| Attacked steps $r$ | **58** (72.5% of 80) | Step 1 to step 58, full 160-bit feed-forward |
| Message / CV difference | $\Delta m_{13} = +2^{16}$, 4 active $CV$ words | Active $CV$ indices $\{0, 1, 2, 4\}$ |
| Tail cancellation probability $\log_2 p_{\mathrm{tail}}$ | $-44.50$ | 4-pair twisted-FF convolution ($-45.307$ single mode, $+0.807$ bit gain) |
| Dual-branch middle-zero probability $\log_2 p_{\mathrm{FULL}}$ | $-10.09$ | Top-10% operating point ($K = 48$ of $A = 485$; $p_{R15..21} = 2^{-6.45}$, $p_{L15..18} = 2^{-3.64}$) |
| Amortized branch steps per inner pair $S_{\mathrm{pair}}$ | $2.54$ | Includes 100% of Stages 0a–0c and 1a–1c ($c_{\mathrm{EA}} = 1.608$) |
| Expected inner pairs $\log_2 N_{\mathrm{pairs}}$ | $54.59$ | $\approx 2.7 \times 10^{16}$ inner pairs |
| Stage-1 prefix search cost $\log_2 T_{\mathrm{pre}}$ | $42.42$ | Stage-1 DoF required / surplus: $24.42 / 30.89$ bits |
| **Total work $\log_2 T_{\mathrm{eq}}$ ($Y_{15}$ 1-step EA)** | **$49.09$** | Equivalent 58-step compressions |
| Exact 16-bit half-word MitM (no EA) | $50.02$ | $100\%$ recall, $p_{\mathrm{FULL}} = 2^{-8.34}$, $M_{\mathrm{peak}} = 1.00\text{ MiB}$ |
| Conservative total work (no EA, no MitM) | $51.66$ | Full inner-pair scan without early abort |
| Peak algorithm memory $M_{\mathrm{peak}}$ | $0.50\text{ MiB}$ ($1.00\text{ MiB}$ MitM) | L3-resident chunking |

## 3. Exact 5-Word Feed-Forward Cancellation of the Verified Witness

The certified 58-step colliding pair maintains exact zero state differences throughout the 25-step middle window in both branches ($\Delta X_{14..43} = 0$, $\Delta Y_{17..46} = 0$; 23 active left steps and 20 active right steps) and lands on the dominant twisted-FF convolution mode $\Delta R_{\mathrm{end}} = (\texttt{00000000}, \texttt{00000000}, \texttt{00000000}, \texttt{fff80000}, \texttt{00000000})$:

| Output word | CV term | Left term | Right term | $\Delta h$ | $\Delta L$ | $\Delta R$ | Sum ($\bmod\,2^{32}$) |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| $h_0'$ | $h_1$ | $X_{56}$ | $Y_{55} \lll 10$ | `fdfffffe` | `02080002` | `fff80000` | `00000000` |
| $h_1'$ | $h_2$ | $X_{55} \lll 10$ | $Y_{54} \lll 10$ | `fffffffc` | `00000004` | `00000000` | `00000000` |
| $h_2'$ | $h_3$ | $X_{54} \lll 10$ | $Y_{53} \lll 10$ | `00000000` | `00000000` | `00000000` | `00000000` |
| $h_3'$ | $h_4$ | $X_{53} \lll 10$ | $Y_{57}$ | `fffffffc` | `00000004` | `00000000` | `00000000` |
| $h_4'$ | $h_0$ | $X_{57}$ | $Y_{56}$ | `ffffffb8` | `00000048` | `00000000` | `00000000` |
