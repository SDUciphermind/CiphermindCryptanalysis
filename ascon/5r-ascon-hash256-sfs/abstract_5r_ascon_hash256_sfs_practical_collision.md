# First Practical 5-round Semi-Free-Start Collisions for Ascon-Hash256

## Abstract

<!-- abstract:start -->
We present the first practical semi-free-start (SFS) collisions for 5-round Ascon-Hash256, extending the practical 3-round and 4-round results of Liu et al. [[LLLQS25]](#ref-lllqs25) (FSE 2026). Three new differential characteristics A, B, and C yield seven complete collision pairs. Each pair uses a common chosen 320-bit chaining state, two 64-bit message blocks before standard padding, and the full 256-bit digest. The attack combines light differential prefixes with conditional linearization and iterative relinearization. Individual runs on one RTX PRO 6000 GPU take 1.2 s with first-5 constants and 14.6 s with NIST last-5 constants.

Separately, we improve static guess-and-determine (GAD) on the weight-310 characteristic of Liu et al. [[LLLQS25]](#ref-lllqs25). Revised parameterization and algebraic elimination enforce additional conditions during candidate construction, reducing the residual Boolean constraints from 85 to 69 and lowering the estimated candidate evaluations from $2^{85}$ to $2^{69}$—a 16-bit reduction.
<!-- abstract:end -->

## Practical collisions on new characteristics A/B/C

Three new characteristics A, B, and C, with weights **308, 308, and 307**, yield **seven complete 5-round SFS collision pairs**. Each pair uses a common attacker-chosen 320-bit chaining state immediately before absorption and two distinct 16-byte messages; standard padding and squeezing produce the same full 256-bit digest. Liu et al. give practical SFS results for 3 rounds and 4 rounds.

| Practical SFS result | Rounds | Complete collision pairs |
| --- | ---: | --- |
| Liu et al. [[LLLQS25]](#ref-lllqs25) (FSE 2026), Tables 21–22 | 3 | Explicit pair on a weight-216 characteristic |
| Liu et al. [[LLLQS25]](#ref-lllqs25) (FSE 2026), Tables 23–24 | 4 | Explicit pair on a weight-250 characteristic |
| This work: new characteristics A/B/C | **5** | **Seven complete pairs** |

The new characteristics place a light differential prefix before a dense 3-round section. Conditional linearization and iterative relinearization solve this section, after which the prefix is checked backward. Five pairs use first-5 constants and two use NIST last-5 constants. On characteristic A, individual runs on one RTX PRO 6000 GPU take **1.2 s with first-5 constants** and **14.6 s with NIST last-5 constants**. The [experiment table](tables/experimental_validation.md) gives all seven capture times and platforms.

## Solver improvement on the prior weight-310 characteristic

On the **weight-310 characteristic** in Table 26 of Liu et al. [[LLLQS25]](#ref-lllqs25), we improve static guess-and-determine (GAD) under first-5 constants:

| Static GAD solver | Residual Boolean constraints | Estimated candidate evaluations |
| --- | ---: | ---: |
| Baseline | 85 | $2^{85}$ |
| Improved solver | **69** | **$2^{69}$** |

Revised guess selection and parameterization enforce additional constraints algebraically during candidate construction. For example, a condition affine in one guessed bit with unit coefficient determines that bit directly, removing one guess and one final check. Reducing the residual constraints from 85 to 69 improves per-candidate success probability from $2^{-85}$ to $2^{-69}$: a **16-bit reduction** (a factor of $2^{16}$) in estimated candidate evaluations. See the [cost decomposition](tables/complexity_breakdown.md) for operation-count and hardware normalizations.

## A complete 5-round SFS collision

Let $P_5$ denote the 5-round Ascon permutation. The hash $H_5(IV,M)$ starts from the common chosen 320-bit state $IV$ **immediately before the first message absorption**. Its five 64-bit words comprise a 64-bit rate and a 256-bit capacity. After padding, load each block little-endian, XOR it into $x_0$, and apply $P_5$. The digest consists of four little-endian 64-bit rate words, with $P_5$ applied between consecutive output words. Every permutation invocation uses 5 rounds.

The pair below uses the NIST last-5 constants `87 78 69 5a 4b` in every call; the first-5 instances use `f0 e1 d2 c3 b4` [[NIST25]](#ref-nist25).

The displayed pair is **P4**, obtained on characteristic A in **14.6 s on one RTX PRO 6000**. Each message consists of **two 64-bit data blocks before padding**:

$$
M=M_0\parallel M_1,\qquad M'=M'_0\parallel M'_1.
$$

Standard padding appends `01 00 00 00 00 00 00 00`, giving three absorbed blocks in total. The IV is listed as numerical hexadecimal words in order $(x_0,x_1,x_2,x_3,x_4)$; messages and digest are byte strings in transmission order. Spaces and line breaks separate hexadecimal groups.

<!-- collision:P4 -->

**Common IV — five 64-bit words**

<!-- field:iv_words -->
```text
0000000000000000 828e68c1204c00ea
618931dae01b8bea 37e9621ff6b94605
833e81d20844edd7
```

**Message $M$ — 16 bytes, before padding**

<!-- field:message -->
```text
ee65d82525310737 0000000000000000
```

**Message $M'$ — 16 bytes, before padding**

<!-- field:message_prime -->
```text
ee65d825253107b7 fd890f211a8e6a2d
```

**Common digest $H_5(IV,M)=H_5(IV,M')$ — 32 bytes**

<!-- field:digest -->
```text
d0e0e848ba0f2269 f6c718f15220dd65
e5256ddf2733d7f6 b39d12cd1dfac1f7
```

<!-- /collision:P4 -->

The message differences, expressed as little-endian word integers, are

$$
\Delta M_0=\mathtt{8000000000000000},\qquad
\Delta M_1=\mathtt{2d6a8e1a210f89fd}.
$$

The first blocks introduce a rate-only difference. After $P_5$, the states again differ only in the rate. The second blocks cancel that difference, merging the entire 320-bit state. The common continuation through permutation calls, padding, and squeezing gives $H_5(IV,M)=H_5(IV,M')$ with $M\ne M'$.

The [standalone Python verifier](verification/verify_collisions.py) recomputes all seven complete digests and state merges, checks the displayed P4 fields against the [collision data](verification/collisions.json), and includes a NIST initialization test and altered-parameter controls. Run it from this presentation directory with Python 3.8 or newer; only the standard library is required:

```bash
python3 verification/verify_collisions.py \
  --markdown abstract_5r_ascon_hash256_sfs_practical_collision.md \
  --negative-controls
```

Expected final line: `7 / 7 collision pairs verified.`

## 5-round attack mechanism

![Two-block construction of the first practical 5-round SFS collisions](figures/technical_route.png)

**Figure 1.** New characteristic A ($w=308$), with rounds numbered 0–4: the green connector solves rounds 2–4, and the yellow prefix is checked backward. The first message block introduces a rate difference; the second cancels the output difference and merges the states before the common continuation and 256-bit output. Probability labels denote local-DDT products for the indicated spans; band geometry is schematic.

[Editable TikZ](figures/technical_route.tex) · [Vector PDF](figures/technical_route.pdf)

## Supporting tables

- [Practical results and static GAD comparison](tables/results_comparison.md)
- [Stage-by-stage complexity and cost units](tables/complexity_breakdown.md)
- [Complete collision pairs and solver experiments](tables/experimental_validation.md)
- [Round profiles and endpoint differences](tables/trail_comparison.md)

## References

- <a id="ref-lllqs25"></a>**[LLLQS25]** G. Liu, S. Li, H. Li, W. Qiu, and S. Sun. *SAT-Based Space Partitioning and Applications to Ascon-Hash256 Cryptanalysis*. FSE 2026; ToSC 2025(3), 577–632. [Published paper](https://doi.org/10.46586/tosc.v2025.i3.577-632); [ePrint](https://eprint.iacr.org/2025/1542). Section 4.3.2, Table 11, and Tables 21–26.
- <a id="ref-nist25"></a>**[NIST25]** M. Sönmez Turan et al. *Ascon-Based Lightweight Cryptography Standards for Constrained Devices: Authenticated Encryption, Hash, and Extendable Output Functions*. NIST SP 800-232, August 2025. [Official standard](https://doi.org/10.6028/NIST.SP.800-232), Eq. (3), Section 5, and Algorithm 5.
