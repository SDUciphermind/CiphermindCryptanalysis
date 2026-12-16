# Results Comparison for 3-Round Monolith-64 Sponge Semi-Free-Start Collisions

Target: the Monolith-64 permutation ($p=2^{64}-2^{32}+1$, $t=12$, $u=4$, 6 full rounds) [[GKL+24]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-gkl24) reduced to 3 rounds, in the sponge mode with $r=8$, $c=4$ and a 4-word (256-bit) digest. Semi-free-start (SFS): the attacker chooses a common capacity value $IV^*$ ($\Delta IV^*=0^4$); the standard hash uses $IV=0^{256}$. Work is counted in $\mathbb{F}_p$ operations. The dense Gröbner-basis cost is given for $\omega=2.37$ (exponent of [[LKG+24]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-lkg24)) and $\omega=2.807$ (exponent of [[BJGP25]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-bjgp25)); "Not reported" means the cited paper gives no figure for that exponent.

| Work | Model | Rounds | Work ($\omega=2.37$) | Work ($\omega=2.807$) | Practical result |
| --- | --- | ---: | ---: | ---: | --- |
| Generic birthday bound | any | any | $2^{128}$ | $2^{128}$ | — |
| Liu et al. [[LKG+24]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-lkg24) (ToSC 2024(4); FSE 2025), Sect. 3.2 | Fixed $IV=0^{256}$ | 2 | $2^{40.3}$ | Not reported | Practical collision |
| Liu et al. [[LKG+24]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-lkg24), Sect. 7.3 | SFS | 3 | $2^{116.7}$ | Not reported | Theoretical estimate |
| Bak et al. [[BJGP25]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-bjgp25) (ToSC 2025(3); FSE 2026), §5.5.4 | SFS | 3 | Not reported | $2^{205.53}$ | Theoretical estimate, above the generic bound |
| **This work** | SFS | **3** | **$2^{60.74}$** | **$2^{71.94}$** | **2 pairs** (`NR_tosc2024`, `N6_truncated`), Stage 2 about 2 h each, 36.6–44.6 GB |

The sparse Block Wiedemann step of our attack performs $2^{46.94}$ field operations; see the [complexity breakdown](complexity_breakdown.md). Bak et al. [[BJGP25]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-bjgp25) themselves note that the approach of [[LKG+24]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-lkg24) is the more promising one for this target.

## Key improvements

1. **From theoretical to practical:** $2^{116.7}\rightarrow 2^{60.74}$ at $\omega=2.37$ and $2^{205.53}\rightarrow 2^{71.94}$ at $\omega=2.807$, with two complete 256-bit SFS collisions.
2. **No S-box linearization:** the 1-dimensional kernel of $M_{12}$ keeps round-1 and round-3 `Bars` inactive with probability 1, and the four active round-2 `Bars` (34-bit differences) are chained exactly by lattice reduction.
3. **Sparse linear algebra for a large ideal:** Stage 2 has ideal degree 66,816; it is solved with a 64-bit-prime build of msolve [[BES21]](../abstract_3r_monolith64_sponge_sfs_practical_collision.md#ref-bes21) (F4) and an AVX-512 IFMA Block Wiedemann step instead of dense FGLM.
