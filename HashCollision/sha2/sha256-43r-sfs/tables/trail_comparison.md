# Table 4. Round-by-round differences

[Main report](../abstract_43r_sha256_sfs_practical_collision.md) · [Schematic](../figures/technical_route.pdf) · [Bit-level plot](../evidence/r43_differential_trail_viz.png) · [Vector plot](../evidence/r43_differential_trail_viz.svg)

The table follows the [supplied pair](../evidence/R43_CASCADE_COLLISION_WITNESS.json) through rounds 0 to 42. $W_i$ is the word used in round $i$. $A_i$ and $E_i$ denote the values of registers $a$ and $e$ immediately **after** that round. $S_i$ denotes all eight registers **before** it.

For each quantity $X$, let $\Delta_\oplus X=X^{(1)}\oplus X^{(2)}$ and $\Delta_+ X=(X^{(2)}-X^{(1)})\bmod 2^{32}$. The last column names every register that differs in $S_{i+1}$. All differences are hexadecimal.

![Differences in the message schedule and eight working registers](../figures/trail_matrix.png)

**Figure 2.** An amber cell marks different input words and a green cell marks different post-round register values. In the outlined column, $W_{28}$ differs by `80000000` and all eight updated registers agree. [Vector figure](../figures/trail_matrix.pdf) · [Editable TikZ](../figures/trail_matrix.tex)

## Where the states meet

- **Rounds 0 to 3.** The chosen starting state and first 4 words coincide.
- **Rounds 4 to 19.** All 16 schedule words differ, with $W_{19}$ carrying the single-bit MSB pulse `80000000`.
- **Rounds 20 to 27.** The two computations receive equal schedule words. After round 24 the only differing register is $e$ (`80000000`). The MSB difference shifts cleanly through $f$, $g$ and $h$ during rounds 25, 26 and 27.
- **Round 28.** Register $h$ enters the round with difference `80000000`. The word $W_{28}$ contributes `80000000`. Their sum is zero modulo $2^{32}$, so $S_{29}$ agrees in full.
- **Rounds 29 to 42.** Equal schedule words preserve equality through $S_{43}$. Adding the same chaining value to each state preserves equality at the output.

| Round $i$ | $\Delta_\oplus W_i$ | $\Delta_+ W_i$ | $\Delta_\oplus A_i$ | $\Delta_\oplus E_i$ | Differing registers after round |
| ---: | --- | --- | --- | --- | --- |
| 0 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 1 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 2 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 3 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 4 | `5f76573e` | `3715aafe` | `c91a7502` | `cf2a5502` | `ae` |
| 5 | `25bebecc` | `dd954abc` | `1b5cefdc` | `b6f976b1` | `abef` |
| 6 | `645b0f5e` | `dc58fd3a` | `10981047` | `68ee5436` | `abcefg` |
| 7 | `c130cefd` | `3eef469b` | `941a5970` | `8615c649` | `abcdefgh` |
| 8 | `35a6dcf4` | `f59e340c` | `73da000f` | `36ba5ee7` | `abcdefgh` |
| 9 | `41302000` | `40efe000` | `28526c9e` | `2015d920` | `abcdefgh` |
| 10 | `88010000` | `77ff0000` | `b4e843f4` | `aa336cd3` | `abcdefgh` |
| 11 | `00000004` | `fffffffc` | `9b547a30` | `ae261d77` | `abcdefgh` |
| 12 | `615d13a4` | `615d13a4` | `ed3dfc90` | `a545ef97` | `abcdefgh` |
| 13 | `3ba86e9d` | `09a7ee93` | `981fd6c8` | `5ee7169f` | `abcdefgh` |
| 14 | `6dd73365` | `12b6d2a3` | `998519c8` | `4ef88460` | `abcdefgh` |
| 15 | `d3ce7adc` | `d3b1fac4` | `82040600` | `642d1fb4` | `abcdefgh` |
| 16 | `987cd7a5` | `87b3329b` | `82000000` | `62182200` | `abcdefgh` |
| 17 | `3e7e0000` | `09fe0000` | `220c0240` | `200c2200` | `abcdefgh` |
| 18 | `11002000` | `0f002000` | `00000000` | `00082200` | `bcdefgh` |
| 19 | `80000000` | `80000000` | `00000000` | `00000000` | `cdfgh` |
| 20 | `00000000` | `00000000` | `80000000` | `00000000` | `adgh` |
| 21 | `00000000` | `00000000` | `00000000` | `02100040` | `beh` |
| 22 | `00000000` | `00000000` | `00000000` | `00000000` | `cf` |
| 23 | `00000000` | `00000000` | `00000000` | `00000000` | `dg` |
| 24 | `00000000` | `00000000` | `00000000` | `80000000` | `eh` |
| 25 | `00000000` | `00000000` | `00000000` | `00000000` | `f` |
| 26 | `00000000` | `00000000` | `00000000` | `00000000` | `g` |
| 27 | `00000000` | `00000000` | `00000000` | `00000000` | `h` |
| 28 | `80000000` | `80000000` | `00000000` | `00000000` | None |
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
| 40 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 41 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 42 | `00000000` | `00000000` | `00000000` | `00000000` | None |

Summing the bit counts down the XOR columns gives 206 for $W$, 176 for $A$ and 215 for $E$. The modular $W$ column has a total bit count of 244. Of the 43 rounds, 26 use equal schedule words and 25 have equal updated $a$ and $e$ values. All eight registers agree at 19 post-round boundaries, after rounds 0 to 3 and 28 to 42.

**Boundary check.** Round 43 (the 44th round) would use the next schedule word. Its XOR difference is `2f006000` and the 44-round outputs differ. This extra check is excluded from the table totals.
