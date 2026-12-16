# A Semi-Free-Start Collision for 40-Round SHA-256

<!-- Abstract: 146 words, excluding the citation label. -->

## Abstract

<!-- abstract:start -->
We present a semi-free-start collision for the first 40 rounds of the SHA-256 compression function. Two distinct 512-bit blocks share a chosen chaining value and produce the same 256-bit output after feed-forward. The pair extends the 39-round result of Li, Liu and Wang [[LLW24]](#ref-llw24) at EUROCRYPT 2024 by one round. In the supplied pair, the working states diverge in round 4. A difference in the message schedule cancels the last register difference in round 25, leaving the states equal for the remaining 14 rounds.

The FUSE-27 construction solves three constraints from the least significant bit upward and checks the message schedule at round 19. On four NVIDIA L20 GPUs, the 96-bit matching stage took 440.0 seconds and yielded 16 candidates. The three GPU stages took 444.304 seconds in total. AIMind reports 12 colliding pairs from the final stage and supplies one complete pair, which we verify here.
<!-- abstract:end -->

## Results overview

Each result uses a single chosen chaining value for both blocks and compares all 256 output bits. The timings cover different tasks and hardware. The comparison measures the number of rounds reached.

| Result | Rounds | Reported time and scope | Collision evidence |
| --- | ---: | --- | --- |
| Mendel et al. [[MNS13]](#ref-mns13), EUROCRYPT 2013 | 38 | About 8 h on 1 CPU for the trail and pair | Pair in Table 8 |
| Li et al. [[LLW23]](#ref-llw23), ePrint 2023 | 39 | About 3 h on 120 threads for a pair | Earlier run |
| Li et al. [[LLW24]](#ref-llw24), EUROCRYPT 2024 | 39 | 120 s on 26 threads for a pair with a given trail | Pair in Table 5 |
| **AIMind [[AIM]](#ref-aim)** | **40** | **444.304 s** for three GPU stages, up to 4 L20s | **12 reported, 1 supplied** |

The GPU times exclude CPU schedule selection (under 10 s) and the final CPU check (under 1 s). The [timing breakdown](tables/complexity_breakdown.md) gives the bound for all five stages.

## A representative collision pair

We use rounds 0 through 39 with constants $K_0,\ldots,K_{39}$ and the wordwise feed-forward in [[FIPS]](#ref-fips). Each block contains 16 big-endian 32-bit words and enters the compression function directly, without padding. The shared chaining value is chosen for this pair. Standard SHA-256 uses its prescribed initial value, padding and 64 rounds.

**Shared chaining value $H$ (256 bits)**

```text
be92d4fdfda38ba6 6f7de8a6d140a9da b953322e52937fd3 215bd349e99ec1fa
```

**Message $M_1$ (512 bits)**

```text
01d3b3f9a6aca43f f66f7e2778c385dd 9ea6e27493248122 4680a0b950ce7c9e
020f119d6ecc4c25 55df1c724ec7edd3 4c9cd628930e723b b46ae5dc1f5ef330
```

**Message $M_2$ (512 bits)**

```text
01d3b3f9a6aca43f f66f7e2778c385dd d239c3ab8ee934df e6bf109b672537d9
9a2296eff0af3835 45d794624c87acc3 5207cccff28ef7ab 1bdd117834e3954a
```

**Common compression output (256 bits)**

```text
ab0642087d3a2118 c46b84219c859b05 e0b0cfa6730fb7c0 80fa95edf975931b
```

Whitespace separates 8-byte groups. The first 4 message words agree and the other 12 differ. The pair satisfies

$$
\mathrm{CF}_{40}(H,M_1)=\mathrm{CF}_{40}(H,M_2), \qquad M_1\ne M_2.
$$

Extending this pair by one round changes the result. The next schedule words differ by `3d5cd3ee` under XOR and the two 41-round outputs differ.

[Verification program](verification/verify_collisions.py) · [Machine-readable pair](evidence/R40_FUSE27_COLLISION_WITNESS.json) · [Experiment details](tables/experimental_validation.md)

From the extracted directory, run the following command with Python 3.8 or later. The verifier uses only the standard library.

```bash
python verification/verify_collisions.py
```

A successful run prints four `PASS` lines and the common output above. The program checks the four displayed fields against the data and the recomputed output, then tests the 41-round boundary.

## Figures and tables

![The working states diverge in round 4 and rejoin after round 25.](figures/technical_route.png)

**Figure 1.** $S_i$ is the state entering round $i$, with $S_{40}$ taken before feed-forward. Yellow follows the two computations while their states differ. Green marks the cancellation in round 25, when the difference in $W_{25}$ offsets the remaining difference in register $h$.

[Vector figure](figures/technical_route.pdf) · [Editable TikZ](figures/technical_route.tex) · [Original bit-level plot](evidence/r40_differential_trail_viz.png)

- [Table 1. Results comparison](tables/results_comparison.md)
- [Table 2. Construction and computational cost](tables/complexity_breakdown.md)
- [Table 3. Experimental validation](tables/experimental_validation.md)
- [Table 4. Round-by-round differences](tables/trail_comparison.md)

## References

- <a id="ref-mns13"></a>**[MNS13]** Florian Mendel, Tomislav Nad and Martin Schläffer. *Improving Local Collisions: New Attacks on Reduced SHA-256*. EUROCRYPT 2013, LNCS 7881, §6.3 and Tables 5 and 8. [Publisher](https://doi.org/10.1007/978-3-642-38348-9_16) · [Paper](https://pure.tugraz.at/ws/portalfiles/portal/2784802/sha2eurocrypt.pdf)
- <a id="ref-llw23"></a>**[LLW23]** Yingxin Li, Fukang Liu and Gaoli Wang. *New Records in Collision Attacks on RIPEMD-160 and SHA-256*. Cryptology ePrint Archive, 2023/285, abstract. [Preprint](https://eprint.iacr.org/2023/285)
- <a id="ref-llw24"></a>**[LLW24]** Yingxin Li, Fukang Liu and Gaoli Wang. *New Records in Collision Attacks on SHA-2*. EUROCRYPT 2024, Part I, pp. 158-186. See §4.1 and Tables 4 and 5 in the ePrint version. [Publisher](https://doi.org/10.1007/978-3-031-58716-0_6) · [Paper](https://eprint.iacr.org/2024/349.pdf)
- <a id="ref-fips"></a>**[FIPS]** National Institute of Standards and Technology. *Secure Hash Standard (SHS)*. FIPS 180-4, August 2015, §§4.2.2 and 6.2.2. [Standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)
- <a id="ref-aim"></a>**[AIM]** AIMind. *40-Step SHA-256 Semi-Free-Start Collision via Three-Level Rotation-Free LSB-to-MSB Algebraic Cascade*. Release 1796729139_880dc8, 16 December 2026. [Run summary](evidence/sha256_40step_sfs_collision_summary.md) · [Audit](evidence/blind_audit_report_r40.md) · [Pair](evidence/R40_FUSE27_COLLISION_WITNESS.json)
