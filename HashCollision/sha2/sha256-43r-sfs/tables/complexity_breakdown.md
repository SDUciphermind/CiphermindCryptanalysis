# Table 2. Construction and computational cost

[Main report](../abstract_43r_sha256_sfs_practical_collision.md) · [Experimental data](experimental_validation.md) · [Release summary](../evidence/sha256_43step_sfs_collision_summary.md)

The measurements below cover the verified 43-round run on a single local NVIDIA GeForce RTX 3060 GPU (8 GB VRAM, OpenCL 3.0 JIT, calibrated single-eval throughput $1.116\times 10^9\,E_{42}/\text{s} = 7.324\times 10^8\,E_{64}/\text{s} = 2^{29.45}\,E_{64}/\text{s}$). Peak GPU memory stayed below 0.6 GiB.

| Stage | Work and output | Device | Model work ($E_{43}$) | Elapsed time |
| --- | --- | --- | ---: | ---: |
| 0. Schedule & tail prep | Certified $K$-shifted $L=10$ tail ($k=31$, $\dim_{19}=26$) + $\mathrm{SUM}=74/96$ schedule | CPU | $< 2^{24}$ | 10.3 s |
| 1+2. Triple-word closure | Pinned $C_{\mathrm{inv}}(\mathrm{hw}=14)$ $j=12$ + 20 B register-only 160-state carry-DP ($P_{\mathrm{cl}}=2^{-22.05}$, 1,960 closures) | 1 RTX 3060 | $2^{33.84}$ | ~16 s |
| 3. 4-step backward cascade | `EQ-A` prefilter (1,587 roots) + 4 acyclic GPU steps $j=9..6$ (147.2 B/s) + CPU $j=5,4$ multi-sols | 1 RTX 3060 | $2^{37.55}$ | ~216 s |
| 4A. Mega-Leaf & Stage-5A | `ALL-Δσ₁(W_18)` scanner (158–224 survs/leaf) + $312\times$ algebraic $r=20$ prefilter (96 leaves) | 1 RTX 3060 | $2^{35.65}$ | ~56 s |
| 4B. Filtered tail search | 10-round tail $[19..28] \to S_{29}=S'_{29}$ ($6.84\times 10^{12}$ equiv trials vs. $6.87\times 10^{12}$ expected) | 1 RTX 3060 | $2^{32.10}$ | ~6 s |
| 5. Independent check | Standalone zero-import verification of all 43 rounds, feed-forward and 44-round boundary | CPU | negligible | < 1 s |
| **GPU total (measured)** | **Stages 1–4B fused end-to-end run to Mega-Leaf #96 hit** | **1 RTX 3060** | **$2^{38.01}$ ($2^{37.44}\,E_{64}$)** | **294.15 s** |

## Time and work accounting

Let $t_s = 10.3\,\mathrm{s}$ be one-time reusable CPU preprocessing and $t_v < 1\,\mathrm{s}$ be final CPU verification. The single-GPU runtime is

$$
T_{\mathrm{GPU}} = 294.15\,\mathrm{s} \approx 4.90\,\mathrm{min}, \qquad
T_{\mathrm{total}} = t_s + T_{\mathrm{GPU}} + t_v \approx 305\,\mathrm{s}.
$$

Multiplying $T_{\mathrm{GPU}}$ by the calibrated RTX 3060 rate yields $294.15 \times 7.324\times 10^8 = 2^{37.65}\,E_{64}$ ($2^{38.22}\,E_{43}$), matching our model-native expected work $2^{37.44}\,E_{64}$ ($2^{38.01}\,E_{43}$) to within **0.21 bits**.

## Why triple closure drops from $2^{96}$ to $2^{22.05}$

Choosing $\Delta W_{12} = \sigma_0^{-1}(4) = \texttt{0x615d13a4}$ ($\mathrm{hw}=14$, exact $2^{18}$ pure affine subspace), $\Delta W_{11} = -4$ ($\dim_{11}=29$), and $\Delta W_{10} = \texttt{0x77ff0000}$ ($\dim_{10}=27$) achieves $\mathrm{SUM} = 17.95 + 29.00 + 27.00 = 73.95 / 96$:

$$
P_{\mathrm{closure}}^{(43\mathrm{r})} = 2^{73.95 - 96} = 2^{-22.05} \quad (\approx 4.32\times 10^6\ S_{13}\text{ states per closure}).
$$

Packing all $32 \times 5 = 160$ bit-level carry/borrow states of `mode0(j)` into five 32-bit GPU registers (20 bytes/thread) evaluates $500\text{M}\text{--}1.01\text{B}\,S_{13}/\text{s}$ completely branch-free, making Stage 1+2 ($2^{33.84}\,E_{43}$) strictly sub-dominant to Stage 3 ($2^{37.55}\,E_{43}$).
