# Finite-field experiments

For each dimension, 1,024 independent uniform square homogeneous quadratic systems over $\mathbb F_{256}$ were tested for regularity, almost-revlex initial ideal and all square prefix profiles. Passing statistics are medians over the first 16 passing runs; failing statistics are maxima over all failing runs. Operation counts below are base-two logarithms.

| $m$ | Passing / 1024 (%) | Peak columns: passing / failing / budget | Field ops: passing / failing / model |
| ---: | ---: | ---: | ---: |
| 3 | 1010 (98.63%) | 8 / 9 / 10 | 7.91 / 8.14 / 8.18 |
| 4 | 1006 (98.24%) | 20 / 20 / 30 | 11.12 / 11.10 / 11.90 |
| 5 | 1003 (97.95%) | 44 / 44 / 61 | 14.03 / 14.07 / 14.93 |
| 6 | 1004 (98.05%) | 81 / 90 / 146 | 16.93 / 17.09 / 17.75 |
| 7 | 998 (97.46%) | 163 / 163 / 306 | 19.70 / 19.70 / 20.40 |
| 8 | 1001 (97.75%) | 339 / 342 / 816 | 22.74 / 22.75 / 23.58 |
| 9 | 987 (96.39%) | 656 / 660 / 1562 | 25.44 / 25.47 / 26.25 |
| 10 | 996 (97.27%) | 1289 / 1310 / 3765 | 28.38 / 28.42 / 29.17 |

| Experiment | Scale | Observation |
| --- | --- | --- |
| Transverse Thomae--Wolf reductions | 4,096 trials at uov-Ip parameters | All vinegar projections had rank 44 |
| Engine widths (msolve 0.9.5, one thread) | 48 systems; 248 pair rounds | Every pair-round width within both bounds |
| Lower-degree tails | 24 affine systems over GF(257), 2--5 variables | All 426 nonzero discarded tails reduced to zero |
| Learning and replay | 3 planted square systems over GF(17), 11 variables | Same reduced grevlex basis; direct / two-stage median cost ratio 7.19 |
| One-variable enumeration | 6 planted systems over GF(17), 10--11 variables | Same field points; mean basis-work ratios 1.090 and 1.222 |

At $m=44$, the degree-wise pivot model predicts 84.18% joint structural validity conditional on transversality.

Sources: [finite-field experiments](../sources/paper/06_experiments.tex) and [experimental appendix](../sources/paper/app_experiments.tex).
