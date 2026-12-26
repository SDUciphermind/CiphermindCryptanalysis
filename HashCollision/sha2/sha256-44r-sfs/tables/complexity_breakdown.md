# Table 2. Construction and computational cost

[Main report](../abstract_44r_sha256_sfs_practical_collision.md) · [Experimental data](experimental_validation.md) · [Release summary](../evidence/sha256_44step_sfs_collision_summary.md)

The measurements below cover the verified 44-round run on a single local NVIDIA GeForce RTX 3060 GPU (8 GB VRAM, OpenCL 3.0 JIT, calibrated single-eval throughput $7.324\times 10^8\,E_{64}/\text{s} = 2^{29.45}\,E_{64}/\text{s}$). Peak GPU memory stayed below 0.6 GiB.

| Stage | Work and output | Device | Measured / throughput | Elapsed time |
| --- | --- | --- | ---: | ---: |
| 0. Schedule prep (reusable) | Dual-parity EVEN-$t_{10}$ heavy-hitter $c_{15}$ search (`387.7M` pairs, `QUAD-106`, $\mathrm{SUM}=100.19/128$) | 1 RTX 3060 | $2^{38.01}\,E_{64}$ equiv | 360.0 s |
| 1A. Branchless SWAR DP | 16-state SWAR + `unfold4_x2` + `W14LOOP` + online parity at $j=13$ (`dp13=1.143B`, `t13=19.40B`) | 1 RTX 3060 | `554.6M S_14/s` | 434.8 s |
| 1B. `W[12]` carry pinning | `pin_carry` expansion (`t13=19.40B` $\to$ `t12=995.1M` survivors) | 1 RTX 3060 | $2^{36.98}\,E_{64}$ equiv | 178.2 s |
| 1C+1D. `W[11]` & `W[10]` DP | Exact `W[11]` & `W[10]` parity DP (`t11=59.63M` $\to$ `1,080` quadruple closures) | 1 RTX 3060 | $2^{35.91}\,E_{64}$ equiv | 88.3 s |
| 2–4B. Cascade, Mega-Leaf & tail | `82` `EQ-A` roots $\to$ `74` Mega-Leaves (`90` `W[19]` survs/leaf) $\to$ $19.49\times 10^{12}$ ($2^{44.15}$) equiv tail trials | 1 RTX 3060 + CPU | Hit at Leaf #74 | 37.5 s |
| 5. Independent check | Standalone zero-import verification of all 44 rounds, feed-forward and 45-round boundary | CPU | negligible | < 1 s |
| **Live search total (Stages 1A–4B)** | **Fused end-to-end 44-round crack run to Mega-Leaf #74 hit** | **1 RTX 3060** | **$2^{38.98}\,E_{64}$ calibrated** | **738.811 s** |

## Time and work accounting

Let $t_s = 360.0\,\mathrm{s}$ be the reusable GPU schedule-hunting step (`hunt_44r_HEAVY_C15_rtx3060.py`) and $t_v < 1\,\mathrm{s}$ be final CPU verification. The live 44-round crack run (`crack_44r_p5_QUAD_rtx3060.py`) satisfies

$$
T_{\mathrm{live}} = 738.811\,\mathrm{s} \approx 12.31\,\mathrm{min}, \qquad
T_{\mathrm{with\ prep}} = t_s + T_{\mathrm{live}} + t_v \approx 1099\,\mathrm{s} \approx 18.3\,\mathrm{min}.
$$

At the calibrated RTX 3060 SHA-256 rate ($7.324\times 10^8\,E_{64}/\text{s} = 2^{29.45}\,E_{64}/\text{s}$), the live search corresponds to $738.811 \times 7.324\times 10^8 = 5.41\times 10^{11}\,E_{64} = 2^{38.98}\,E_{64}$ (or $2^{39.55}\,E_{64}$ including the 360 s reusable schedule preparation).

## Why quadruple closure drops from $2^{128}$ to $2^{27.81}$

Extending the prefix from $p=4$ (43 rounds) to $p=5$ (44 rounds) adds a fourth double-constrained message word, making naive quadruple closure cost $2^{128}$. Using our `QUAD-106` no-interior-zero schedule with $\Delta W_{13}=+8$ (`0x00000008`), $\Delta W_{12}=\texttt{0xeffe0001}$, $\Delta W_{11}=-2^{21}$ (`0xffe00000`), and $\Delta W_{10}=\texttt{0xeefc2008}$ yields combined closure density $\mathrm{SUM}=100.19/128$:

$$
P_{\mathrm{closure}}^{(44\mathrm{r})} = 2^{100.19 - 128} = 2^{-27.81} \quad (\approx 2.36\times 10^8\ S_{14}\text{ states per closure}).
$$

Evaluating Stage 1A via branchless 16-state SWAR register bit-DP with `unfold4_x2`, `W14LOOP`, and online parity sustains `554.6M S_14/s` on one RTX 3060, producing `1,080` quadruple closures, `82` `EQ-A` roots (`14%` pass rate, $\Delta W_9=\texttt{0xcbc36880}$, $\mathrm{hw}=13$), and `74` Tier-2 Mega-Leaves (`dim19=22`, `90` `ALL-Δσ₁(W_19)` survivors/leaf) that clear the 10-round tail $[20..29]$ in 37.5 seconds.
