# Table 4. Round-by-round differences

[Main report](../abstract_40r_sha512_sfs_practical_collision.md) · [Schematic](../figures/technical_route.pdf) · [Experimental data](experimental_validation.md)

The table below follows the primary [40-round SFS collision pair](../evidence/sfs_coll_40_practical.json) through rounds 0 to 39. $W_i$ is the 64-bit message schedule word used in round $i$. $A_i$ and $E_i$ denote the values of registers $a$ and $e$ immediately **after** round $i$, and $S_i$ denotes all eight 64-bit registers **before** round $i$ ($S_0 = H$, $S_{40}$ before Davies--Meyer feed-forward).

For each 64-bit quantity $X$, let $\Delta_\oplus X = X^{(1)} \oplus X^{(2)}$ and $\Delta_+ X = (X^{(2)} - X^{(1)}) \bmod 2^{64}$. The last column lists every register that differs in $S_{i+1}$. All differences are 64-bit hexadecimal words.

![Differences in the message schedule and eight 64-bit working registers](../figures/trail_matrix.png)

**Figure 2.** Amber cells mark active message schedule words and teal cells mark differing post-round 64-bit registers across rounds 0 to 39 of the 40-round SHA-512 SFS witness. In the outlined column (round 25), $\Delta W_{25} = 2^{63}$ cancels $\Delta h = 2^{63} \pmod{2^{64}}$ so all eight registers agree from $S_{26}$ through $S_{40}$. [Vector figure](../figures/trail_matrix.pdf) · [Editable TikZ](../figures/trail_matrix.tex)

## Where the states meet

- **Rounds 0 to 15 (backward waterfall).** The two computations start from the same chosen 512-bit chaining value $S_0 = H$ and diverge immediately at round 0 across all 16 differing input words $W_0\dots W_{15}$. The 8-stage `BMI2` backward waterfall connects the pinned boundary $S_{16}$ (XOR weight 29) back to $S_0$.
- **Round 16 (schedule pivot).** $W_{16}$ carries the single MSB difference $\Delta_+ W_{16} = \texttt{8000000000000000} = 2^{63}$, producing $\Delta A_{16} = \Delta E_{16} = 0$.
- **Rounds 17 to 24 (zero-difference core contraction).** All eight schedule words $W_{17}\dots W_{24}$ agree. After round 21, the difference contracts to $\Delta E_{21} = 2^{63}$ and shifts cleanly through $f$ (round 22), $g$ (round 23), and $h$ (round 24).
- **Round 25 (cancellation).** Register $h$ enters round 25 with modular difference `8000000000000000` ($2^{63}$), and $W_{25}$ contributes `8000000000000000` ($2^{63}$). Their sum is $0 \pmod{2^{64}}$, merging all 512 state bits at $S_{26}$.
- **Rounds 26 to 39 (equal-state tail).** All 14 schedule words $W_{26}\dots W_{39}$ agree, preserving $S_{26} = S'_{26}, \dots, S_{40} = S'_{40}$ and yielding identical 512-bit output after feed-forward.

