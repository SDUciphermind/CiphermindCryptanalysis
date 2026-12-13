# Technical Improvements, Complexity Breakdown and Experiments

Notation follows Figure 1 of the [main file](../abstract_3r_monolith64_compression_practical_collision.md): $\Delta X^{(r)}$ is the difference at the input of round $r$ (after the initial `Concrete` layer for $r=1$), and lanes 0–3 carry the `Bars` S-boxes. Work is counted in $\mathbb{F}_p$ operations for $p=2^{64}-2^{32}+1$.

## 1. Technical improvements

1. **1-dimensional MDS kernel (rounds 1–2).**
   *Bottleneck:* each active `Bar` in a random difference costs a probabilistic transition or an S-box linearization; the 2-round attack of [[BJGP25]](../abstract_3r_monolith64_compression_practical_collision.md#ref-bjgp25) repeats a probabilistic solve 50 times and does not extend to 3 rounds.
   *New step:* choose $\Delta X^{(1)}=(0^4,\delta_4,\delta_5,\delta_6,\delta_7)$, so no round-1 `Bar` is active, and require $(M_8\,\Delta Z^{(1)})_{4,5,6}=0^3$. This leaves a unique 1-dimensional kernel with primitive integer image

   $$\Delta X^{(2)} = \lambda\,(6980,\; 19148,\; -3076,\; -1021,\; 0,\; 0,\; 0,\; 14929).$$

   *Local gain:* lanes 4–6 drop out of round 2, and the four active `Bars` differences fit in 15 signed bits ($19{,}148<2^{15}$).

2. **Exact 2-dimensional lattice Stage 1 (round 2).**
   *Bottleneck:* chaining four active 64-bit `Bars` with arbitrary differences costs $\mathcal{O}(p)=2^{64}$.
   *New step:* restrict the low 16 bits $x_i$ of each active input so that $0\le x_i+\alpha_i<2^{16}$; the upper 48 bits of the two inputs then coincide, so their `Bar` outputs cancel, and $(M_8\,\Delta Z^{(2)})_{0..3}=0^4$ becomes bounded modular congruences enumerated by weighted 2-D Gauss reduction.
   *Local gain:* $58{,}556\approx 2^{15.84}$ iterations per $\lambda$ instead of $2^{64}$, with zero linearization; $\Delta X^{(3)}_{0..3}=0^4$ makes all round-3 `Bars` inactive.

3. **Sparse Stage 2 (rounds 1 and 3 with feed-forward).**
   The four feed-forward equations are linear in $(u_7,\delta_5,\delta_6,\delta_7)$ and are eliminated symbolically. What remains are 11 sparse quadratic equations with solving degree $D_{\mathrm{sol}}=7$ and ideal degree $d_{\mathcal{I}}=896$, solved by F4 [[Fau99]](../abstract_3r_monolith64_compression_practical_collision.md#ref-fau99), a sparse Krylov minimal polynomial of the $896\times 896$ multiplication matrix, univariate root finding and back-substitution.

## 2. Stage-by-stage complexity (one Stage-1 hit)

| Stage / ID | Calls or candidates | Cost per call | Time contribution | Live memory | Conditions / source |
| --- | --- | --- | --- | --- | --- |
| S0: kernel and 16-bit `Bar` tables | 1 per $\lambda$ | $3\times 2^{16}$ table entries | $\approx 2^{17.6}$ ops ($<2$ ms) | $\approx 2.5$ MB | Kernel image above |
| S1: 16-bit 2-D Gauss enumeration (round 2) | $58{,}556\approx 2^{15.84}$ values of $x_0$ | $\approx 2^{6}$ ops | $\approx 2^{22}$ ops | $\approx 3$ MB | Exact chaining of 4 `Bars`; $\Theta(1)$ hits per $\lambda$ |
| S2a: F4, 11 variables, quadratic | 1 per hit | dense $\binom{18}{7}^{\omega}$; sparse $9.68\times 10^{7}$ | $2^{35.45}$ ($\omega=2.37$) / $2^{41.99}$ ($\omega=2.807$); measured $2^{26.53}$ | 32.1–64.1 MB | $D_{\mathrm{sol}}=7$, $d_{\mathcal{I}}=896$ |
| S2b: minimal polynomial (sparse Krylov) | 1 per hit | $4d_{\mathcal{I}}\,\mathrm{nnz}+2d_{\mathcal{I}}^2$ | $2^{28.60}$ | $\approx 15$ MB | $\mathrm{nnz}=112{,}694$ |
| S2c: roots, back-substitution, round-1 `Bars` inversion | 1 per hit | univariate degree 896 | $2^{21.03}$ | $<10$ MB | Recovers $(M,M')$ |
| S3: full 3-round check | 1–2 roots | 2 evaluations | negligible | negligible | No false positives observed |

$$T_{\mathrm{dense}}(\omega) = T_{\mathrm{S1}} + \binom{18}{7}^{\omega} + 11\cdot 896^{\omega} + C_{\mathrm{univ}}(896) \approx 2^{35.45}\ (\omega=2.37),\quad 2^{41.99}\ (\omega=2.807).$$

$$T_{\mathrm{sparse}} = 2^{22} + 2^{26.53} + 2^{28.60} + 2^{21.03} \approx 2^{28.92}\ \text{operations per Stage-1 hit}.$$

1. **Success probability.** The univariate polynomial of degree 896 behaves like a random polynomial over $\mathbb{F}_p$ and has a root with probability $q=1-e^{-1}\approx 0.632$. The expected cost per collision is therefore $T_{\mathrm{sparse}}/q\approx 2^{29.58}$ operations; observed: 7 of 14 Stage-2 trials had roots.
2. **Memory.** The F4 step dominates at 32.1 MB resident memory in typical runs and 64.1 MB at most.
3. **Units.** $\binom{18}{7}^{\omega}$ is the dense Macaulay bound used by [[LKG+24]](../abstract_3r_monolith64_compression_practical_collision.md#ref-lkg24) and [[BJGP25]](../abstract_3r_monolith64_compression_practical_collision.md#ref-bjgp25) for $n_v=11$ variables at degree $D_{\mathrm{sol}}=7$; the sparse counts are measured on the actual system.

## 3. Practical experiments

| Item | Prediction | Observation |
| --- | --- | --- |
| Stage-1 hits | $\Theta(1)$ per $\lambda$ in $\approx 2^{16}$ iterations | 11 hits in 4.46 s in total for $\lambda\in\{1,2,3\}$ (first hit after 145–167 ms, 1 thread) |
| Stage-2 root existence | $q\approx 63.2\%$ | 7 of 14 trials with at least one root |
| Stage-2 time per pair | — | F4 1.07–1.69 s, multiplication matrix 2.22–3.47 s, Krylov 0.52–0.56 s, roots 0.15–0.22 s; **4.92–7.01 s** per pair |
| Complete collisions | — | **10 distinct pairs** with 10 distinct digests: 5 under `N6_truncated`, 5 under `NR_tosc2024` |

- **Software and hardware:** Linux x86-64 multi-core server; Magma V2.29-3 (F4); C++17 OpenMP sparse Krylov / Berlekamp–Massey (8 threads).
- **Ablation:** with Magma's built-in `RepresentationMatrix` and `MinimalPolynomial` in place of the sparse Krylov step, Stage 2 takes 36.76 s instead of 4.92–7.01 s on the same system.
- **Outlier:** one of the 14 trials (`NR_tosc2024`, Stage-1 hit 4, no root) had a 31.7 s F4 step at 64.1 MB; the mean Stage-2 wall time over all 14 trials is 7.92 s.
- **Round constants:** `N6_truncated` keeps the first two rounds of the official 6-round SHAKE128 constants and sets the last-round constant to zero; `NR_tosc2024` re-derives the constants with the round number 3 in the seed, as in [[LKG+24]](../abstract_3r_monolith64_compression_practical_collision.md#ref-lkg24).
- **Verification:** `python3 verification/verify_collisions.py --markdown abstract_3r_monolith64_compression_practical_collision.md` (Python 3 standard library only).
