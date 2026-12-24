# A Semi-Free-Start Collision for 43-Round SHA-256

<!-- Abstract: 158 words, excluding citation labels. -->

## Abstract

<!-- abstract:start -->
We present a semi-free-start collision for the first 43 rounds of the SHA-256 compression function. Two distinct 512-bit blocks share a chosen chaining value and produce the same 256-bit output after feed-forward. The pair extends the 39-round result of Li, Liu and Wang [[LLW24]](#ref-llw24) at EUROCRYPT 2024 by four rounds and the 40-round FUSE-27 result [[AIM26]](#ref-aim26) by three rounds. In the supplied pair, the working states diverge in round 4. A single-bit MSB difference in the message schedule cancels the last register difference in round 28, leaving the states equal for the remaining 14 rounds.

Our shift-invariant backward-cascade construction combines minimum-weight $\sigma_0^{-1}$ pinning with a 20-byte register-only 160-state exact carry-DP, collapsing triple-word closure from $2^{96}$ to $2^{22.05}$ states, paired with multi-coset Mega-Leaf scanning and a $312\times$ algebraic prefilter. On a single NVIDIA GeForce RTX 3060 GPU, the end-to-end search took 294.15 seconds across 96 Mega-Leaves and produced the verified colliding pair supplied here.
<!-- abstract:end -->

## Results overview

Each result uses a single chosen chaining value for both blocks and compares all 256 output bits. The timings cover different tasks and hardware. The comparison measures the number of rounds reached.

| Result | Rounds | Reported time and scope | Collision evidence |
| --- | ---: | --- | --- |
| Mendel et al. [[MNS13]](#ref-mns13), EUROCRYPT 2013 | 38 | About 8 h on 1 CPU for the trail and pair | Pair in Table 8 |
| Li et al. [[LLW23]](#ref-llw23), ePrint 2023 | 39 | About 3 h on 120 threads for a pair | Earlier run |
| Li et al. [[LLW24]](#ref-llw24), EUROCRYPT 2024 | 39 | 120 s on 26 threads for a pair with a given trail | Pair in Table 5 |
| AIMind [[AIM26]](#ref-aim26), 2026 | 40 | 444.304 s for three GPU stages, up to 4 L20s | 12 reported, 1 supplied |
| This work (41r / 42r milestones) | 41 / 42 | 563.60 s / 79.03 s on 1 RTX 3060 ($p=2,3$; $L=10$) | Both blind-audited |
| **AIMind [[AIM43]](#ref-aim43) (43r record)** | **43** | **294.15 s** end-to-end on **1 RTX 3060** ($p=4, L=10$) | **1 complete pair supplied** |

The 294.15 s run time covers all four GPU search stages on a single RTX 3060 (excluding 10.3 s one-time CPU schedule preprocessing and under 1 s final CPU verification). The [timing breakdown](tables/complexity_breakdown.md) gives exact stage-by-stage work and bounds.

## A representative collision pair

We use rounds 0 through 42 with constants $K_0,\ldots,K_{42}$ and the wordwise feed-forward in [[FIPS]](#ref-fips). Each block contains 16 big-endian 32-bit words and enters the compression function directly, without padding. The shared chaining value is chosen for this pair. Standard SHA-256 uses its prescribed initial value, padding and 64 rounds.

**Shared chaining value $H$ (256 bits)**

```text
3242fb7d0b2934df 9a12a154500b866f ad6413d8fac24889 d0fc57d39efd726b
```

**Message $M_1$ (512 bits)**

```text
e7db705d8ca3b9a9 291b5e84b22cd11b b4317e21ac14fb09 cda53932eb6af533
285574763c6e6f5f 7ac57184d959db64 9420cc0a5d035125 2db0346b000ec00d
```

**Message $M_2$ (512 bits)**

```text
e7db705d8ca3b9a9 291b5e84b22cd11b eb47291f89aa45c5 a9fe366c2a5a3bce
1df3a8827d5e4f5f f2c47184d959db60 f57ddfae66ab3fb8 4067070ed3c0bad1
```

**Common compression output (256 bits)**

```text
07c282f73240d54a 031830a8a1c8b93f 521dce16bafdc598 d9aa4ab178a4b891
```

Whitespace separates 8-byte groups. The first 4 message words agree and the other 12 differ. The pair satisfies

$$
\mathrm{CF}_{43}(H,M_1)=\mathrm{CF}_{43}(H,M_2), \qquad M_1\ne M_2.
$$

Extending this pair by one round changes the result. The next schedule words differ by `2f006000` under XOR and the two 44-round outputs differ.

[Verification program](verification/verify_collisions.py) · [Machine-readable pair](evidence/R43_CASCADE_COLLISION_WITNESS.json) · [Experiment details](tables/experimental_validation.md)

From the extracted directory, run the following command with Python 3.8 or later. The verifier uses only the standard library.

```bash
python verification/verify_collisions.py
```

A successful run prints four `PASS` lines and the common output above. The program checks the four displayed fields against the data and the recomputed output, then tests the 44-round boundary.

## Figures and tables

![The working states diverge in round 4 and rejoin after round 28.](figures/technical_route.png)

**Figure 1.** $S_i$ is the state entering round $i$, with $S_{43}$ taken before feed-forward. Yellow follows the two computations while their states differ. Green marks the cancellation in round 28, when the MSB difference in $W_{28}$ offsets the remaining difference in register $h$.

[Vector figure](figures/technical_route.pdf) · [Editable TikZ](figures/technical_route.tex) · [Bit-level plot](evidence/r43_differential_trail_viz.png)

- [Table 1. Results comparison](tables/results_comparison.md)
- [Table 2. Construction and computational cost](tables/complexity_breakdown.md)
- [Table 3. Experimental validation](tables/experimental_validation.md)
- [Table 4. Round-by-round differences](tables/trail_comparison.md)

## References

- <a id="ref-mns13"></a>**[MNS13]** Florian Mendel, Tomislav Nad and Martin Schläffer. *Improving Local Collisions: New Attacks on Reduced SHA-256*. EUROCRYPT 2013, LNCS 7881, §6.3 and Tables 5 and 8. [Publisher](https://doi.org/10.1007/978-3-642-38348-9_16) · [Paper](https://pure.tugraz.at/ws/portalfiles/portal/2784802/sha2eurocrypt.pdf)
- <a id="ref-llw23"></a>**[LLW23]** Yingxin Li, Fukang Liu and Gaoli Wang. *New Records in Collision Attacks on RIPEMD-160 and SHA-256*. Cryptology ePrint Archive, 2023/285, abstract. [Preprint](https://eprint.iacr.org/2023/285)
- <a id="ref-llw24"></a>**[LLW24]** Yingxin Li, Fukang Liu and Gaoli Wang. *New Records in Collision Attacks on SHA-2*. EUROCRYPT 2024, Part I, pp. 158-186. See §4.1 and Tables 4 and 5 in the ePrint version. [Publisher](https://doi.org/10.1007/978-3-031-58716-0_6) · [Paper](https://eprint.iacr.org/2024/349.pdf)
- <a id="ref-fips"></a>**[FIPS]** National Institute of Standards and Technology. *Secure Hash Standard (SHS)*. FIPS 180-4, August 2015, §§4.2.2 and 6.2.2. [Standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)
- <a id="ref-aim26"></a>**[AIM26]** AIMind. *40-Step SHA-256 Semi-Free-Start Collision via Three-Level Rotation-Free LSB-to-MSB Algebraic Cascade*. Release 1796729139_880dc8, 16 December 2026.
- <a id="ref-aim43"></a>**[AIM43]** AIMind. *43-Step SHA-256 Semi-Free-Start Collision via Shift-Invariant Backward Cascade, Minimum-Weight $\sigma_0^{-1}$ Pinning, and 160-State Register Carry-DP*. Release 2026-12-23. [Run summary](evidence/sha256_43step_sfs_collision_summary.md) · [Audit](evidence/blind_audit_report_r43.md) · [Pair](evidence/R43_CASCADE_COLLISION_WITNESS.json)