| Round $i$ | $\Delta_\oplus W_i$ | $\Delta_+ W_i$ | $\Delta_\oplus A_i$ | $\Delta_\oplus E_i$ | Differing registers after round |
| ---: | --- | --- | --- | --- | --- |
| 0 | `ce927d4d1e646fd0` | `b18d8cb4ee646d50` | `ce95bcbcf3a49550` | `cebf935531ac72f0` | `ae` |
| 1 | `4d5010304803c2eb` | `43500fcfb8013ee7` | `dfe5c186be819e0f` | `07e2737cf825f78e` | `abef` |
| 2 | `197889114f8187d7` | `1947770f46807849` | `7f1eabc90df5e51b` | `3f687adf9478d1b0` | `abcefg` |
| 3 | `0346d83da5dbc949` | `feba47eda3a64749` | `ad676fb5b8491600` | `3ea32cfa8f7b9a91` | `abcdefgh` |
| 4 | `fd3f160de79cdb74` | `8cfcf1fb637c396c` | `9b37c975739c3335` | `3919e8fd42e7ec24` | `abcdefgh` |
| 5 | `e18b9c4046ee1b73` | `a17b6c3fba51e953` | `454ad900dfcf2d8e` | `1666e991c5608908` | `abcdefgh` |
| 6 | `e3476afe8b9d1cf0` | `e0b919ad84950350` | `7afb47a749a7914c` | `b94393161c9ccf54` | `abcdefgh` |
| 7 | `244b76680728f8b3` | `dbc74e2804e727b1` | `f8296c21f4b7eabc` | `99c13fbe98640bb1` | `abcdefgh` |
| 8 | `c305e1f5c6c4ca5b` | `3f0360cd39bcc5ab` | `b11171a44e19df56` | `f13ed6015f22f752` | `abcdefgh` |
| 9 | `871917eed2547281` | `8318e952add3ad7f` | `8ba300079bc3b040` | `e0ebeba05fc5ea70` | `abcdefgh` |
| 10 | `1622bd345c718006` | `f622a513dc0e7ffe` | `b475a00bc7c07c40` | `7ab1c161f4ff0dd0` | `abcdefgh` |
| 11 | `27172cc245800004` | `1d131bc2457ffffc` | `b7f2800027a57c40` | `488303f8c1e70600` | `abcdefgh` |
| 12 | `3f6506ea80000000` | `08dd021580000000` | `0000000001000000` | `8404200089222210` | `abcdefgh` |
| 13 | `11a3cc8000000000` | `f09fbb8000000000` | `8000000000000000` | `8000200800000000` | `abcdefgh` |
| 14 | `2106800000000000` | `defe800000000000` | `0002200821400000` | `0000000821000000` | `abcdefgh` |
| 15 | `c080000000000000` | `4080000000000000` | `0000000000000000` | `0000200808000000` | `bcdefgh` |
| 16 | `8000000000000000` | `8000000000000000` | `0000000000000000` | `0000000000000000` | `cdfgh` |
| 17 | `0000000000000000` | `0000000000000000` | `8000000000000000` | `0000000000000000` | `adgh` |
| 18 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0002200000400000` | `beh` |
| 19 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | `cf` |
| 20 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | `dg` |
| 21 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `8000000000000000` | `eh` |
| 22 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | `f` |
| 23 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | `g` |
| 24 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | `h` |
| 25 | `8000000000000000` | `8000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 26 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 27 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 28 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 29 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 30 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 31 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 32 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 33 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 34 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 35 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 36 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 37 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 38 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |
| 39 | `0000000000000000` | `0000000000000000` | `0000000000000000` | `0000000000000000` | None |

Summing bit counts down the XOR columns gives 396 for $W$ (449 modular), 393 for $A$, and 414 for $E$. Of the 40 rounds, 22 use equal schedule words and 21 have $\Delta A_i = \Delta E_i = 0$. All eight 64-bit registers agree at 15 post-round boundaries, after rounds 25 through 39.

**41-round boundary check.** Round 40 (the 41st round) uses $W_{40}$ with $\Delta_\oplus W_{40} = \texttt{4080000000000000}$ ($\Delta_+ W_{40} = \texttt{bf80000000000000}$), and the two 41-round compression outputs diverge. This extra round is excluded from the 40-round totals above.

## Companion 40-round strict 512-bit FS trail summary

In the companion [40-round strict 512-bit free-start pair](../evidence/fs_coll_40_practical.json) ($H_1 \neq H_2$ with $\Delta_+ H_0 = \Delta_+ H_4 = \texttt{4080000000000000} = 2^{62} + 2^{55}$), the schedule pivots shift by 1 round to $W_{15}$ and $W_{24}$ ($\Delta_\oplus W_{15} = \Delta_\oplus W_{24} = 2^{63}$). Equal words span $W_{16}\dots W_{23}$ and $W_{25}\dots W_{38}$, merging all 512 state bits across $S_{25}\dots S_{39}$ (after 64-bit $E_{16} = E_{17}$ `Ch` annihilation). In round 39, the single active exit word $\Delta_+ W_{39} = \texttt{bf80000000000000} = -(2^{62} + 2^{55}) \pmod{2^{64}}$ creates $\Delta_+ a = \Delta_+ e = \texttt{bf80000000000000}$ at $S_{40}$, which cancels $\Delta_+ H_{0,4}$ modulo $2^{64}$ across all 8 words of Davies--Meyer feed-forward (XOR totals: 375 for $W$, 322 for $A$, 377 for $E$; strict collision at $R = 40$ only).
