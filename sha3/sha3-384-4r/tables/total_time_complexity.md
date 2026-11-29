# Total time in 4-round permutation equivalents

Let $P_4$ denote Keccak-f[1600] restricted to rounds 0–3, and count work in equivalent $P_4$ evaluations. Under independent DDT-model trials and the recorded workstation calibration, estimated total work is approximately $2^{39.9}$ for 1660-bit messages and $2^{40.4}$ for 207-byte messages. The calculation includes preparation, host overhead, complete GPU batches, and restarts.

## Previous work: unit and total

Huang et al. [[HBDM22]](../abstract_4r_sha3_384_practical_collision.md#ref-hbdm22), Section 7, pp. 261–262, convert solver and filtering seconds using

$$
\tau_{P_4}=\frac4{24}\,2^{-21}\ \mathrm{s},
\qquad 1/\tau_{P_4}=6\cdot2^{21}\approx2^{23.585}
$$

permutations per core-second. Thus, its term “SHA3-384 operation” is calibrated to one 4-round permutation. A two-block hash requires two such permutations, in addition to absorption and padding work.

Cui et al. [[CHCW26]](../abstract_4r_sha3_384_practical_collision.md#ref-chcw26), Sections 5.1–5.3, pp. 15–16, inherit this normalization. Their four stage terms sum to

$$
T_{\rm prior}=2^{45.92}+2^{55.80}+2^{53.74}+2^{42}
=2^{56.111442}\approx2^{56.11}\quad P_4\text{-equivalents}.
$$

This reproduces the published estimate, including its treatment of smaller costs as negligible. The shared unit compares normalized work; elapsed times retain their respective hardware specifications.

## GPU batch stopping

The GPU search tests for a collision after each complete kernel launch. With 188 SMs, 16 blocks per SM, 256 threads per block and $2^{18}$ pairs per thread, one batch contains

$$
B=188\cdot16\cdot256\cdot2^{18}
=201{,}863{,}462{,}912=2^{37.554589}
$$

pairs. This also gives the reported first-transition prediction $B2^{-24}=12032$.

Assume independent candidate trials with the unamplified DDT probability $p=2^{-39}$ inside a viable connector space. A batch succeeds with probability

$$
q=1-(1-p)^B\approx0.307320245.
$$

Consequently, the expected number of fully evaluated batches is $1/q\approx3.253935$, and the expected number of evaluated pairs is

$$
\frac{B}{q}=2^{39.256774}.
$$

The reciprocal probability $1/p=2^{39}$ remains the ideal trial-by-trial stopping estimate. It omits work performed after the first collision within the final GPU batch.

## Calibrated total, including preparation and restarts

The workstation benchmark gives a GPU rate $R_G=4.33\cdot10^{10}$ and an aggregate 128-thread CPU rate $R_C=1.37\cdot10^{10}$, both in $P_4$ evaluations per second. We charge the entire workstation at

$$
R_\Sigma=R_G+R_C=5.70\cdot10^{10}\quad P_4\text{-equivalents/s}.
$$

The CPU rate covers all 128 threads, and each device is normalized by its own reported permutation throughput. Charging both resources throughout gives a complete workstation budget, including idle intervals.

Let $a$ be the calibrated time to prepare a viable connector, including prefix generation, filtering, unsuccessful solver candidates, host setup and verification overhead. Let $b$ be the time per GPU batch. Setting $a=t_{\rm recorded}-b$ includes all recorded non-suffix time. The model uses these observed costs as means and assumes they remain stable across attempts. Failed attempts receive the same non-suffix allowance, including verification overhead that may be incurred only on success.

For an explicit restart policy, allow at most $m=13$ batches in the same prepared space, stopping after the first successful batch. Restart the complete attempt if all thirteen fail. This is the smallest batch cap giving at least 99% suffix success under the model:

$$
q_m=1-(1-p)^{mB}\approx0.991548721.
$$

This cost-analysis policy uses the hunter's batch loop for continued enumeration; both recorded runs succeeded in their first batch. The calculation retains the unamplified probability $p=2^{-39}$ for both formats.

Renewal accounting gives the expected time through the first successful batch as

$$
\mathbb E[t]=\frac{a}{q_m}+\frac{b}{q},
\qquad
\widehat T_{\rm total}=R_\Sigma\left(\frac{a}{q_m}+\frac{b}{q}\right).
$$

Preparation is charged once per complete attempt, and suffix batches are charged through first success. An unsuccessful batch continues in the same prepared space until the batch cap is reached.

| Input or calculated quantity | 1660-bit format | 207-byte format |
| --- | ---: | ---: |
| Prefix entries in calibration run | $2^{28}$ | $2^{30}$ |
| Recorded total $t_{\rm recorded}$ | 13.497 s | 20.286 s |
| GPU batch $b$ | 1.853 s | 2.053 s |
| Preparation and other work $a$ | 11.644 s | 18.233 s |
| Modeled mean total $a/q_m+b/q$ | 17.773 s | 25.069 s |
| Modeled total, $\log_2 P_4$-equivalents | **39.881841** | **40.378060** |
| Rounded presentation estimate | **$2^{39.9}$** | **$2^{40.4}$** |

The four byte-aligned collisions came from a single batch; its cost is not divided by four when estimating the time to obtain a first collision.

## Stage-sum comparison

Summing the stage exponents directly—prefix list $2^{26.05}$, filtering $<2^{22}$, SAT term $T_{\rm SAT}\in[2^{30},2^{34}]$, and $2^{39}$ suffix pairs—gives:

| SAT term | $\log_2(2^{26.05}+2^{22}+T_{\rm SAT}+2^{39})$ |
| ---: | ---: |
| $2^{30}$ | 39.003008 |
| $2^{31}$ | 39.005817 |
| $2^{32}$ | 39.011419 |
| $2^{33}$ | 39.022558 |
| $2^{34}$ | 39.044582 |

The normalized expected totals ($2^{39.9}$ and $2^{40.4}$) additionally include candidate evaluation cost, batch stopping, and all preparation work. The separate $2^{37.6}$ early-abort estimate covers the suffix stage with partial evaluation and early rejection.
