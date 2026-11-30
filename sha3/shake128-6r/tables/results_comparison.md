# Results comparison

All entries address a full 256-bit output collision of 6-round SHAKE128 with the standard zero IV, rate 1344 bits, capacity 256 bits, one 1338-bit single-block message, and standard `1111 | pad10*1` padding. Work is expressed in units of one 6-round Keccak-f[1600] evaluation. Nominal operation counts, calibrated wall-clock units, and legacy connector accounting are kept as separate rows because they use different cost models. Citations resolve through [the main document](../abstract_6r_shake128_d256_collision_cost.md#references).

| Result / format | Total work (6r evaluations) | Connectors |
| --- | ---: | ---: |
| Guo, Liu, Song, Tu [\[GLST22\]](../abstract_6r_shake128_d256_collision_cost.md#ref-glst22), ASIACRYPT 2022, Trail No. 3 | $2^{123.5}$ at EA $8.8$; $2^{125.10}$ at EA $\leq 7$ | $2^{105}$ extrapolated, 27 free bits each |
| Tu et al. [\[TSGWGX26\]](../abstract_6r_shake128_d256_collision_cost.md#ref-tsgwgx26), ePrint 2026/2107, Sect. 5.1 | $2^{121}$ full 256-bit; $2^{47.82}$ for $d=160$ / 8-bit near-collision | $\approx 2^{105}$ implied by their accounting, 24 free bits each |
| This work, BitOp-56k, 68 of 105 third-round equations absorbed | $2^{79.70}$ (EA exact); $2^{81.16}$ at EA $\leq 7$ | $4$ explicit |
| This work, BitOp-56k, 67 of 105 third-round equations absorbed | $2^{80.34}$ (EA exact); $2^{82.03}$ at EA $\leq 7$ | $4$ explicit |
| This work, constructive WordOp-64b, zero assumed EA, 67 of 105 absorbed | $2^{81.89}$ (68 of 105); $\mathbf{2^{80.92}}$ BMI2 / $2^{81.95}$ strict RISC (67 of 105) | $4$ explicit |
| This work, strict legacy Phase 2 | $2^{84.67}$ | $4$ explicit |
| This work, native C++17 wall-clock calibration | $\mathbf{2^{84.20}}$--$2^{84.53}$ | $4$ explicit |

Two connector operating points are reported. They share the same trail, the same 155-dimensional connector space and the same four explicitly stored connectors; they differ only in how many third-round equations the connector absorbs (68 or 67 of the 105), which trades a larger per-micro-coset freedom against a smaller residual set. The $2^{79.70}$ row is the best total in the standardized 56k-bit model; the same operating point yields $2^{81.89}$ (BMI2) in the zero-early-abort word model. The $2^{80.92}$ row is the strongest bound that assumes no early abort, and the wall-clock row replaces the assumed early-abort gain by a measured one ($4.25$--$5.06$ bits per connector on real silicon).

The connector counts follow the source papers directly. [GLST22] states $2^{105}$ connectors, each with 27 free bits, so that the $2^{132}$ candidate pairs of its exhaustive search are covered ($2^{132}/2^{27}=2^{105}$); [TSGWGX26] reuses the same trail with a slightly smaller connector dimension (24 free bits) and a $2^{129}$ data budget, which implies a comparable $\approx 2^{105}$ connector count. This work replaces that extrapolation with four connectors that are stored explicitly and carry 155 free bits each, so no connector-family assumption enters the bound.

The headline reductions against the $2^{121}$ full-256-bit baseline are $41.30$ bits in the standardized 56k-bit model, $40.08$ bits in the BMI2 word model, $39.05$ bits in the strict-RISC word model, and $36.47$--$36.80$ bits in wall-clock-calibrated units. Without trail clustering the calibrated estimate becomes $2^{85.20}$--$2^{85.53}$, while the pooled expected collision count remains $1.27 \ge 1$.
