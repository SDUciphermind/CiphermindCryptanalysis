# Free-start complexity decomposition

## Two-step nominal comparison: $2^{41}\rightarrow2^{30}\rightarrow2^{22}$

The FS model allows two chosen initialization states with a prescribed nonzero input difference and equal rate words. Let $q$ denote the modeled conditional success probability of a unique candidate pair after connector construction, $N=1/q$ the expected number of candidates, and $T_0=2N$ the nominal work, counting two state computations per pair. Under this sampling model, applying B3PA to the unchanged original trail and then selecting W299 gives

$$
2^{41}\longrightarrow2^{30}\longrightarrow2^{22}.
$$

The two steps reduce the nominal cost exponent by 11 and a further 8 bits, respectively. Elimination overhead is accounted for separately below.

## Why absorbing round 3 conditions reduces the cost

The 2-round connector of Fu et al. [\[FLYS25\]](../abstract_5r_ascon_hash256_fs_practical_collision.md#ref-flys25) (Cybersecurity 2025) solves the differential conditions in rounds 4 and 5. Let $w_i$ be the sum of $-\log_2(\mathrm{DDT}/32)$ in round $i$, and let $a_3$ count the round 3 condition bits absorbed into the connector. All configurations below have prefix weights $(w_1,w_2,w_3)=(2,6,32)$.

B3PA partitions the inverse S-box domain into four disjoint affine blocks on which output coordinates $\{1,3,4\}$ are affine. Selecting a block makes the corresponding round 3 conditions linear in the connector variables. Solving these equations together with the round 4 and round 5 conditions produces candidates that already satisfy the absorbed conditions. Remaining free variables are enumerated and the residual conditions are tested backward.

Under the conditional sampling model for those residual tests,

$$
q(a_3)=2^{-(32-a_3)}2^{-6}2^{-2}
=2^{-(40-a_3)},\qquad
N=2^{40-a_3},\qquad T_0=2^{41-a_3}.
$$



| Construction                            | Absorbed conditions $a_3$ | Residual round 3 factor | Modeled $q$ | Nominal work $T_0$ |
| --------------------------------------- | ------------------------: | ----------------------- | ----------- | ------------------ |
| FLYS25 original connector and trail     |                         0 | $2^{-32}$               | $2^{-40}$   | $2^{41}$           |
| Step 1: unchanged original trail + B3PA |                        11 | $2^{-21}$               | $2^{-29}$   | $2^{30}$           |
| Additional configuration: W297 + B3PA   |                        17 | $2^{-15}$               | $2^{-23}$   | $2^{24}$           |
| Step 2: W299 + B3PA                     |                        19 | $2^{-13}$               | $2^{-21}$   | $2^{22}$           |

The original trail remains fixed in the first improvement. W299 changes the characteristic and permits eight additional round 3 conditions to be absorbed. Its total DDT weight is 299, compared with 300 for the original trail; the attack cost is governed by the residual conditional exponent and the cost of constructing candidates.

The $q$ values describe the connector sampler, rather than uniform sampling of initial states for the complete characteristic. Partition selection restricts the available free variables, and system construction and elimination contribute to the costs below.

## 5-round W299 construction costs

W299 has profile $(w_1,w_2,w_3,w_4,w_5)=(2,6,32,143,116)$ and $a_3=19$. Thus the model gives $q=2^{-13}2^{-6}2^{-2}=2^{-21}$, $N=2^{21}$, and $T_0=2^{22}$.

Let $B$ count attempted affine systems, including inconsistent systems, and let $g$ be their mean construction and elimination cost. The remaining costs are $c_{\mathrm{enum}}$ for candidate enumeration, $c_3$ for the round 3 filter, $c_{21}$ for backward evaluation of rounds 2 and 1, $c_v$ for direct permutation checks, and $c_H$ for completing and verifying a collision. Let $V$ count candidates reaching the direct check.

| Stage                                 | Expected executions per success | Cost contribution               | Storage / condition                        |
| ------------------------------------- | ------------------------------- | ------------------------------- | ------------------------------------------ |
| Build fixed tables and base system    | Once per trail                  | $T_{\mathrm{pre}}$              | Reusable fixed tables                      |
| Select B3PA blocks and eliminate      | $B$                             | $Bg$                            | Per-worker system; failed systems included |
| Enumerate and test residual R3        | $2^{21}$                        | $2^{21}(c_{\mathrm{enum}}+c_3)$ | One state and basis; Gray-code updates     |
| Compute R2 and R1 backward            | $2^{21-13}=2^8$                 | $2^8c_{21}$                     | Current pair                               |
| Directly check surviving pairs        | $\mathbb E[V]$                  | $\mathbb E[V]c_v$               | Includes weaker entrance-test survivors    |
| Form messages, pad, and verify digest | One strict output               | $c_H$                           | Complete 256-bit output                    |

$$
T=T_{\mathrm{pre}}+Bg+2^{21}(c_{\mathrm{enum}}+c_3)
+2^8c_{21}+\mathbb E[V]c_v+c_H.
$$

## Measured implementation overhead, reported separately

The recorded elimination fraction is $h=0.6861$ in the implementation's thread-time accounting. Its online normalization is

$$
\widehat T_{\mathrm{online}}=\frac{2^{22}}{1-h}
=\frac{2^{22}}{0.3139}\approx2^{23.6716}.
$$

The measured batch takes 0.181 s for 20 strict outputs (5.79 thread-seconds across 32 workers). For $m$ outputs using the same tables, preprocessing is amortized as $T_{\mathrm{pre}}/m$.

Pair exchange is eliminated from enumeration. Under independent trials, $K$ trials succeed with probability $1-(1-q)^K$ ($K=1/q$ gives about 63.2%).
