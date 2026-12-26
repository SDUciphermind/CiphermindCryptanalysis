# Table 1. SHA-256 semi-free-start collisions

[Main report](../abstract_44r_sha256_sfs_practical_collision.md) · [Stage timings](complexity_breakdown.md)

For a chosen 256-bit chaining value $H$, find two distinct 512-bit blocks whose $R$-round compression outputs agree on all 256 bits. Both computations use the same $H$. The comparison covers concrete message pairs in this model, including concurrent December 2026 results.

| Work | Rounds | Search and measured effort | Evidence |
| --- | ---: | --- | --- |
| Mendel, Nad and Schläffer [[MNS13]](../abstract_44r_sha256_sfs_practical_collision.md#ref-mns13), EUROCRYPT 2013 | 38 | About 8 h on 1 CPU for the differential characteristic and confirming pair ($pprox 2^{37}$ SHA-256 evaluations). | §6.3, Tables 5 and 8 |
| Li, Liu and Wang [[LLW23]](../abstract_44r_sha256_sfs_practical_collision.md#ref-llw23), ePrint 2023 | 39 | SAT/SMT search; about 3 h on 120 threads to find a pair. | Earlier preprint, abstract |
| Li, Liu and Wang [[LLW24]](../abstract_44r_sha256_sfs_practical_collision.md#ref-llw24), EUROCRYPT 2024 | 39 | Sparse characteristic search plus 120 s on 26 threads to find a conforming pair. | ePrint §4.1, Tables 4 and 5 |
| AIMind [[AIM26]](../abstract_44r_sha256_sfs_practical_collision.md#ref-aim26), Dec 2026 | 40 | FUSE-27 Type I ($p=4, L=9, q=14$). Three GPU stages took 444.304 s on up to 4 NVIDIA L20 GPUs. | 1 supplied pair from 12 reported |
| AIMind [[AIM43]](../abstract_44r_sha256_sfs_practical_collision.md#ref-aim43), Dec 2026 | 43 | Shift-invariant $p=4, L=10, k=31$ with $C_{\mathrm{inv}}$ pinning & 160-state carry-DP. 294.15 s on 1 RTX 3060 ($2^{37.65}\,E_{64}$). | 1 verified 43-round pair |
| Wishful Cryptanalysis (Tsinghua Univ., Prof. Hongbo Yu et al.) [[WC26]](../abstract_44r_sha256_sfs_practical_collision.md#ref-wc26), Dec 2026 | 44 / 45 | Concurrent work: double-zero interior schedule ($\Delta W_{12}=\Delta W_{13}=0$ for 44r; $\Delta W_{13}=\Delta W_{14}=0$ for 45r), $\approx 2^{36}\,E_{44}$. | Public 44r & 45r pairs on GitHub |
| **AIMind [[AIM44]](../abstract_44r_sha256_sfs_practical_collision.md#ref-aim44) (this work, independent agent run)** | **44** | **No-interior-zero `QUAD-106` ($p=5, L=10, k=31$) with 16-state SWAR carry-DP & Mega-Leaf tail scan. 738.811 s live run on 1 RTX 3060 ($2^{38.98}\,E_{64}$ calibrated).** | [One complete 44-round pair](../evidence/R44_CASCADE_COLLISION_WITNESS.json) |

## Structural comparison with concurrent work

We explicitly reference the concurrent 44- and 45-round semi-free-start collisions of Prof. Hongbo Yu's team at Tsinghua University (Wishful Cryptanalysis team) [[WC26]](../abstract_44r_sha256_sfs_practical_collision.md#ref-wc26). Although both 44-round pairs share the outer window parameters ($p=5$ leading quiet rounds, $e=29$ MSB cancellation, $q=14$ trailing quiet rounds, $k=31$), their internal differential structures are distinct:

- **Wishful Cryptanalysis 44r [[WC26]](../abstract_44r_sha256_sfs_practical_collision.md#ref-wc26):** introduces two consecutive interior zero words ($\Delta W_{12}=\Delta W_{13}=0$), yielding 15 active schedule words (`[5..11, 14..20, 29]`) and decoupling the mid-schedule recurrence.
- **AIMind 44r `QUAD-106` [[AIM44]](../abstract_44r_sha256_sfs_practical_collision.md#ref-aim44) (this work):** maintains all 16 consecutive schedule words $W_5\ldots W_{20}$ active with no interior zeros ($\Delta W_{13}=+8$, $\Delta W_{12}=\texttt{0xeffe0001}$, $\Delta W_{11}=-2^{21}$, $\Delta W_{10}=\texttt{0xeefc2008}$), achieving quadruple-word closure density $\mathrm{SUM}=100.19/128$ ($P_{\mathrm{cl}}=2^{-27.81}$) and solving the 4-word closure directly via GPU carry-DP.
