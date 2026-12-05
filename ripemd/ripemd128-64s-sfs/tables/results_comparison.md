# Results Comparison for RIPEMD-128 Collision Attacks

All attacks target the standard RIPEMD-128 compression function (128-bit state, 512-bit single-block message, 64 steps, full 128-bit output) [[DBP96]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-dbp96). Step counts follow the 0-indexed convention ($0$–$63$) of [[LYLY25]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-lyly25). SFS complexities are reported in calibrated full RIPEMD-128 compression equivalents on the same CPU architecture.

| Work | Model | Steps | Total work (comp. eq.) | Memory | Practical result |
| --- | --- | ---: | ---: | --- | --- |
| Mendel et al. [[MNS12]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-mns12) (FSE 2012) | Free-start | 48 | $2^{40}$ | $O(1)$ | 1 practical free-start pair |
| Wang [[Wan14]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-wan14) (SAC 2014) | Fixed-IV | 40 | Practical | $O(1)$ | 1 practical fixed-IV pair |
| Lu et al. [[LYLY25]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-lyly25) (ToSC 2025; FSE 2026) | Fixed-IV | 46 | $2^{42}$ | $O(1)$ | 1 practical fixed-IV pair |
| Lu et al. [[LYLY25]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-lyly25) (ToSC 2025; FSE 2026) | Fixed-IV | 54 | $2^{54}$ | $O(1)$ | 1 practical fixed-IV pair |
| Landelle–Peyrin [[LP13]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-lp13) (EUROCRYPT 2013) | SFS | 60 | $2^{57.88}$ | $O(1)$ | Theoretical ($2^{46.72}$ starting-point setup) |
| Landelle–Peyrin [[LP13]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-lp13) (EUROCRYPT 2013) | SFS | **64 (full)** | $2^{61.88}$ | $O(1)$ | Theoretical ($2^{50.72}$ starting-point setup) |
| **This work** | SFS | 60 | **$2^{45.33}$** | $O(1)$ | **1 practical SFS pair** ($43.3$ min, 7-node cluster, 258 threads) |
| **This work** | SFS | **64 (full)** | **$2^{49.54}$** | $O(1)$ | **1 practical SFS pair** ($2.68$ h, 8-node cluster, 438 threads) |

## Key improvements over [[LP13]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-lp13)

1. **Elimination of starting-point setup ($2^{50.72} \to O(1)$):** Replaced the costly per-starting-point setup of [[LP13]](../abstract_64step_ripemd128_sfs_practical_collision.md#ref-lp13) with $O(1)$ bijective multi-starting-point generation yielding $2^{28.58}$ independent starting points ($95.63\%$ duplicate-free success probability over the 64-step space).
2. **$M_1$-aligned middle-round constraints ($+6.05$ bits overlap):** Coupled the left ($L_{20..25}$) and right ($R_{13..20}$) differential conditions on $M_1$, yielding $81{,}920$ valid $M_1$ values ($p_{\mathrm{mid}} = 2^{-15.68}$) tested via a compact $256\text{ KiB}$ lookup table.
3. **Dynamic-programming solvability filtering and pre-filtered merging:** Replaced backtracking search in the backward $M_1$-free merge with a 4-state dynamic-programming solvability filter ($99.92\%$ unsolvable rejection) combined with $512\times$ $M_9[0..9]$ invariance and chaining-state pre-filtering on $X_0$.
4. **Net complexity reduction:** $-12.34$ bits ($5{,}200\times$) for full 64-step SFS and $-12.55$ bits ($6{,}000\times$) for 60-step SFS in calibrated compression equivalents, bringing full 64-step RIPEMD-128 SFS collisions into practical reach on standard CPU clusters.
