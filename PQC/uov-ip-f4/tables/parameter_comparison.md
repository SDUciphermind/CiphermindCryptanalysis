# MQ parameter comparisons

All values are base-two logarithms. Groebner columns use gate equivalents at $\omega=2.81$, with $2(\log_2 q)^2+\log_2 q$ gate equivalents per field operation. Lower evaluates the same route and guess count using the lower column-width bounds.

WXL retains the specifications' cost conventions and total guesses. UOV PWXL uses the RAM gate-count model and already includes the same arithmetic conversion as F4. For uov-Ip the matrix-estimate gap is 9.95 exponent bits; MEM-2D overhead is separate (see [cost comparison](complexity_breakdown.md)). HybridF5 shares the outer enumeration with F4 but optimizes its internal guesses separately. Partitioned estimates include the auxiliary and terminal multiplicities.

| Parameter set $(q,n_0,s_0)$ | WXL (guesses; source units) | HybridF5 | F4 Lower / Upper | Outer $k$ |
| --- | ---: | ---: | ---: | ---: |
| uov-Ip $(256,119,45)$ | 146 (5) | 171.99 | 126.76 / 136.05 | 0 |
| uov-Is $(16,160,64)$ | 162 (14) | 189.25 | 166.59 / 174.83 | 12 |
| uov-III $(256,193,72)$ | 216 (7) | 262.23 | 209.96 / 215.85 | 1 |
| uov-V $(256,259,96)$ | 277 (6) | 341.82 | 270.80 / 284.86 | 1 |
| QR-UOV I $(127,210,54)$ | 160 (5) | 190.54 | 145.99 / 156.31 | 0 |
| QR-UOV III $(127,306,78)$ | 222 (7) | 266.14 | 215.02 / 226.39 | 1 |
| QR-UOV V $(127,411,105)$ | 288 (7) | 353.77 | 289.94 / 303.59 | 1 |
| MQOM I $(16,64,64)$ | 165.6 (15) | 190.38 | 170.63 / 177.12 | 17 |
| MQOM III $(16,96,96)$ | 235.1 (17) | 275.40 | 246.00 / 257.09 | 21 |
| MQOM V $(16,128,128)$ | 302.1 (25) | 357.36 | 318.31 / 336.28 | 30 |
| MAYO1 $(16,880,80)$ | 150 (33) | 150.74 | 152.32 / 152.33 | 33 |
| MAYO3 $(16,1298,108)$ | 222 (51) | 222.98 | 223.22 / 223.22 | 51 |
| MAYO5 $(16,1848,142)$ | 296 (32) | 341.79 | 312.34 / 322.57 | 36 |
| SNOVA I-B $(16,744,96)$ | 214 (21) | 246.39 | 221.67 / 230.49 | 24 |
| SNOVA III-B $(16,1032,120)$ | 262 (24) | 308.64 | 277.27 / 289.30 | 24 |
| SNOVA V-B $(16,1350,150)$ | 325 (30) | 385.78 | 349.23 / 363.21 | 35 |

Sources: [UOV table](../sources/paper/application_uov.tex), [other schemes](../sources/paper/application_other.tex), [model and partitions](../sources/paper/app_application_survey.tex). The MQOM rows above use round-three parameters.
