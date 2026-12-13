# Technical Improvements, Complexity Breakdown and Experiments

Notation follows Figures 1 and 2 of the [main file](../abstract_3r_tip4_official_modes_practical_collision.md): $\Delta S_r$ is the state difference after round $r$, words 0–3 carry the S&L boxes, words 4–15 the $x^7$ boxes, and words 12–15 form the capacity. $s_1$ and $t_1$ are the numbers of active S&L and $x^7$ boxes in round 2. Work is counted in $\mathbb{F}_p$ multiplications for $p=2^{64}-2^{32}+1$.

## 1. Technical improvements

1. **Homogeneous kernel in round 1.**
   *Bottleneck:* in the attack of [[LKG+24]](../abstract_3r_tip4_official_modes_practical_collision.md#ref-lkg24) (Sect. 5.3), Stage 1 fixes $s_1=1$ and $t_1=4$ and leaves 4 inhomogeneous equations of degree 42 in 4 variables. Their ideal degree is the Bézout bound $42^4=3{,}111{,}696$, and FGLM costs $4\cdot d_{\mathcal{I}}^3\approx 2^{66.71}$ multiplications ($2^{66.8}$ as rounded in the paper).
   *New step:* the four S&L inputs are solved linearly so that the capacity residual cancels and the offsets of the eight inactive $x^7$ boxes 8–15 vanish ($b_{8..15}=0$); Stage 1 takes 0.08 s, with a 1-byte carry-free S&L transition of probability $2^{-7}$. Writing the inputs of boxes 8–15 as $U^{1/7}\cdot L(\lambda_1,\lambda_2,\lambda_3)$ removes the symmetry under seventh roots of unity.
   *Local gain:* the ideal degree drops sevenfold to $444{,}528$, and all four round-3 S&L boxes stay inactive with probability 1.

2. **Degree drop and nested resultant.**
   The constant term of each round-3 collision polynomial in $U$ is a field scalar, so $\tilde F_r=(a_{r,0}F_0-a_{0,0}F_r)/U$ has degree 5 in $U$ instead of 6. Eliminating $U$ with fraction-free $5\times 5$ Bézoutian cofactors, reducing modulo a degree-245 polynomial, and applying number-theoretic transforms of length $N_2=12{,}288$ and half-GCD resultants turns elimination into $\mathcal{O}(d_{\mathcal{I}}\cdot N_2)$ independent evaluations with a 250 KiB working set per thread.

3. **Interpolation and root finding.**
   The outer resultant of degree $444{,}528$ is reconstructed from $444{,}529$ values on a subgroup of size $15\cdot 2^{15}=491{,}520$ by $q$-binomial interpolation (0.914 s, 64 extra check points), and its roots are found by Cantor–Zassenhaus (106.5 s). No Magma is used.

4. **Variable-length mode: from digest words to capacity words.**
   In the variable-length mode the first block $B$ overwrites words 0–11 of the zero state, the capacity starts at $IV=0^4$, and the second block (a suffix block, or the padding block $1\,0^{11}$ for the empty suffix) overwrites words 0–11 again. A collision on words 12–15 after the first permutation therefore makes the full 16-word state equal after the second absorption, for every suffix.
   *Bottleneck:* a generic search for such a collision costs $2^{128}$ permutation calls, and the analysis of [[LKG+24]](../abstract_3r_tip4_official_modes_practical_collision.md#ref-lkg24) covers only the fixed-length mode.
   *New step:* the Stage-2 equations of the fixed-IV attack are written for output rows 12–15 instead of rows 0–3; the Stage-1 connector (one S&L box with a 1-byte transition of probability $2^{-7}$, four active $x^7$ boxes, offsets of boxes 8–15 set to zero) is unchanged.

## 2. Stage-by-stage complexity (one Stage-1 seed)

The outer sweep uses $444{,}593$ points: $444{,}529$ interpolation points and 64 check points. The capacity rows 12–15 have the same polynomial structure as the digest rows 0–3, so the counts below hold for both modes; measured times are for the fixed-length run, with the variable-length run in Section 3.

| Stage | Calls / points | Cost per call ($\mathbb{F}_p$-mul) | Time contribution ($\mathbb{F}_p$-mul) | Live memory | Notes |
| --- | ---: | ---: | ---: | --- | --- |
| 1. Stage-1 connector ($s_1=1$, $t_1=4$, $b_{8..15}=0$) | 1 seed | $\approx 2^{15}$ | negligible ($<0.1$ s) | $<1$ MiB | S&L transition probability $2^{-7}$ |
| 2. Pole factor $L(\lambda_3)$, degree $74{,}088$ | $81{,}920$ points | $\approx 2.46\times 10^{7}$ | $2.01\times 10^{12}$ ($2^{40.87}$) | $<64$ MiB | Reusable across seeds |
| 3. Inner $5\times 5$ Bézoutian–NTT, XGCD, traces | $444{,}593\times 12{,}288$ | $466{,}430$ | $2.548\times 10^{15}$ ($2^{51.18}$) | 250 KiB per thread | 99.34% of the sweep |
| 4. Outer inverse NTT (3×) and half-GCD (2×) | $444{,}593$ points | $3.82\times 10^{7}$ | $1.70\times 10^{13}$ ($2^{43.95}$) | $<2$ MiB per thread | 0.66% of the sweep |
| 5. $q$-binomial interpolation and NTT of length $491{,}520$ | 1 polynomial | $4.77\times 10^{7}$ | $2^{25.51}$ | $\approx 160$ MiB | Measured 0.914 s; 64/64 checks pass |
| 6. Cantor–Zassenhaus roots, degree $444{,}528$ | 1 polynomial | $4.79\times 10^{9}$ | $2^{32.16}$ | $\approx 320$ MiB | Measured 106.5 s; back-substitution $<2$ s |
| **Total per seed** | — | — | **$2.567\times 10^{15}$ ($2^{51.19}$)** | **$<1$ GiB per node** | $\approx 2^{41.32}$ 3-round Tip4 evaluations |
| **Expected total** | $1/(1-e^{-1})\approx 1.582$ seeds | — | **$4.061\times 10^{15}$ ($2^{51.85}$)** | **$<1$ GiB per node** | $\approx 2^{41.98}$ 3-round Tip4 evaluations |

$$T_{\mathrm{seed}} = 444{,}593\cdot\bigl(12{,}288\cdot 466{,}430 + 331{,}785 + 37{,}836{,}982\bigr) + T_L + T_{\mathrm{interp}} + T_{\mathrm{roots}} \approx 2.567\times 10^{15} \approx 2^{51.19}.$$

1. **Seeds.** Treating the outer resultant as a random polynomial of degree $444{,}528$ over $\mathbb{F}_p$, it has a root with probability $q=1-e^{-1}\approx 0.632$, so the expected cost is $T_{\mathrm{seed}}/q\approx 2^{51.85}$. The FGLM baseline of [[LKG+24]](../abstract_3r_tip4_official_modes_practical_collision.md#ref-lkg24) is also a per-seed cost ($2^{66.71}$ per seed, $2^{67.37}$ expected), so both comparisons give a 15.5-bit reduction.
2. **Calibration.** One Tip4 round costs $12\cdot 4=48$ multiplications in the $x^7$ boxes, 8 Montgomery multiplications in the S&L boxes and $16^2=256$ in the MDS layer, i.e. 312 per round and 936 ($2^{9.87}$) for 3 rounds.
3. **Memory.** Per-thread working sets are about 250 KiB during the sweep and below 400 MiB during interpolation and root finding; a dense FGLM matrix for $d_{\mathcal{I}}=3{,}111{,}696$ would need terabytes.

## 3. Practical experiments

| Item | Prediction | Fixed-length mode | Variable-length mode |
| --- | --- | --- | --- |
| Degree of the outer resultant | $444{,}528=42^4/7$ | Exactly $444{,}528$; 64/64 extra check points agree | Exactly $444{,}528$; 64/64 extra check points agree |
| Degree of the pole factor | $74{,}088=42^3$ | Exactly $74{,}088$ | — |
| Root on a given seed | probability $1-e^{-1}\approx 63.2\%$ | One root on Stage-1 seed 1 | One root on Stage-1 seed 1 |
| $q$-binomial interpolation / Cantor–Zassenhaus | — | 0.914 s / 106.5 s | 0.88 s / 96.0 s |
| Complete result | — | **1 pair**, all 4 digest words equal | **1 inner collision**, all 4 capacity words equal; suffixes of 0, 1, 12 and 25 words give identical final states and digests |
| Wall-clock time | — | 10.9 h on 5 CPU nodes (one Xeon with AVX-512, four EPYC with AVX2) | 7.1 h on a multi-node CPU cluster |

- **Memory:** less than 1 GiB per node in both runs.
- **Verification:** `python3 verification/verify_collisions.py --markdown abstract_3r_tip4_official_modes_practical_collision.md` (Python 3 standard library only).
