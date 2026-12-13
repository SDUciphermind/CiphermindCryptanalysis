# Results Comparison for 3-Round Tip4 Collisions in Both Official Modes

Target: Tip4 [[Sal23]](../abstract_3r_tip4_official_modes_practical_collision.md#ref-sal23) over $p=2^{64}-2^{32}+1$ ($m=16$, rate 12, capacity 4, digest 4 words = 256 bits, 5 full rounds) reduced to 3 rounds. Fixed-length mode: one 12-word message, capacity $IV=(1,1,1,1)$. Variable-length mode: $IV=0^4$, `10*` padding, overwrite absorption; an inner collision $B\ne B'$ with equal capacity after the first block gives $H(B\parallel X)=H(B'\parallel X)$ for every common suffix $X$. Work is counted in $\mathbb{F}_p$ operations as in the cited papers; one 3-round Tip4 evaluation costs 936 $\mathbb{F}_p$ multiplications.

## 1. Fixed-length mode, $IV=(1,1,1,1)$

| Work | Target words | Total work | Practical result |
| --- | ---: | ---: | --- |
| Generic birthday bound | 4 of 4 | $2^{128}$ hash evaluations | — |
| Bak and Perrin [[BP25]](../abstract_3r_tip4_official_modes_practical_collision.md#ref-bp25) (ToSC 2025(2); FSE 2026), adaptation estimate | 4 of 4 | $2^{104}$ | Theoretical estimate |
| Liu et al. [[LKG+24]](../abstract_3r_tip4_official_modes_practical_collision.md#ref-lkg24) (ToSC 2024(4); FSE 2025), Sect. 3.2 | 4 of 4 | $2^{111.5}$ | Theoretical estimate |
| Liu et al. [[LKG+24]](../abstract_3r_tip4_official_modes_practical_collision.md#ref-lkg24), Sect. 5.3 | 4 of 4 | $2^{66.8}$ | Theoretical estimate (FGLM on an ideal of degree $42^4$) |
| Liu et al. [[LKG+24]](../abstract_3r_tip4_official_modes_practical_collision.md#ref-lkg24), Table 5 | 2 of 4 (128 bits) | Practical | Near collision; Gröbner basis 1 s, FGLM 139 s, 597.22 MB |
| **This work** | **4 of 4** | **$2^{51.2}$ per Stage-1 seed** ($2^{51.9}$ expected) | **1 full 256-bit collision**, 10.9 h on 5 CPU nodes, $<1$ GiB per node |

## 2. Variable-length mode, $IV=0^4$

| Work | Target | Total work | Practical result |
| --- | --- | ---: | --- |
| Generic inner collision | 4 capacity words (256 bits) | $2^{128}$ permutation calls | — |
| Liu et al. [[LKG+24]](../abstract_3r_tip4_official_modes_practical_collision.md#ref-lkg24) (ToSC 2024(4); FSE 2025) | — | Not analysed | — |
| **This work** | **4 capacity words (256 bits)** | **$2^{51.2}$ per Stage-1 seed** ($2^{51.9}$ expected) | **1 inner collision**, 7.1 h on a CPU cluster, $<1$ GiB per node; checked with suffixes of 0, 1, 12 and 25 words |

## Key improvements over [[LKG+24]](../abstract_3r_tip4_official_modes_practical_collision.md#ref-lkg24)

1. **Full digest in practice:** in the fixed-length mode the practical result moves from a 2-of-4-word near collision to a complete 4-of-4-word (256-bit) collision.
2. **Variable-length mode covered:** the same system, written for the capacity words 12–15 instead of the digest words 0–3, gives an inner collision that extends to every common suffix.
3. **Ideal degree divided by 7:** a homogeneous round-1 kernel lets the Stage-2 system be written in $U=x^7$ and projective coordinates, lowering the ideal degree from $42^4=3{,}111{,}696$ to $444{,}528$.
4. **No FGLM:** a nested resultant evaluated with $5\times 5$ Bézoutian matrices and number-theoretic transforms, followed by interpolation and Cantor–Zassenhaus root finding, costs $2^{51.2}$ field multiplications per seed instead of $2^{66.8}$ (a 15.5-bit reduction) and runs in less than 1 GiB per node.
