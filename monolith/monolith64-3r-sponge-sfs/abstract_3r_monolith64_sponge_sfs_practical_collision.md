# First Practical Semi-Free-Start Collisions on the 3-Round Monolith-64 Sponge

<!-- Abstract: 100–200 English words; actual count: 169 (excluding math and citation links). -->

## Abstract

<!-- abstract:start -->
We present the first practical semi-free-start (SFS) collisions on 3-round Monolith-64 in sponge mode ($t=12$, $r=8$, $c=4$) [[GKL+24]](#ref-gkl24): the attacker chooses a common capacity value $IV^*$ and two distinct one-block messages with the same 256-bit digest. Liu et al. [[LKG+24]](#ref-lkg24) at FSE 2025 (ToSC 2024(4)) gave a theoretical 3-round SFS attack costing $2^{116.7}$ field operations ($\omega=2.37$), and Bak et al. [[BJGP25]](#ref-bjgp25) at FSE 2026 (ToSC 2025(3)) estimated $2^{205.53}$ ($\omega=2.807$). In the same dense Gröbner-basis models our attack costs $2^{60.74}$ and $2^{71.94}$, about 56 and 134 bits lower; the sparse Block Wiedemann step that dominates in practice performs $2^{46.94}$ field operations.

A 1-dimensional integer kernel of the $12\times 12$ MDS matrix keeps all round-1 and round-3 `Bars` inactive and limits the four round-2 `Bars` differences to 34 bits. Stage 1 chains these `Bars` exactly by lattice reduction in $2^{38.37}$ iterations; Stage 2 solves 17 equations of ideal degree 66,816 without S-box linearization. We obtained two collisions, one under each of two round-constant schedules; after a 12.1-minute Stage-1 search, Stage 2 took about 2 hours per collision on a CPU server with 36.6–44.6 GB of memory.
<!-- abstract:end -->

## Results overview

Target: the Monolith-64 permutation $P_3$ reduced to 3 of its 6 rounds ($p=2^{64}-2^{32}+1$, $t=12$, $u=4$ `Bars` lanes) in the sponge mode with rate $r=8$, capacity $c=4$ and a 4-word (256-bit) digest [[GKL+24]](#ref-gkl24). In the semi-free-start model the attacker chooses a common capacity value $IV^*\in\mathbb{F}_p^4$ and distinct messages $M\ne M'\in\mathbb{F}_p^8$ with $P_3(M\parallel IV^*)_{0..3}=P_3(M'\parallel IV^*)_{0..3}$; the standard hash fixes $IV=0^{256}$, so these collisions do not apply to the hash function itself. Work is counted in $\mathbb{F}_p$ operations under the dense Macaulay/FGLM model; "Not reported" means the cited paper gives no figure for that exponent.

| Result / format (3-round sponge, SFS, 256-bit digest) | Total work ($\omega=2.37$ / $\omega=2.807$) | Peak host memory | Complete instances / measured time |
| --- | ---: | ---: | --- |
| Generic birthday bound | $2^{128}$ | — | — |
| Bak et al. [[BJGP25]](#ref-bjgp25) (ToSC 2025(3); FSE 2026), §5.5.4 | Not reported / $2^{205.53}$ | Not reported | Theoretical estimate |
| Liu et al. [[LKG+24]](#ref-lkg24) (ToSC 2024(4); FSE 2025), Sect. 7.3 | $2^{116.7}$ / Not reported | Not reported | Theoretical estimate |
| **This work** | **$2^{60.74}$ / $2^{71.94}$** (sparse, Block Wiedemann: $2^{46.94}$) | **36.6–44.6 GB** | **2 pairs**; Stage 1 12.1 min, Stage 2 about 2 h per pair (CPU only) |

## A representative collision pair

The pair below is a 3-round SFS collision under the `NR_tosc2024` round constants, re-derived from SHAKE128 for a 3-round instance as in [[LKG+24]](#ref-lkg24), with the last-round constant equal to zero. The initial state is $M\parallel IV^*$: the 8-word message fills the rate and the common $IV^*$ fills the capacity; overwrite and additive absorption coincide for this single block and no padding is applied. Each field element in $[0,p-1]$ is printed as a 16-digit big-endian hexadecimal integer. The second collision, under the `N6_truncated` schedule (official 6-round constants with the last of the 3 rounds set to zero), is in the machine-readable file.

**Common IV\* (4 field elements, 256 bits, chosen by the attacker)**

```text
236c5d4aa05cbfb5 c5e0075268305646 9ab5633b41472900 316b215203392557
```

**Message M (8 field elements, 512 bits)**

```text
1bb975bd713ff567 e82892262710062c 0433abdc1d8ef51e 970dfbd56a3882ac
991950573954fb03 259e0ab993b4dabe 91237cf725fb3993 d5c3a21d2643e043
```

**Message M' (8 field elements, 512 bits)**

```text
91fdccdf246a0d3b 1213d52cf6b24786 b53f6e972fe378f5 cc0104461e758997
63c6cea01163692f ee34d6b3d00e0a21 bcbed8be6e0ac9c2 2e9711801b80e55f
```

**Common digest (4 field elements, 256 bits)**

```text
1f1013ac33d86c23 cc28e5199c5cb45e bbb6b08109a6e000 5dc7e510f8be55bb
```

Whitespace only separates 64-bit field elements.

[Verification program (Python)](verification/verify_collisions.py) · [Machine-readable pairs](verification/collisions.json)

```bash
python3 verification/verify_collisions.py --markdown abstract_3r_monolith64_sponge_sfs_practical_collision.md
```

Requires only the Python 3 standard library. The script checks the official 6-round Monolith-64 known-answer tests for $t=8$ and $t=12$, recomputes both stored pairs under their round-constant schedules, and parses the four blocks above from this file to confirm $M\ne M'$ and equal 3-round digests under the common $IV^*$.

## Figures and tables

![Attack geometry of the 3-round semi-free-start collision on the Monolith-64 sponge](figures/monolith64_3r_sponge_sfs_geometry.png)

**Figure 1.** Two-stage geometry of the 3-round SFS attack ($t=12$, $r=8$, $c=4$, $u=4$). The 1-dimensional MDS kernel zeroes lanes 4–10 of $\Delta X^{(2)}$, so Stage 1 (green) only chains the four round-2 `Bars` and makes $\Delta X^{(3)}_{0..3}=0^4$; Stage 2 (yellow) solves the remaining round-1 and round-3 constraints, which include a zero capacity difference at the input (common $IV^*$) and cancellation of the digest lanes at the output.

- [Results comparison](tables/results_comparison.md)
- [Technical improvements, complexity breakdown and experiments](tables/complexity_breakdown.md)
- [Editable TikZ figure source](figures/monolith64_3r_sponge_sfs_geometry.tex) · [Vector PDF](figures/monolith64_3r_sponge_sfs_geometry.pdf)

## References

- <a id="ref-gkl24"></a>**[GKL+24]** L. Grassi, D. Khovratovich, R. Lüftenegger, C. Rechberger, M. Schofnegger, and R. Walch. *Monolith: Circuit-Friendly Hash Functions with New Nonlinear Layers for Fast and Constant-Time Implementations*. IACR Transactions on Symmetric Cryptology (ToSC), 2024(3), 44–83 (presented at FSE 2025). [Published paper](https://doi.org/10.46586/tosc.v2024.i3.44-83).
- <a id="ref-lkg24"></a>**[LKG+24]** F. Liu, K. Koschatko, L. Grassi, H. Yan, S. Chen, S. Banik, and W. Meier. *Opening the Blackbox: Collision Attacks on Round-Reduced Tip5, Tip4, Tip4' and Monolith*. IACR Transactions on Symmetric Cryptology (ToSC), 2024(4), 97–137 (presented at FSE 2025). [Published paper](https://doi.org/10.46586/tosc.v2024.i4.97-137) · [ePrint 2024/1900](https://eprint.iacr.org/2024/1900).
- <a id="ref-bjgp25"></a>**[BJGP25]** A. Bak, G. Jazeron, P. Galissant, and L. Perrin. *Attacking Split-and-Lookup-Based Primitives Using Probabilistic Polynomial System Solving: Applications to Round-Reduced Monolith and Full-Round Skyscraper*. IACR Transactions on Symmetric Cryptology (ToSC), 2025(3), 337–367 (presented at FSE 2026). [Published paper](https://doi.org/10.46586/tosc.v2025.i3.337-367).
- <a id="ref-bes21"></a>**[BES21]** J. Berthomieu, C. Eder, and M. Safey El Din. *msolve: A Library for Solving Polynomial Systems*. ISSAC 2021, pp. 51–58, ACM, 2021. [Published paper](https://doi.org/10.1145/3452143.3465545) · [arXiv 2104.03572](https://arxiv.org/abs/2104.03572).
