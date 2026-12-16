# First Practical Collisions on the 3-Round Monolith-64 2-to-1 Compression Function

<!-- Abstract: 100–200 English words; actual count: 163 (excluding math and citation links). -->

## Abstract

<!-- abstract:start -->
We present the first practical collisions on the 3-round Monolith-64 2-to-1 compression function $H(L,R)=\operatorname{Trunc}_4(P_3(L\parallel R))+L$ [[GKL+24]](#ref-gkl24), with full `Bars`, `Bricks` and `Concrete` layers and the full 256-bit digest. The best previous compression-function attack, by Bak et al. [[BJGP25]](#ref-bjgp25) at FSE 2026 (ToSC 2025(3)), covers 2 rounds at $2^{32.02}$ field operations ($\omega=2.807$); Liu et al. [[LKG+24]](#ref-lkg24) at FSE 2025 (ToSC 2024(4)) attack the sponge mode only. Our 3-round attack costs $2^{35.45}$ field operations at $\omega=2.37$ ($2^{41.99}$ at $\omega=2.807$) in the dense Gröbner-basis model, and $2^{28.9}$ operations as measured with sparse solvers.

A 1-dimensional integer kernel of the circulant MDS matrix keeps all round-1 and round-3 `Bars` inactive and confines the round-2 `Bars` differences to 15 bits. Stage 1 chains the four active round-2 `Bars` exactly by a 2-dimensional lattice search in $2^{16}$ iterations; Stage 2 solves 11 sparse quadratic equations of ideal degree 896 without linearizing any S-box. On one server we obtained 10 distinct collisions, five under each of two round-constant schedules, in 4.9–7.0 s per pair with at most 64 MB of memory.
<!-- abstract:end -->

## Results overview

Target: the Monolith-64 permutation $P_3$ reduced to 3 of its 6 rounds ($p=2^{64}-2^{32}+1$, state $t=8$ words, $u=4$ `Bars` lanes), used in the 2-to-1 feed-forward compression mode $H(L,R)=\operatorname{Trunc}_4(P_3(L\parallel R))+L \bmod p$ with a 4-word (256-bit) digest [[GKL+24]](#ref-gkl24). There is no IV in this mode. Work is counted in $\mathbb{F}_p$ operations under the dense Macaulay/FGLM model with the two exponents used in the literature ($\omega=2.37$ as in [[LKG+24]](#ref-lkg24), $\omega=2.807$ as in [[BJGP25]](#ref-bjgp25)); the measured sparse operation count is listed separately.

| Result / format (2-to-1 compression, full 256-bit digest) | Total work ($\omega=2.37$ / $\omega=2.807$) | Complete instances / measured time |
| --- | ---: | --- |
| Generic birthday bound | $2^{128}$ | — |
| Bak et al. [[BJGP25]](#ref-bjgp25) (ToSC 2025(3); FSE 2026), 2-round | Not reported / $2^{32.02}$ | Theoretical estimate |
| **This work, 3-round** | **$2^{35.45}$ / $2^{41.99}$** (sparse, measured: $2^{28.9}$) | **10 distinct pairs**, 4.9–7.0 s per pair, $\le 64$ MB |

## A representative collision pair

The pair below collides under the 3-round Monolith-64 compression function with the `N6_truncated` round constants: the official 6-round SHAKE128 constants of [[GKL+24]](#ref-gkl24), of which the first two rounds are kept and the last round uses the zero constant. Each message $M=(L\parallel R)$ consists of eight field elements in $[0,p-1]$, printed as 16-digit big-endian hexadecimal integers ($L$ on the first line, $R$ on the second); no padding is involved. The digest is $H(M)=(P_3(M)_{0..3}+L) \bmod p$. The other nine pairs, including five under the `NR_tosc2024` schedule (constants re-derived for a 3-round instance, as in [[LKG+24]](#ref-lkg24)), are in the machine-readable file.

**Message M (8 field elements, 512 bits)**

```text
4a75d6421a18a6e3 ff0812fa1506312e 76e8de92c66e245f 3b5109ddc6f28e92
02c6192b6efe57cf 960842044a8bf93b 80b22de0e09a4286 4d80ce306be7c903
```

**Message M' (8 field elements, 512 bits)**

```text
bdaa4628148082f7 c2cc22a219cbe966 c95a513004449e56 7725a63e1402a325
92284b855099ed4d b2178d02c0d08c11 4ecc2a819ca56cd4 7e3e43a5c6adf82f
```

**Common digest (4 field elements, 256 bits)**

```text
fcc615c88736778f eb9f18d7ddcbcfb6 2b9f0c4b747071a9 91fbb88cd82c7472
```

Whitespace only separates 64-bit field elements.

[Verification program (Python)](verification/verify_collisions.py) · [Machine-readable pairs](verification/collisions.json)

```bash
python3 verification/verify_collisions.py --markdown abstract_3r_monolith64_compression_practical_collision.md
```

Requires only the Python 3 standard library. The script checks the official 6-round Monolith-64 known-answer tests for $t=8$ and $t=12$, recomputes all 10 stored pairs under their round-constant schedules, and parses the three blocks above from this file to confirm $M\ne M'$ and $H(M)=H(M')$.

## Figures and tables

![Attack geometry of the 3-round collision on the Monolith-64 2-to-1 compression function](figures/monolith64_3r_compression_geometry.png)

**Figure 1.** Two-stage geometry of the 3-round attack ($t=8$, $u=4$). The 1-dimensional MDS kernel zeroes lanes 4–6 of $\Delta X^{(2)}$, so Stage 1 (green) only has to chain the four round-2 `Bars` and make $\Delta X^{(3)}_{0..3}=0^4$; Stage 2 (yellow) solves rounds 1 and 3 so that the truncated output difference cancels the feed-forward difference $\Delta L$ (blue), giving $\Delta H=0^4$.

- [Results comparison](tables/results_comparison.md)
- [Technical improvements, complexity breakdown and experiments](tables/complexity_breakdown.md)
- [Editable TikZ figure source](figures/monolith64_3r_compression_geometry.tex) · [Vector PDF](figures/monolith64_3r_compression_geometry.pdf)

## References

- <a id="ref-gkl24"></a>**[GKL+24]** L. Grassi, D. Khovratovich, R. Lüftenegger, C. Rechberger, M. Schofnegger, and R. Walch. *Monolith: Circuit-Friendly Hash Functions with New Nonlinear Layers for Fast and Constant-Time Implementations*. IACR Transactions on Symmetric Cryptology (ToSC), 2024(3), 44–83 (presented at FSE 2025). [Published paper](https://doi.org/10.46586/tosc.v2024.i3.44-83).
- <a id="ref-lkg24"></a>**[LKG+24]** F. Liu, K. Koschatko, L. Grassi, H. Yan, S. Chen, S. Banik, and W. Meier. *Opening the Blackbox: Collision Attacks on Round-Reduced Tip5, Tip4, Tip4' and Monolith*. IACR Transactions on Symmetric Cryptology (ToSC), 2024(4), 97–137 (presented at FSE 2025). [Published paper](https://doi.org/10.46586/tosc.v2024.i4.97-137) · [ePrint 2024/1900](https://eprint.iacr.org/2024/1900).
- <a id="ref-bjgp25"></a>**[BJGP25]** A. Bak, G. Jazeron, P. Galissant, and L. Perrin. *Attacking Split-and-Lookup-Based Primitives Using Probabilistic Polynomial System Solving: Applications to Round-Reduced Monolith and Full-Round Skyscraper*. IACR Transactions on Symmetric Cryptology (ToSC), 2025(3), 337–367 (presented at FSE 2026). [Published paper](https://doi.org/10.46586/tosc.v2025.i3.337-367).
- <a id="ref-fau99"></a>**[Fau99]** J.-C. Faugère. *A New Efficient Algorithm for Computing Gröbner Bases (F4)*. Journal of Pure and Applied Algebra, 139(1–3), 61–88, 1999. [Published paper](https://doi.org/10.1016/S0022-4049(99)00005-5).
