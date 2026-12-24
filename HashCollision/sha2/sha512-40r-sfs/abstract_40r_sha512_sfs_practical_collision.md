# A Semi-Free-Start Collision for 40-Round SHA-512

<!-- Abstract: 161 standardized prose words (178 raw tokens; target 100-200). -->

## Abstract

<!-- abstract:start -->
We present the first practical 40-round semi-free-start collision for the full 512-bit SHA-512 compression function [[FIPS180-4]](#ref-fips180-4), extending the 39-round full 512-bit record of Dobraunig, Eichlseder, and Mendel [[DEM15]](#ref-dem15) at ASIACRYPT 2015 by 1 round and reaching half of the 80-round specification. Two distinct 1,024-bit message blocks share a chosen 512-bit chaining value and yield identical 512-bit outputs after Davies--Meyer feed-forward, as well as identical FIPS 180-4 length-padded 40-round digests; extending the pair to 41 rounds produces distinct outputs.

Coupling a pinned-boundary rear differential core on message-expansion pivots $\{16:2^{63}, 25:2^{63}\}$ ($D_{\mathrm{rear}} = 27.99$ bits plus a 3-bit $\sigma_1(W_{25})$ sign filter) with a bidirectional 256-state bit-parallel `BMI2` `_pext_u64`/`_pdep_u64` backward waterfall reduces expected work to $2^{41.10}$ equivalent 40-round compressions ($2^{41.60}$ at $\sqrt{2}$ expected hits) in $256\text{--}512\text{ KiB}$ of RAM. On a 16-thread CPU, the solver produced the verified 40-round semi-free-start collision in 11,477.93 seconds (3.19 hours, 93.85% of expected trials). Using a shifted $\{15:2^{63}, 24:2^{63}\}$ variant with 2-bit non-adjacent-form feed-forward cancellation, we also generate a verified 40-round strict 512-bit free-start collision ($CV_1 \neq CV_2$) in 31.10 seconds ($E[T] = 2^{39.22}$ compressions).
<!-- abstract:end -->

## Results overview

All entries below target **untruncated 512-bit SHA-512** (64-bit big-endian words, 1,024-bit message blocks, standard round constants $K_0, \dots, K_{R-1}$, and 8-word Davies--Meyer feed-forward modulo $2^{64}$ [[FIPS180-4]](#ref-fips180-4)). Semi-free-start (`SFS-COLL`) collisions fix a single chosen 512-bit chaining value $H$ with $M_1 \neq M_2$; strict 512-bit free-start (`FS-COLL`) collisions allow $H_1 \neq H_2$ while requiring agreement across all 512 output bits after feed-forward (distinct from truncated SHA-512/256 and SHA-512/224, where 4 to 4.5 output words are discarded). Work is expressed in equivalent $R$-round SHA-512 compression calls ($\mathrm{CF}_R$).

| Work and attack model | Rounds | Total work ($\mathrm{CF}_R$) | Memory | Collision evidence and measured time |
| --- | ---: | ---: | --- | --- |
| Eichlseder, Mendel & Schläffer [[EMS14]](#ref-ems14), FSE 2014 (`SFS-COLL`) | 38 | $2^{40.5}$ | Heuristic solver state | 1 practical pair (Table 2) |
| Dobraunig, Eichlseder & Mendel [[DEM15]](#ref-dem15), ASIACRYPT 2015 (`SFS-COLL`) | 39 | Practical | Heuristic solver state | 1 practical pair (full 512-bit SHA-512) |
| **This work (`SFS-COLL`, $H_1 = H_2$)** | **40** | **$2^{41.10}$** ($2^{41.60}$ at $\sqrt{2}$) | **$256\text{--}512\text{ KiB}$** | **1 verified pair in 11,477.93 s (3.19 h, 16T CPU)** |
| **This work (strict 512-bit `FS-COLL`, $H_1 \neq H_2$)** | **40** | **$2^{39.22}$** ($2^{39.72}$ at $\sqrt{2}$) | **$256\text{ KiB}$** | **1 verified pair in 31.10 s (16T CPU)** |

Calibrated $\mathrm{CF}_{40}$ figures use the measured 16-thread 4-way AVX2 rate of $215.02\text{ M }\mathrm{CF}_{40}/\text{s}$ ($2^{41.80}$ expected / $2^{42.30}$ at $\sqrt{2}$ for 40-round `SFS-COLL` under a conservative $350\text{ M }\mathrm{CF}_{40}/\text{s}$ reference). Full derivations appear in [Table 2](tables/complexity_breakdown.md) and [Table 3](tables/experimental_validation.md).

## Representative collision pairs

Both pairs below target **full 512-bit SHA-512** using rounds 0 through 39, standard FIPS 180-4 constants $K_0, \dots, K_{39}$, 64-bit big-endian words, and 8-word Davies--Meyer feed-forward modulo $2^{64}$ [[FIPS180-4]](#ref-fips180-4). Each message block has 16 big-endian 64-bit words (128 bytes, unpadded) and enters $\mathrm{CF}_{40}$ directly. Whitespace only separates 8-byte (64-bit) hexadecimal groups.

### 1. 40-round semi-free-start collision pair (`SFS-COLL`, $H_1 = H_2 = H$)

The two blocks share the chosen 512-bit chaining value $H$, differ in all 16 input words and in the expanded pivots $W_{16}$ and $W_{25}$ ($\Delta_\oplus W_{16} = \Delta_\oplus W_{25} = 2^{63}$), and agree on $W_{17}\dots W_{24}$ and $W_{26}\dots W_{39}$.

**Shared chaining value $H$ (64 bytes, 512 bits)**

```text
876918c4e56feb33 a20df125a07c43ad 98fae12da6423f47 68ac7e14fdad49cb
c9c749fc76714459 fb353d83d2e14533 553aa7441f0a9d27 39f70a58a8f0044b
```

**Message $M_1$ (128 bytes, 1,024 bits, unpadded)**

```text
8ee37a7cb918016b 07876374eb694206 069fdb05b4cacfcf 6acf682a4b1ee106
baa1f2694a135185 2a785b0c564fd914 11673da9f7c40fd0 65f29d3061f6eec1
6ef95a9676a623fc aa443f5e1b406ea5 f9d04e50c2398515 954acb94382d89e4
1b4c726ea2033830 929e3ae188b69223 e7ed68ee60d2d6b3 eb67544ffb0972c4
```

**Message $M_2$ (128 bytes, 1,024 bits, unpadded)**

```text
40710731a77c6ebb 4ad77344a36a80ed 1fe75214fb4b4818 6989b017eec5284f
479ee464ad8f8af1 cbf3c74c10a1c267 f22057577c591320 41b9eb5866de1672
adfcbb63b062e9a7 2d5d28b0c9141c24 eff2f3649e480513 b25de7567dad89e0
2429748422033830 833df66188b69223 c6ebe8ee60d2d6b3 2be7544ffb0972c4
```

**Common 40-round compression output (64 bytes, 512 bits)**

```text
aa17f8f06f96e8dd faebe1ee5935c086 0411e7c5f08e2f4d c76f9ee028596070
f2b207295a847765 4cb02056cc913924 d76061636da7be96 9df19fb17100bf75
```

This pair satisfies

$$
\mathrm{CF}_{40}(H, M_1) = \mathrm{CF}_{40}(H, M_2), \qquad M_1 \neq M_2.
$$

Appending the identical FIPS 180-4 128-byte length-padding block from $H$ also yields an identical 40-round padded 512-bit digest (`903e9436bc2abe8d...5333e959746f3536`). Extending the same pair to 41 rounds breaks the collision: $W_{40}$ differs by `4080000000000000` under XOR and the two 41-round outputs diverge.

### 2. 40-round strict 512-bit free-start collision pair (`FS-COLL`, $H_1 \neq H_2$)

Using the shifted $\{15:2^{63}, 24:2^{63}\}$ schedule, the two chaining values differ only in words 0 and 4 by $\Delta_+ H[0] = \Delta_+ H[4] = \texttt{0x4080000000000000} \pmod{2^{64}}$. Pre-feed-forward 40-round working states differ, while adding $H_1$ and $H_2$ modulo $2^{64}$ closes all 512 output bits identically (the pair separates at both 39 and 41 rounds).

**Chaining value $H_1$ (64 bytes, 512 bits)**

```text
86c6c0e3fe175299 e272ff79076a4529 00ef791c7661f893 0260ae3b2111cd77
f3777068495ff4af f250be9abce27f40 9f5174894c25985d 52284a298c7d81aa
```

**Chaining value $H_2$ (64 bytes, 512 bits, $H_2 \neq H_1$)**

```text
c746c0e3fe175299 e272ff79076a4529 00ef791c7661f893 0260ae3b2111cd77
33f77068495ff4af f250be9abce27f40 9f5174894c25985d 52284a298c7d81aa
```

**Message $M_1$ (128 bytes, 1,024 bits, unpadded)**

```text
29afcdf2ade33b74 ece98d228a28ba69 a1f403a460cd2003 2f4565e4b71f2a33
95cc500c8354193e ac6fc8a28bc7718f fa491930a5df0855 f8e86357897f7147
3349c8d7f52b42fa b6a3ead9d1497863 d46cbf1cab7c1bdc 46b323764f5d36f4
d91557bcc31217dd 77fa056914477aef 5284d4fb35392f6f fba979fb1f6ba246
```

**Message $M_2$ (128 bytes, 1,024 bits, unpadded)**

```text
a530f9a1033e4549 37c3770585a2f86b c8d17fbfa4429de2 b868d09e21047428
804b1d3767c5d19a ebfe098e59c8c379 3aa7fd836146b137 7d32e725ddb49bc4
b2e33e4df0885587 e3a8c525d218f849 d67936b179fc1be0 4eac5378cf5d36f4
e9a5163cc31217dd 587b856914477aef 1204d4fb35392f6f 7ba979fb1f6ba246
```

**Common 40-round compression output (64 bytes, 512 bits)**

```text
1b01d368c5fcf357 a214ebbe0001030e e18249d118675f8c 273e04293d3440ed
03cd349904094348 b961490abc299b75 2103516bcd74957b 751b98a17ad20f1a
```

This pair satisfies

$$
\mathrm{CF}_{40}(H_1, M_1) = \mathrm{CF}_{40}(H_2, M_2), \qquad H_1 \neq H_2, \qquad M_1 \neq M_2.
$$

[Verification program](verification/verify_collisions.py) · [Machine-readable pairs](verification/collisions.json) · [Raw SFS witness](evidence/sfs_coll_40_practical.json) · [Raw FS witness](evidence/fs_coll_40_practical.json)

```bash
python3 -B verification/verify_collisions.py --markdown abstract_40r_sha512_sfs_practical_collision.md
```

Requires only the Python 3.8+ standard library (no external dependencies, file writes, or network access). The verifier cross-checks 80-round SHA-512 against Python's `hashlib.sha512`, validates witness SHA-256 hashes and all nine displayed hexadecimal blocks in this Markdown file (four for `SFS-COLL` and five for strict 512-bit `FS-COLL`), verifies full 512-bit equality for both the 40-round `SFS-COLL` pair (including FIPS 180-4 padding, $S_{26}\dots S_{40}$ state merge, and 41-round separation) and the companion 40-round strict 512-bit `FS-COLL` pair (including genuine $H_1 \neq H_2$ feed-forward cancellation and 39/41-round separation), and runs 1-bit tamper rejection checks.

## Figures and tables

![Two 40-round SHA-512 computations diverge from a shared 512-bit CV, pass through the pinned rear core, and merge at S_26.](figures/technical_route.png)

**Figure 1.** Attack geometry for the 40-round SHA-512 semi-free-start collision. $S_i$ denotes the 512-bit working state entering round $i$ ($S_0 = H$, $S_{40}$ before feed-forward). Green marks the 8-stage causal backward waterfall (rounds 0--15, solving backward from pinned $S_{16}$ to a shared 512-bit CV) and the round-25 cancellation wedge where $\Delta W_{25} = 2^{63}$ cancels the sole remaining register difference $\Delta h = 2^{63} \pmod{2^{64}}$; yellow marks the rear differential core (pivot $\Delta W_{16} = 2^{63}$ followed by equal words $W_{17}\dots W_{24}$, rear probability $p_{\mathrm{rear}} = 2^{-28.0}$); the shared gray band marks full 512-bit state agreement across rounds 26--39 yielding $\Delta H = 0^{512}$. [Vector figure](figures/technical_route.pdf) · [Editable TikZ](figures/technical_route.tex)

- [Table 1. Results comparison](tables/results_comparison.md)
- [Table 2. Construction and computational cost](tables/complexity_breakdown.md)
- [Table 3. Experimental validation](tables/experimental_validation.md)
- [Table 4. Round-by-round differences](tables/trail_comparison.md)

## References

- <a id="ref-fips180-4"></a>**[FIPS180-4]** National Institute of Standards and Technology. *Secure Hash Standard (SHS)*. FIPS PUB 180-4, August 2015, §§4.2.3, 5.1.2, 5.3.5, and 6.4.2. [Official specification](https://doi.org/10.6028/NIST.FIPS.180-4).
- <a id="ref-ems14"></a>**[EMS14]** Maria Eichlseder, Florian Mendel, and Martin Schläffer. *Branching Heuristics in Differential Collision Search with Applications to SHA-512*. Fast Software Encryption -- FSE 2014, LNCS 8540, pp. 473--488, Springer, 2015 (conference held March 2014); Cryptology ePrint Archive, Paper 2014/302. [Published paper](https://doi.org/10.1007/978-3-662-46706-0_24) · [ePrint 2014/302](https://eprint.iacr.org/2014/302).
- <a id="ref-dem15"></a>**[DEM15]** Christoph Dobraunig, Maria Eichlseder, and Florian Mendel. *Analysis of SHA-512/224 and SHA-512/256*. Advances in Cryptology -- ASIACRYPT 2015, Part II, LNCS 9453, pp. 612--630, Springer, 2015; Cryptology ePrint Archive, Paper 2016/374. [Published paper](https://doi.org/10.1007/978-3-662-48800-3_25) · [ePrint 2016/374](https://eprint.iacr.org/2016/374).
- <a id="ref-llw24"></a>**[LLW24]** Yingxin Li, Fukang Liu, and Gaoli Wang. *New Records in Collision Attacks on SHA-2*. Advances in Cryptology -- EUROCRYPT 2024, Part I, LNCS 14651, pp. 158--186, Springer, 2024; Cryptology ePrint Archive, Paper 2024/349. [Published paper](https://doi.org/10.1007/978-3-031-58716-0_6) · [ePrint 2024/349](https://eprint.iacr.org/2024/349).
