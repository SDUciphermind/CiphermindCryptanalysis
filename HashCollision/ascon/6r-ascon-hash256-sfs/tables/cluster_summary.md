# Differential cluster summary

The supplied 222-trail dataset `supercluster_m4_34_c22_222.json` contains 220 principal `M4_34_c22` trails and 2 `M4_25_gold` trails. For a trail of DDT weight $W$ and adjacent-plane multiplier $\mu$, the model uses $W_{\mathrm{eff}}=W-\log_2\mu$ and $E_{64}=64\cdot2^{319-W_{\mathrm{eff}}}$. These are predicted yields over all 64 rotations, not measured full-trail probabilities.

| Family | Effective weight | Trails | Expected yield | Cumulative yield |
| --- | ---: | ---: | ---: | ---: |
| M4_34_c22 | 329 | 4 | 0.250000000 | 0.250000000 |
| M4_34_c22 | 330 | 20 | 0.625000000 | 0.875000000 |
| M4_34_c22 | 331 | 46 | 0.718750000 | 1.593750000 |
| M4_34_c22 | 332 | 64 | 0.500000000 | 2.093750000 |
| M4_34_c22 | 333 | 63 | 0.246093750 | 2.339843750 |
| M4_34_c22 | 334 | 23 | 0.044921875 | 2.384765625 |
| M4_25_gold | 335 | 1 | 0.000976562 | 2.385742188 |
| M4_25_gold | 336 | 1 | 0.000488281 | 2.386230469 |
| **Total** | 329–336 | **222** | **2.386230469** | **2.386230469** |

The principal family fixes the sparse tail parameter `0x0000000020004021` and enumerates the stated space up to raw weight 335. Its predicted yield is 2.384765625; the extra trails add 0.00146484375. The entire dataset therefore includes effective weights 335 and 336 in addition to 329–334.

Under the Poisson approximation, the aggregate yield corresponds to approximately 90.8024% probability of at least 1 collision. Linear consistency and adjacent-interface counts do not establish that success probability unconditionally. See the [complexity model](complexity_breakdown.md) and [[ART]](../abstract_6r_ascon_hash256_sfs_practical_collision.md#ref-art), Section 5.

The benchmark class at effective weight 329 contains only 4 trails, with combined modeled yield 0.25. Multiplying its single-trail time by 16 is a normalization to unit expected yield; it is not a measured sweep of 16 available weight-329 trails.

**Archive note.** The following paths refer to the original research package and are not included in this public archive.

- `data/supercluster_m4_34_c22_222.json`
