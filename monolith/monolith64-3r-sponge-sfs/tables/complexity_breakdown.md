# Technical Improvements, Complexity Breakdown and Experiments

Notation follows Figure 1 of the [main file](../abstract_3r_monolith64_sponge_sfs_practical_collision.md): $\Delta S^{(0)}=(\Delta M\parallel 0^4)$ is the input difference, $\Delta X^{(r)}$ the difference at the input of round $r$, and lanes 0–3 carry the `Bars` S-boxes. Work is counted in $\mathbb{F}_p$ operations for $p=2^{64}-2^{32}+1$.

## 1. Technical improvements

1. **1-dimensional kernel of $M_{12}$ (rounds 1–2).**
   *Bottleneck:* [[LKG+24]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-lkg24) (Sect. 7.3) handles the active `Bars` with costs that grow to $2^{116.7}$, and the probabilistic approach of [[BJGP25]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-bjgp25) (§5.5.4) reaches $2^{205.53}$.
   *New step:* no round-1 `Bar` is active, and $(M_{12}\,\Delta Z^{(1)})_{4..10}=0^7$. After dividing by the common factor 4, the kernel image is

   $$\Delta X^{(2)} = \lambda\,(-3742237977,\; 5039694528,\; 3229641209,\; 9628541593,\; 0^7,\; -3659055433),$$

   the unique shortest such vector ($\approx 2^{33.16}$; the next one has length $\approx 2^{51.15}$).
   *Local gain:* lanes 4–10 drop out of round 2 and the four active `Bars` differences fit in 34 bits.

2. **Exact lattice Stage 1 (round 2).**
   Byte 4 of each active `Bar` input is packed with its upper 24 bits, the boxes are made unbalanced (`Bar` 1 is tightened, `Bars` 2 and 3 are widened), and the condition $(M_{12}\,\Delta Z^{(2)})_{0..3}=0^4$ is solved by integer extended Euclid and 2-dimensional Gauss reduction, using an 8 KB table that stays in the L1 cache. One solution is expected after $2^{38.37}$ iterations over $x_0$ ($2^{39.44}$ Gauss calls). This makes $\Delta X^{(3)}_{0..3}=0^4$, so no round-3 `Bar` is active.

3. **Sparse Stage 2 (rounds 1 and 3).**
   Eliminating three variables symbolically leaves 17 equations with measured solving degree $D_{\mathrm{sol}}=12$, a Gröbner basis of 6,719 polynomials and ideal degree $d_{\mathcal{I}}=66{,}816$. The multiplication matrix has $\mathrm{nnz}=502{,}967{,}223$; a 16-wide Block Wiedemann step replaces dense FGLM.

## 2. Stage-by-stage complexity (one collision)

| Stage / ID | Calls or candidates | Cost per call | Time contribution | Live memory | Conditions / source |
| --- | --- | --- | --- | --- | --- |
| S1: kernel and lattice enumeration (round 2) | $2^{38.37}$ values of $x_0$ ($2^{39.44}$ Gauss calls) | integer arithmetic, $\mathcal{O}(1)$ | measured 12.1 min (CPU) | KB-size tables | Exact chaining of 4 `Bars`; expected 1 solution |
| S2a: F4, 17 variables | 1 | dense $\binom{29}{12}^{\omega}$ | $2^{60.74}$ ($\omega=2.37$) / $2^{71.94}$ ($\omega=2.807$); measured 47.6–48.4 min | up to 44.6 GB | $D_{\mathrm{sol}}=12$; $5.53\text{M}\times 5.60\text{M}$ matrix, 0.009% dense |
| S2b: multiplication matrix | 1 | — | measured 8.6–9.5 min | — | $\mathrm{nnz}=502{,}967{,}223$ |
| S2c: Block Wiedemann (16-wide, AVX-512 IFMA) | 1 | $2\cdot 8{,}384\cdot 16\cdot \mathrm{nnz}$ | $2^{46.94}$ ops; measured 44.6–49.9 min | — | Sequence length 8,384 |
| S2d: matrix minimal polynomial and roots | 1 | — | measured 16.9–18.0 min (root finding 4.58 s) | — | FLINT PM-basis, Cantor–Zassenhaus |
| S2e: back-substitution and full check | 1 | — | measured 67–81 s | small | Recovers $(M,M',IV^*)$ |

$$T_{\mathrm{dense}}(\omega)=\binom{29}{12}^{\omega} \approx 2^{60.74}\ (\omega=2.37),\quad 2^{71.94}\ (\omega=2.807);\qquad T_{\mathrm{BW}} = 2\cdot 8{,}384\cdot 16\cdot 502{,}967{,}223 \approx 2^{46.94}.$$

1. **Comparison basis.** $\binom{n_v+D_{\mathrm{sol}}}{D_{\mathrm{sol}}}^{\omega}$ is the dense Macaulay bound used by [[LKG+24]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-lkg24) and [[BJGP25]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-bjgp25); with $n_v=17$ and the measured $D_{\mathrm{sol}}=12$ it gives the headline figures. The Block Wiedemann count is the operation count of the step that dominates our implementation.
2. **Memory.** Peak resident memory is 36.6–44.6 GB, dominated by F4 and the sparse multiplication matrix.
3. **Stage 1 is single-threaded integer work** and is separate from the Stage-2 wall time.

## 3. Practical experiments

| Item | Prediction | Observation |
| --- | --- | --- |
| Stage-1 hit | 1 expected in $2^{38.37}$ iterations | First 64-bit hit after 12.1 min of CPU time |
| Stage-2 ideal | $d_{\mathcal{I}}=66{,}816$, $D_{\mathrm{sol}}=12$ | Measured exactly on both instances |
| Stage-2 wall time | — | 7,298 s (`NR_tosc2024`) and 7,310 s (`N6_truncated`), 64–96 threads |
| Complete collisions | — | **2 pairs**, one per round-constant schedule, both with $IV^*\ne 0^4$ |

- **Software and hardware:** CPU-only Linux servers with AVX-512; 64-bit-prime build of msolve [[BES21]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-bes21) for F4; AVX-512 IFMA Block Wiedemann; FLINT 3.4.0 for the polynomial-matrix step and root finding.
- **Round constants:** `NR_tosc2024` re-derives the SHAKE128 constants with the round number 3 in the seed, as in [[LKG+24]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-lkg24); `N6_truncated` keeps the first two rounds of the official 6-round constants. Both set the last-round constant to zero.
- **Verification:** `python3 verification/verify_collisions.py --markdown abstract_3r_monolith64_sponge_sfs_practical_collision.md` (Python 3 standard library only).
