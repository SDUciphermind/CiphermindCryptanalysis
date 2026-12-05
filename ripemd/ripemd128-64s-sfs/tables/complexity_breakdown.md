# Technical Improvements, Complexity Breakdown, and Cluster Experiments

## 1. Stage-by-stage complexity breakdown

All probabilities are measured out-of-sample across stratified multi-starting-point runs ($10^8$ left-tail and $5 \times 10^7$ right-tail evaluations) and corroborated by large-scale cluster measurements. Under the independence assumption between the left ($L_{25..35}$) and right ($R_{20..38}$) forward tails conditioned on the $M_1$-aligned middle-round constraints, the expected number of valid backward merges is $1 / (p_{\mathrm{mid}} \cdot p_{L35} \cdot p_{R38} \cdot p_{\mathrm{R4+FF}})$. Total work is calibrated to full 64-step RIPEMD-128 compression equivalents on the same CPU architecture ($2.43\times$ compression equivalents per valid merge for 64 steps; $2.55\times$ for 60 steps).

| Stage / quantity | 60-step SFS | Full 64-step SFS | Empirical cluster check ($2.03 \times 10^{13}$ merges) |
| --- | ---: | ---: | ---: |
| Independent starting points (exact $2^{32}$ census) | $2^{26.00}$ | $2^{28.58}$ | $402{,}653{,}184$ valid starting points |
| $M_1$-aligned constraints $p_{\mathrm{mid}}$ ($81{,}920$ valid $M_1$) | $2^{-15.64}$ | $2^{-15.71}$ | $2^{-15.68}$ ($3.87 \times 10^8$ hits) |
| Left forward tail $p_{L35 \mid \mathrm{mid}}$ ($\Delta X_{35..38} = 0$) | $2^{-13.14}$ | $2^{-13.25}$ | $2^{-13.20}$ ($41{,}027$ hits) |
| Right forward tail $p_{R38 \mid \mathrm{mid}}$ ($\Delta Y_{38..41} = 0$) | $2^{-15.17}$ | $2^{-15.33}$ | $2^{-15.45}$ ($8{,}640$ hits) |
| Round-4 + Feed-Forward $p_{\mathrm{R4+FF}}$ ($L_{60}, R_{63}$) | $1$ ($2^{0}$) | $2^{-3.994}$ (analytic $2^{-4.00}$) | $2^{-4.00}$ |
| Expected valid merges | $2^{43.98}$ ($1.74 \times 10^{13}$) | $2^{48.26}$ ($3.38 \times 10^{14}$) | $2^{48.33}$ (within $0.07$ bits) |
| Degrees of freedom (success probability) | $2^{47.11}$ ($99.98\%$) | $2^{49.91}$ ($95.63\%$) | $3.13\times$ expected work |
| **Calibrated total work (comp. eq.)** | **$2^{45.33}$** | **$2^{49.54}$** | **$-12.34$ bits vs. [[LP13]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-lp13) ($2^{61.88}$)** |

*Note on step-count metric:* Under the alternative $19/128$ step-count metric of [[LP13]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-lp13) ($2^{61.57}$ for 64 steps and $2^{57.57}$ for 60 steps), our unfiltered anchor achieves $2^{48.34}$ ($-13.23$ bits) for 64 steps and $2^{44.34}$ ($-13.23$ bits) for 60 steps.

## 2. Practical cluster experiments

- **60-step SFS practical collision:** Executed across 7 Dual AMD EPYC 7302 servers (258 threads total, aggregate $1.96 \times 10^9$ valid merges/s) partitioned across disjoint starting-point subsets. A complete 60-step SFS colliding pair was found in **$43.3$ minutes** ($2{,}597.26\text{ s}$; $1.14 \times 10^{12}$ valid merges on the winning 58-thread node across $483{,}497$ starting points).
- **Full 64-step SFS practical collision:** Executed across an 8-node CPU cluster totaling 438 threads — one 180-thread AMD EPYC 9684X server ($1.77 \times 10^9$ valid merges/s) and seven Dual AMD EPYC 7302 servers (258 threads, $2.08 \times 10^9$ valid merges/s) — achieving an aggregate throughput of **$3.85 \times 10^9$ valid merges/s** ($3.33 \times 10^{14}$ merges/day) over strictly disjoint starting-point subsets. A complete full 64-step SFS colliding pair was found in **$2.68$ hours** ($9{,}645.14\text{ s}$; $1.71 \times 10^{13}$ valid merges on the 180-thread AMD EPYC 9684X node across $5{,}423{,}069$ starting points, and $\sim 3.5 \times 10^{13}$ aggregate merges across the 8-node cluster).
- **Independent verification:** Both pairs pass exact 128/128-bit verification under (i) `verification/verify_collisions.py` (standalone Python ISO/IEC 10118-3 implementation validated on 8 official Dobbertin test vectors) and (ii) `verification/verify_dobbertin_1996_ref.c` (unrolled 1996 Dobbertin–Bosselaers–Preneel macro C implementation validated on the $10^6 \times \text{'a'}$ test vector).
