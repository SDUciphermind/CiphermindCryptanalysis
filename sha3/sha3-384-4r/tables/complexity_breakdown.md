# Technical improvements and complexity breakdown

## Target and notation

Let $H_4$ be SHA3-384 with each permutation call restricted to rounds 0–3, and let $P_4$ denote this reduced permutation. The target is $M\ne M'$ with $H_4(M)=H_4(M')\in\{0,1\}^{384}$, using the standard zero IV, domain separation, and padding.

Write the two padded blocks as $M_0,M_1$. The first absorption produces the 1600-bit state $CV=P_4(M_0\|0^{768})$. Before the second permutation,

$$
\alpha_0=CV\oplus(M_1\|0^{768}).
$$

The capacity is fixed once $CV$ is chosen. The second block has 828 free bits in the 1660-bit format and 824 in the 207-byte format. Put $\lambda=\pi\circ\rho\circ\theta$, $\Delta\beta_i=\lambda(\Delta\alpha_i)$, where $\alpha_i$ is the input to round $i$. The connector handles round 0; the suffix covers rounds 1–3.

## From bottleneck to improvement

| Component | Concrete change | Effect |
| --- | --- | --- |
| Trail/connector choice | Select SF0#8 and rotate it by 55 lane-bit positions | 251 active positions at $\Delta\alpha_1$; first suffix weight 24 |
| Chaining-value filtering | Eliminate message variables using same-column and padding relations | Linear $E_C(\Delta CV)$ bucketing conditions and local DirectNL rejection |
| Candidate ordering | Score locally admissible input differences with $E_{\mathrm{cond}}$ | Prioritize candidates before nonlinear solving |
| Joint filtering | Eliminate difference and value constraints together | Stored RREF calibration rejects 130 of 350 tested candidates before SAT |
| Connector solving | Encode the ten-bit $(\Delta b,b)$ relation of each active $\chi$ position | Compact nonlinear constraint system |
| Suffix aggregation | Retain two admissible continuations | Model probability doubles relative to either new characteristic |
| Enumeration | Traverse the affine space in Gray-code order; reject failed transitions early | Lower per-candidate implementation cost |

For a state $A$, same-column cancellation gives

