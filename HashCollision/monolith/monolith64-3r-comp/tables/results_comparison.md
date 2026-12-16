# Results Comparison for Monolith-64 Compression-Function Collisions

Target: the Monolith-64 permutation ($p=2^{64}-2^{32}+1$, $t=8$, $u=4$, 6 full rounds) [[GKL+24]](../abstract_3r_monolith64_compression_practical_collision.md#ref-gkl24) in the 2-to-1 feed-forward compression mode $H_R(L,R)=\operatorname{Trunc}_4(P_R(L\parallel R))+L \bmod p$, with the full 4-word (256-bit) digest. The compression function has no IV. Work is counted in $\mathbb{F}_p$ operations. The dense Gröbner-basis cost is given for $\omega=2.37$ (the exponent used by [[LKG+24]](../abstract_3r_monolith64_compression_practical_collision.md#ref-lkg24)) and $\omega=2.807$ (the exponent used by [[BJGP25]](../abstract_3r_monolith64_compression_practical_collision.md#ref-bjgp25)); "Not reported" means the cited paper gives no figure for that exponent.

## 1. Collisions on the compression function

| Work | Rounds | Work ($\omega=2.37$) | Work ($\omega=2.807$) | Practical result |
| --- | ---: | ---: | ---: | --- |
| Generic birthday bound | any | $2^{128}$ | $2^{128}$ | — |
| Bak et al. [[BJGP25]](../abstract_3r_monolith64_compression_practical_collision.md#ref-bjgp25) (ToSC 2025(3); FSE 2026), §5.5.2: one active `Bar`, 50 probabilistic polynomial-system trials | 2 | Not reported | $2^{32.02}$ | Theoretical estimate |
| **This work**: 1-D MDS kernel, exact 2-D lattice Stage 1, 11-variable sparse Stage 2, no S-box linearization | **3** | **$2^{35.45}$** | **$2^{41.99}$** | **10 distinct pairs**, 4.9–7.0 s per pair, $\le 64$ MB |

The measured sparse operation count of our attack is $2^{28.9}$ per Stage-1 hit ($2^{29.6}$ expected per collision); see the [complexity breakdown](complexity_breakdown.md).

## 2. Related Monolith-64 results in the sponge mode (different target)

Liu et al. [[LKG+24]](../abstract_3r_monolith64_compression_practical_collision.md#ref-lkg24) (ToSC 2024(4); FSE 2025) study the sponge mode ($t=12$, $r=8$, $c=4$) and do not treat the compression function. Their results are listed for orientation only; they are not comparable with the rows above.

| Work | Mode / model | Rounds | Reported work | Practical result |
| --- | --- | ---: | ---: | --- |
| Liu et al. [[LKG+24]](../abstract_3r_monolith64_compression_practical_collision.md#ref-lkg24), Sect. 3.2 | Sponge, fixed $IV=0^{256}$ | 2 | $2^{40.3}$ | Practical collision |
| Liu et al. [[LKG+24]](../abstract_3r_monolith64_compression_practical_collision.md#ref-lkg24), Sect. 7.3 | Sponge, semi-free-start | 3 | $2^{116.7}$ | Theoretical estimate |

## Key improvements

1. **Round count on the compression function:** from 2 rounds [[BJGP25]](../abstract_3r_monolith64_compression_practical_collision.md#ref-bjgp25) to 3 rounds, with complete 256-bit collisions.
2. **No probabilistic `Bar` transitions:** the 1-dimensional MDS kernel leaves round-1 and round-3 `Bars` inactive with probability 1, and the four active round-2 `Bars` are chained exactly by lattice enumeration instead of being linearized or guessed.
3. **Small Stage-2 system:** the remaining constraints reduce to 11 quadratic equations of ideal degree 896, solved in seconds with F4 [[Fau99]](../abstract_3r_monolith64_compression_practical_collision.md#ref-fau99) and a sparse Krylov minimal-polynomial step.
