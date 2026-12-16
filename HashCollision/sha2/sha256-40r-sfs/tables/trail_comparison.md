# Table 4. Round-by-round differences

[Main report](../abstract_40r_sha256_sfs_practical_collision.md) · [Schematic](../figures/technical_route.pdf) · [Bit-level plot](../evidence/r40_differential_trail_viz.png) · [Vector plot](../evidence/r40_differential_trail_viz.svg)

The table follows the [supplied pair](../evidence/R40_FUSE27_COLLISION_WITNESS.json) through rounds 0 to 39. $W_i$ is the word used in round $i$. $A_i$ and $E_i$ denote the values of registers $a$ and $e$ immediately **after** that round. $S_i$ denotes all eight registers **before** it.

For each quantity $X$, let $\Delta_\oplus X=X^{(1)}\oplus X^{(2)}$ and $\Delta_+ X=(X^{(2)}-X^{(1)})\bmod 2^{32}$. The last column names every register that differs in $S_{i+1}$. All differences are hexadecimal.

![Differences in the message schedule and eight working registers](../figures/trail_matrix.png)

**Figure 2.** An amber cell marks different input words and a green cell marks different post-round register values. In the outlined column, $W_{25}$ differs and all eight updated registers agree. [Vector figure](../figures/trail_matrix.pdf) · [Editable TikZ](../figures/trail_matrix.tex)

## Where the states meet

- **Rounds 0 to 3.** The chosen starting state and first 4 words coincide.
- **Rounds 4 to 16.** All 13 schedule words differ. Even when both new values $A_i$ and $E_i$ agree, older differences can remain in the other registers.
- **Rounds 17 to 24.** The two computations receive equal schedule words. After round 21 the only differing register is $e$. The difference moves through $f$, $g$ and $h$ during rounds 22, 23 and 24.
- **Round 25.** Register $h$ enters the round with modular difference `7e000fe0`. The word $W_{25}$ contributes `81fff020`. Their sum is zero modulo $2^{32}$, so $S_{26}$ agrees in full.
- **Rounds 26 to 39.** Equal schedule words preserve equality through $S_{40}$. Adding the same chaining value to each state preserves equality at the output.

| Round $i$ | $\Delta_\oplus W_i$ | $\Delta_+ W_i$ | $\Delta_\oplus A_i$ | $\Delta_\oplus E_i$ | Differing registers after round |
| ---: | --- | --- | --- | --- | --- |
| 0 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 1 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 2 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 3 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 4 | `4c9f21df` | `3392e137` | `d5b31f49` | `37ed6349` | `ae` |
| 5 | `1dcdb5fd` | `fbc4b3bd` | `7c2f15b6` | `91db5b76` | `abef` |
| 6 | `a03fb022` | `a03e6fe2` | `22192078` | `ad191510` | `abcefg` |
| 7 | `37eb4b47` | `1656bb3b` | `c7b92e3c` | `7b4b7ec0` | `abcdefgh` |
| 8 | `982d8772` | `98138552` | `1008c000` | `4aa5830b` | `abcdefgh` |
| 9 | `9e637410` | `81e2ec10` | `c589c0c0` | `6e59b868` | `abcdefgh` |
| 10 | `10088810` | `eff877f0` | `5a89cc40` | `4df99a7c` | `abcdefgh` |
| 11 | `02404110` | `fdbfbef0` | `00000000` | `00000000` | `bcdfgh` |
| 12 | `1e9b1ae7` | `056af6a7` | `00000000` | `00000000` | `cdgh` |
| 13 | `61808590` | `5f808570` | `00000000` | `00000000` | `dh` |
| 14 | `afb7f4a4` | `67722b9c` | `ef7cbae0` | `e2fcfa20` | `ae` |
| 15 | `2bbd667a` | `1584a21a` | `00000000` | `00000000` | `bf` |
| 16 | `be1ff0e0` | `7e000fe0` | `00000000` | `00000000` | `cg` |
| 17 | `00000000` | `00000000` | `82001020` | `00000000` | `adh` |
| 18 | `00000000` | `00000000` | `00000000` | `00000000` | `b` |
| 19 | `00000000` | `00000000` | `00000000` | `00000000` | `c` |
| 20 | `00000000` | `00000000` | `00000000` | `00000000` | `d` |
| 21 | `00000000` | `00000000` | `00000000` | `86001060` | `e` |
| 22 | `00000000` | `00000000` | `00000000` | `00000000` | `f` |
| 23 | `00000000` | `00000000` | `00000000` | `00000000` | `g` |
| 24 | `00000000` | `00000000` | `00000000` | `00000000` | `h` |
| 25 | `8e07f1e0` | `81fff020` | `00000000` | `00000000` | None |
| 26 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 27 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 28 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 29 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 30 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 31 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 32 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 33 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 34 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 35 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 36 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 37 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 38 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 39 | `00000000` | `00000000` | `00000000` | `00000000` | None |

Summing the bit counts down the XOR columns gives 209 for $W$, 115 for $A$ and 138 for $E$. The modular $W$ column has a total bit count of 228. Of the 40 rounds, 26 use equal schedule words and 30 have equal updated $a$ and $e$ values. All eight registers agree at 19 post-round boundaries, after rounds 0 to 3 and 25 to 39.

**Boundary check.** Round 40 would use the next schedule word. Its XOR difference is `3d5cd3ee` and the 41-round outputs differ. This extra check is excluded from the table totals.