$$
\theta(A)[x,y,z]\oplus\theta(A)[x,y',z]
=A[x,y,z]\oplus A[x,y',z].
$$

The capacity-only lane pairs are $(15,20),(16,21),(17,22),(13,18),(18,23),(14,19),(19,24)$, giving 448 scalar relations. The $p$ fixed padding positions in lane 12 supply $p=4$ or $8$ additional relations. Thus 452 or 456 relations involve only capacity/padding values before message-variable elimination. These relations are distinct from the resulting $E_C$ constraint count.

The ranking score is

$$
E_{\mathrm{cond}}(\Delta CV)=\sum_j\log_2|\mathcal S_j(\Delta CV)|,
$$

where $\mathcal S_j$ contains the locally allowed input differences at active $\chi$ position $j$. Empty sets trigger DirectNL rejection; nonempty-set counts provide a heuristic ranking of the remaining pairs.

## Stage counts and measured costs

The columns refer to the completed 1660-bit and 207-byte runs, respectively.

| Stage | 1660-bit run | 207-byte run |
| --- | ---: | ---: |
| Prefix generation | $N=2^{28}$ | $N=2^{30}$ |
| Pairs satisfying $E_C$ | approximately $6.71\cdot10^7$ | approximately $1.074\cdot10^9$ |
| Pairs retained for connector search | 9,464 | 4,883 |
| Prefix generation and filtering | 0.762 s | 8.920 s |
| SAT search to viable connector | 3.969 s | 2.137 s |
| Affine message-space dimension | 85 | 72 |
| Suffix sweep size $K$ | approximately $2^{37.55}$ pairs | approximately $2^{37.55}$ pairs |
| Suffix sweep | 1.853 s | 2.053 s |
| Host setup, serialization, checking | approximately 6.92 s | approximately 7.18 s |
| Total | **13.50 s** | **20.29 s** |

Filtering reduces the rounded compatible-pair counts by factors $2^{12.79}$ and $2^{17.75}$. These factors describe the candidate lists entering the subsequent search. A separate RREF calibration uses 220 SAT calls for five satisfiable connectors; see the [experimental table](experimental_validation.md).

## Suffix probability and expected trial count

The first suffix transition has DDT weight $w_1=24$. At $\Delta\beta_2$, six active $\chi$ rows admit four output differences each, and one admits eight. Enumerating

$$
4^6\cdot8=32768
$$

intermediate differences gives two collision-compatible branches. Each has second-transition weight $15$ and final digest-class weight $1$. Their intermediate differences are distinct, so the DDT-model sum is

$$
p_{23}=2^{-16}+2^{-16}=2^{-15},\qquad
p_{\mathrm{suffix}}=2^{-24}p_{23}=2^{-39}.
$$

The associated unamplified expected search budget with trial-by-trial stopping is $1/p_{\mathrm{suffix}}=2^{39}$ candidate pairs. The estimate assumes that sampled values in the chosen connector space follow the DDT transition model. Under an additional independent-trial approximation, $K$ candidates have success probability $1-(1-p_{\mathrm{suffix}})^K$; a budget of $2^{39}$ then corresponds to about 63.2% success. The implemented GPU search stops at batch boundaries; its expected evaluated-pair count is $2^{39.256774}$ under the same model, as derived in the [total-time calculation](total_time_complexity.md).

The completed sweeps enumerate selected affine spaces; the [experimental table](experimental_validation.md) reports their survivor counts and collision yields.

## Prefix scale and total work

For a list of $N$ prefixes and a uniformly sampled pair success probability $q$, the expected number of solvable connector pairs is

$$
\binom{N}{2}q.
$$

The stored RREF calibration estimates $\log_2\widehat q=-49.68$, giving

$$
\log_2N\approx\frac{1-\log_2\widehat q}{2}=25.34
$$

for one expected connector under this population model. This estimate uses the calibration's score-selection and effective-draw weighting. The completed runs use the list sizes in the table above.

To express total work, define $c_{\mathrm{CV}},c_{\mathrm{filter}},c_{\mathrm{SAT}},c_{\mathrm{pair}}$ in a common operation unit. Let $N_{\mathrm{filter}},N_{\mathrm{SAT}}$ count filtering and solver calls, and let $K$ count suffix trials. Then

$$
T=T_{\mathrm{pre}}+Nc_{\mathrm{CV}}
 +N_{\mathrm{filter}}c_{\mathrm{filter}}
 +N_{\mathrm{SAT}}c_{\mathrm{SAT}}
 +Kc_{\mathrm{pair}}+T_{\mathrm{verify}}.
$$

For an expected full-attack cost, the counts include rejected connectors and restarted spaces. The [total-time calculation](total_time_complexity.md) uses the predecessor's 4-round permutation unit and a complete workstation charge based on the reported GPU and aggregate CPU benchmarks. Let $a$ be the calibrated preparation and other non-suffix cost in seconds, $b$ the batch duration, $q$ the batch success probability, and $q_{13}$ the success probability within thirteen batches. The workstation's combined permutation rate is $R_\Sigma=5.70\cdot10^{10}$. With costs calibrated to the completed runs, independent DDT-model trials, and up to thirteen batches per prepared space before restarting, the estimate is

$$
\widehat T_{\mathrm{total}}=R_\Sigma\left(\frac{a}{q_{13}}+\frac{b}{q}\right),
$$

The resulting total-work estimates are approximately $2^{39.9}$ and $2^{40.4}$ permutation equivalents for the two formats, accounting for host time and reserved workstation resources.

In the completed runs, the wall-time sums are

$$
0.762+3.969+1.853+6.92=13.504\ \mathrm{s},
$$

$$
8.920+2.137+2.053+7.18=20.290\ \mathrm{s}.
$$

Exact end-to-end timings recorded by the runs are 13.497 s and 20.286 s.

## Storage

Prefix generation and bucketing allocate 5.37 GiB for $2^{28}$ entries and 21.21 GiB for $2^{30}$ entries on the GPU. The affine bases have dimensions 85 and 72. For the complete attack, peak memory is

$$
M_{\mathrm{peak}}=\max_t\sum_{L\in\mathcal L(t)}\operatorname{bytes}(L),
$$

where $\mathcal L(t)$ contains all simultaneously live lists, indices, solver data, and device buffers.
