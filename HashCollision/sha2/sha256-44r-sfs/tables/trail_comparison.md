# Table 4. Round-by-round differences

[Main report](../abstract_44r_sha256_sfs_practical_collision.md) · [Schematic](../figures/technical_route.pdf) · [Bit-level plot](../evidence/r44_differential_trail_viz.png) · [Vector plot](../evidence/r44_differential_trail_viz.svg)

The table follows the [supplied pair](../evidence/R44_CASCADE_COLLISION_WITNESS.json) through rounds 0 to 43. $W_i$ is the word used in round $i$. $A_i$ and $E_i$ denote the values of registers $a$ and $e$ immediately **after** that round. $S_i$ denotes all eight registers **before** it.

For each quantity $X$, let $\Delta_\oplus X=X^{(1)}\oplus X^{(2)}$ and $\Delta_+ X=(X^{(2)}-X^{(1)})\bmod 2^{32}$. The last column names every register that differs in $S_{i+1}$. All differences are hexadecimal.

![Differences in the message schedule and eight working registers](../figures/trail_matrix.png)

**Figure 2.** An amber cell marks different input words and a green cell marks different post-round register values. In the outlined column, $W_{29}$ differs by `80000000` and all eight updated registers agree. [Vector figure](../figures/trail_matrix.pdf) · [Editable TikZ](../figures/trail_matrix.tex)

## Where the states meet

- **Rounds 0 to 4.** The chosen starting state and first 5 words coincide.
- **Rounds 5 to 20.** All 16 schedule words differ (no interior zeros), with $W_{20}$ carrying the single-bit MSB pulse `80000000`.
- **Rounds 21 to 28.** The two computations receive equal schedule words. After round 25 the only differing register is $e$ (`80000000`). The MSB difference shifts cleanly through $f$, $g$ and $h$ during rounds 26, 27 and 28.
- **Round 29.** Register $h$ enters the round with difference `80000000` (`00097f1b` vs `80097f1b`). The word $W_{29}$ contributes `80000000` (`c31e06d1` vs `431e06d1`). Their sum is zero modulo $2^{32}$, so $S_{30}$ agrees in full.
- **Rounds 30 to 43.** Equal schedule words preserve equality through $S_{44}$. Adding the same chaining value to each state preserves equality at the output.

| Round $i$ | $\Delta_\oplus W_i$ | $\Delta_+ W_i$ | $\Delta_\oplus A_i$ | $\Delta_\oplus E_i$ | Differing registers after round |
| ---: | --- | --- | --- | --- | --- |
| 0 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 1 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 2 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 3 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 4 | `00000000` | `00000000` | `00000000` | `00000000` | None |
| 5 | `da49f690` | `d9b61290` | `3fbe1790` | `5ab633f0` | `a, e` |
| 6 | `99d7efad` | `96cc6ba5` | `1dcbb003` | `42a1aa1b` | `a, b, e, f` |
| 7 | `586055d8` | `a81fcbd8` | `9cd2727c` | `0d33aa7d` | `a, b, c, e, f, g` |
| 8 | `459c0448` | `438c0448` | `4fd56974` | `df3d61df` | `a, b, c, d, e, f, g, h` |
| 9 | `dcc56880` | `cbc36880` | `3739fc27` | `d76ab085` | `a, b, c, d, e, f, g, h` |
| 10 | `130c6018` | `eefc2008` | `2b57221e` | `82a5f710` | `a, b, c, d, e, f, g, h` |
| 11 | `00200000` | `ffe00000` | `adec4cbc` | `9ebf8d4d` | `a, b, c, d, e, f, g, h` |
| 12 | `10020001` | `effe0001` | `fb4c5a30` | `f6c8a549` | `a, b, c, d, e, f, g, h` |
| 13 | `00000008` | `00000008` | `ed3dfc90` | `4421f0e0` | `a, b, c, d, e, f, g, h` |
| 14 | `4e681d47` | `b1a812c3` | `981fd6c8` | `97f1ae89` | `a, b, c, d, e, f, g, h` |
| 15 | `35a598df` | `cb5d8853` | `998519c8` | `d7d783a0` | `a, b, c, d, e, f, g, h` |
| 16 | `41bda4da` | `beba9bc6` | `82040600` | `6c15e1bc` | `a, b, c, d, e, f, g, h` |
| 17 | `9df50d08` | `7c750b08` | `82000000` | `62182200` | `a, b, c, d, e, f, g, h` |
| 18 | `2e1e0780` | `19fe0780` | `220c0240` | `200c2200` | `a, b, c, d, e, f, g, h` |
| 19 | `11006000` | `11002000` | `00000000` | `00082200` | `b, c, d, e, f, g, h` |
| 20 | `80000000` | `80000000` | `00000000` | `00000000` | `c, d, f, g, h` |
| 21 | `00000000` | `00000000` | `80000000` | `00000000` | `a, d, g, h` |
| 22 | `00000000` | `00000000` | `00000000` | `02100040` | `b, e, h` |
| 23 | `00000000` | `00000000` | `00000000` | `00000000` | `c, f` |
| 24 | `00000000` | `00000000` | `00000000` | `00000000` | `d, g` |
| 25 | `00000000` | `00000000` | `00000000` | `80000000` | `e, h` |
| 26 | `00000000` | `00000000` | `00000000` | `00000000` | `f` |
| 27 | `00000000` | `00000000` | `00000000` | `00000000` | `g` |
| 28 | `00000000` | `00000000` | `00000000` | `00000000` | `h` |
| 29 | `80000000` | `80000000` | `00000000` | `00000000` | None |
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
| 43 | `00000000` | `00000000` | `00000000` | `00000000` | None |

Summing the bit counts down the XOR columns gives 170 for $W$, 197 for $A$ and 216 for $E$. The modular $W$ column has a total bit count of 193. Of the 44 rounds, 27 use equal schedule words and 26 have equal updated $a$ and $e$ values. All eight registers agree at 20 post-round boundaries, after rounds 0 to 4 and 29 to 43.

**Boundary check.** Round 44 (the 45th round) would use the next schedule word. Its XOR difference is `11002000` (modular difference `f1002000`) and the 45-round outputs differ. This extra check is excluded from the table totals.
