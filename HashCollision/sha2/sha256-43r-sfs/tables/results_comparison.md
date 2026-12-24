# Table 1. SHA-256 semi-free-start collisions

[Main report](../abstract_43r_sha256_sfs_practical_collision.md) · [Stage timings](complexity_breakdown.md)

For a chosen 256-bit chaining value $H$, find two distinct 512-bit blocks whose $R$-round compression outputs agree on all 256 bits. Both computations use the same $H$. The comparison covers concrete message pairs in this model.

| Work | Rounds | Search and measured effort | Evidence |
| --- | ---: | --- | --- |
| Mendel, Nad and Schläffer [[MNS13]](../abstract_43r_sha256_sfs_practical_collision.md#ref-mns13), EUROCRYPT 2013 | 38 | About 8 h on 1 CPU for the differential characteristic and confirming pair ($\approx 2^{37}$ SHA-256 evaluations). | §6.3, Tables 5 and 8 |
| Li, Liu and Wang [[LLW23]](../abstract_43r_sha256_sfs_practical_collision.md#ref-llw23), ePrint 2023 | 39 | SAT/SMT search; about 3 h on 120 threads to find a pair. | Earlier preprint, abstract |
| Li, Liu and Wang [[LLW24]](../abstract_43r_sha256_sfs_practical_collision.md#ref-llw24), EUROCRYPT 2024 | 39 | Sparse characteristic search plus 120 s on 26 threads to find a conforming pair. | ePrint §4.1, Tables 4 and 5 |
| AIMind [[AIM26]](../abstract_43r_sha256_sfs_practical_collision.md#ref-aim26), 2026 | 40 | FUSE-27 Type I ($p=4, L=9, q=14$). Three GPU stages took 444.304 s on up to 4 NVIDIA L20 GPUs. | 1 supplied pair from 12 reported |
| This work (41-round milestone) | 41 | Shift-invariant $p=2, L=10, k=5$. 563.60 s on 1 NVIDIA RTX 3060 ($2^{38.59}\,E_{64}$ calibrated). | Blind-audited witness |
| This work (42-round milestone) | 42 | Shift-invariant $p=3, L=10, k=5$. 79.03 s on 1 NVIDIA RTX 3060 (Mega-Leaf #1, $2^{35.75}\,E_{64}$ calibrated). | Blind-audited witness |
| **AIMind [[AIM43]](../abstract_43r_sha256_sfs_practical_collision.md#ref-aim43) (43-round record)** | **43** | **Shift-invariant $p=4, L=10, k=31$ with $C_{\mathrm{inv}}$ pinning & 160-state carry-DP. 294.15 s on 1 NVIDIA RTX 3060 ($2^{37.65}\,E_{64}$ calibrated vs. $2^{37.44}\,E_{64}$ model).** | [One complete 43-round pair](../evidence/R43_CASCADE_COLLISION_WITNESS.json) |

## What changed

Extending FUSE-27 from 40 to 43 rounds requires overcoming two simultaneous barriers: lengthening the sparse tail from $L=9$ to $L=10$ without losing feasibility, and solving three coupled double-constrained words $(W_{12}, W_{11}, W_{10})$ without paying $2^{96}$. By combining MSB-rotation coset-optimized $L=10$ tails ($k=31$), minimum-weight $\sigma_0^{-1}$ pinning ($\Delta W_{12} = \texttt{0x615d13a4}$, $\mathrm{SUM}=73.95/96$, $P_{\mathrm{cl}}=2^{-22.05}$), a 20-byte register-only 160-state exact carry-DP, free $(E_{16}+c)$ rotations, multi-coset Mega-Leaf scanning, and a $312\times$ Stage-5A algebraic prefilter, we gain +3 rounds over [[AIM26]](../abstract_43r_sha256_sfs_practical_collision.md#ref-aim26) and +4 rounds over [[LLW24]](../abstract_43r_sha256_sfs_practical_collision.md#ref-llw24) while running on a single consumer RTX 3060 GPU.
