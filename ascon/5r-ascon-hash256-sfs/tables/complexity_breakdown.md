# Stepwise complexity and assumptions

## Notation and collision mechanism

Rounds are numbered $0,\ldots,r-1$. $X_i$ and $Y_i$ are the states immediately before and after the S-box layer of round $i$, with $X_i$ including that round's constant. Round constants cancel from differences, so $\Delta X_{i+1}=p_L(\Delta Y_i)$. Write $w_i$ for the sum of negative binary logarithms of the active DDT probabilities in round $i$, and $W_{012}=w_0+w_1+w_2$.

Let $U,U'$ be the permutation inputs before the first round constant is added. Then $\Delta U=\Delta X_0$. A rate-only input difference and a rate-only permutation output difference give

$$
\Delta U=(\delta_0,0^{256}),\qquad
P_r(U)\oplus P_r(U')=(\delta_1,0^{256}).
$$

Write $M=M_0\parallel M_1$ and $M'=M'_0\parallel M'_1$, with 64-bit data blocks. The common-IV first absorption gives $\delta_0=\Delta M_0$. Choosing second blocks with $\Delta M_1=\delta_1$ merges the states. Standard padding adds a third absorption block; four 64-bit squeeze blocks then give the full 256-bit collision. This final message construction and digest verification require only a constant number of additional permutation calls per successful pair.

## Cost accounting for the first practical 5-round SFS collisions

The seven practical collision pairs use new characteristics A, B, and C, of total weights 308, 308, and 307. Characteristic A (`m5r_rank00_w308`) has round weights $(2,16,57,133,100)$: a light 2-round prefix followed by a dense 3-round section. Active transitions with DDT entries two or four admit affine relations in their joint input/output representation; conditioning and relinearization handle the remaining quadratic relations. The solver cost depends on this algebraic structure and its candidate distribution.

| Stage | Work or relation | Cost interpretation |
| --- | --- | --- |
| Characteristic discovery | 28 affine-consistent characteristics | One-time offline search; reusable across attacks |
| Fixed-system preparation | Project onto the round-3 variables; precompute affine maps, tree partitions, and Schur data | One-time characteristic-dependent preprocessing |
| Outer enumeration, representative TURBO solver | $g=43$ guessed bits; $d_{\mathrm{eff}}=14$ | Solution-density estimate gives $2^{43-14}=2^{29}$ outer assignments per ordered solution |
| Incremental elimination and relinearization | Enumerate conditional solutions of rounds 2–4; prune inconsistent branches early | Captured in measured outer throughput |
| Early-round filtering | Check round 1 and round 0 constraints on surviving middle solutions | Included in the measured solver run |
| Message completion and verification | Absorb cancelling second blocks, pad, squeeze, compare | Constant extra work per retained pair |

For a characteristic of weight $w$ and $g$ outer guess bits,

$$
d_{\mathrm{eff}}=320-w+r_{\mathrm{red}},\qquad
\widehat N_{\mathrm{outer}}\approx2^{g-d_{\mathrm{eff}}},
$$

where $r_{\mathrm{red}}$ counts redundant affine equations and $\widehat N_{\mathrm{outer}}$ is the expected number of outer assignments per solution. At $v_{\mathrm{outer}}$ outer assignments/s and $v_{P_5}$ permutations/s, the enumeration cost converts to

$$
T_5\approx T_{\mathrm{prep}}+
2^{g-d_{\mathrm{eff}}}
\frac{v_{P_5}}{v_{\mathrm{outer}}}+T_{\mathrm{verify}}.
$$

The representative CPU run evaluates approximately $2^{28.81}$ outer assignments in 27.82 s on 112 threads, corresponding to $2^{37.25}$ $P_5$-equivalents for the $2^{29}$ budget.

## Static GAD improvement on the weight-310 characteristic

The static comparison uses first-5 constants on the 5-round characteristic in Table 26 of Liu et al. [[LLLQS25]](../abstract_5r_ascon_hash256_sfs_practical_collision.md#ref-lllqs25) (FSE 2026). Revised guess selection and algebraic elimination enforce additional constraints during construction, reducing residual constraints from 85 to 69 and lowering estimated candidate evaluations from $2^{85}$ to $2^{69}$ (a 16-bit reduction).

| Variant / stage | Modeled count | Per-unit accounting | Converted work |
| --- | --- | --- | --- |
| Static GAD baseline | $2^{85}$ candidate evaluations | Approximately $2^{1.5}$ gate-normalized $P_5$ equivalents/candidate | Approximately $2^{86.5}$ $P_5$ equivalents |
| Exact post-elimination | $2^{72}$ candidates | Approximately $2^{-0.04}$ gate-normalized $P_5$ equivalents/candidate | Approximately $2^{71.96}$ |
| Improved static GAD, 69 residual constraints | $2^{69}$ candidate evaluations | Approximately $2^{-1.60}$ gate-normalized $P_5$ equivalents/candidate | Approximately $2^{67.40}$ |
| Level-2 inner candidate checks | Approximately $2^{59.91}$ | One $P_5$ equivalent in the scalar cost model | $2^{59.91}$ |
| Level-2 outer block-LU | $2^{57}$ | $\frac{32^2}{2\cdot250}=2.048$ $P_5$ equivalents per solve | Approximately $2^{58.034}$ |
| TURBO outer traversal, including relinearization | $2^{53}$ outer assignments | Measured average $2^{8.6}$–$2^{9.5}$ $P_5$ equivalents/outer assignment | $2^{61.6}$–$2^{62.5}$ |
| TURBO relinearization-node diagnostic | Approximately $2^{55.36}$ nodes | About $2^{2.36}$ nodes per outer assignment | Included in TURBO throughput |

Let $C_{\mathrm{base}}\in\mathbb F_2^{85}$ and $C_{\mathrm{new}}\in\mathbb F_2^{69}$ be the residual constraint vectors of the baseline and improved static circuit. Under uniform residual constraints,

$$
\begin{aligned}
\widehat q_{\mathrm{base}}&=2^{-85}, &
\widehat N_{\mathrm{base}}&=\widehat q_{\mathrm{base}}^{-1}=2^{85},\\
\widehat q_{\mathrm{new}}&=2^{-69}, &
\widehat N_{\mathrm{new}}&=\widehat q_{\mathrm{new}}^{-1}=2^{69},\\
\frac{\widehat N_{\mathrm{base}}}{\widehat N_{\mathrm{new}}}&=2^{16}. &&
\end{aligned}
$$

Here $\widehat q$ is the per-candidate success probability and $\widehat N$ the expected candidate count to first success. The improved circuit uses 80 guessed bits, where $80-69=11=d_{\mathrm{eff}}$, and Z3 verification confirms the exact algebraic elimination step.

Summing the Level-2 terms gives

$$
T_{\mathrm{L2}}\approx T_{\mathrm{prep}}+2^{59.91}+2^{57}\cdot2.048
\approx T_{\mathrm{prep}}+2^{60.26}.
$$

With one $P_5$ modeled as 250 word operations and small elimination costing $32^2/2=512$ word operations, the exponent is 60.2576. For the static 69-constraint circuit, $5292/(64\cdot250)=0.33075$ $P_5$ equivalents per candidate yields exponent 67.404. See [the experiment table](experimental_validation.md) for the elimination and local recall tests.
