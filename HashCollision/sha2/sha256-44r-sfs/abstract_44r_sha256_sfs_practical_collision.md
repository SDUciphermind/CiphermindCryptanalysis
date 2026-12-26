# A Semi-Free-Start Collision for 44-Round SHA-256

<!-- Abstract: 162 words, excluding citation labels. -->

## Abstract

<!-- abstract:start -->
We present an independently discovered semi-free-start collision for the first 44 rounds of the SHA-256 compression function, produced by our autonomous agent system (`AIMind`). Two distinct 512-bit blocks share a chosen chaining value and produce the same 256-bit output after feed-forward. This result is **not** the first 44-round semi-free-start collision; concurrent 44- and 45-round collisions were recently published by Prof. Hongbo Yu's team at Tsinghua University (Wishful Cryptanalysis team) [[WC26]](#ref-wc26). Whereas [[WC26]](#ref-wc26) exploits a double-zero interior schedule ($\Delta W_{12}=\Delta W_{13}=0$), our agent-found pair uses a structurally distinct no-interior-zero quadruple-word cascade (`QUAD-106`) in which working states diverge in round 5 and cancel cleanly at round 29 via a single-bit MSB schedule difference, leaving all eight registers equal across rounds 30–43.

Combining dual-parity heavy-hitter schedule search ($\mathrm{SUM}=100.19/128$), branchless 16-state SWAR register carry-DP, `W[12]` carry pinning, and exact `W[10]` parity DP, a single NVIDIA GeForce RTX 3060 GPU found the verified pair in 738.811 seconds across 74 Mega-Leaves.
<!-- abstract:end -->

## Concurrent work

This 44-round pair is an independent collision discovered by our own agent workflow and is **not** claimed as a first result. In December 2026, Prof. Hongbo Yu's team at Tsinghua University (Wishful Cryptanalysis team, `DayanCryptoLab/WishfulCryptanalysis`) [[WC26]](#ref-wc26) reported practical 44-round and 45-round semi-free-start collisions for SHA-256. We reviewed and referenced Prof. Hongbo Yu's 44-round result for comparative structural analysis: [[WC26]](#ref-wc26) uses a double-zero interior schedule ($\Delta W_{12}=\Delta W_{13}=0$, $p=5, e=29, q=14$) that reduces the active message-word span to 15 words, whereas our agent-constructed `QUAD-106` collision keeps all 16 message words $W_5\ldots W_{20}$ active ($\Delta W_{13}=+8, \Delta W_{12}=\texttt{0xeffe0001}, \Delta W_{11}=-2^{21}, \Delta W_{10}=\texttt{0xeefc2008}$) and closes the coupled 4-word system directly via a GPU carry-DP cascade. Both approaches confirm that 44-round semi-free-start collisions are practical on commodity hardware via distinct differential structures.

## Results overview

Each result uses a single chosen chaining value for both blocks and compares all 256 output bits. The timings cover different tasks, trail structures, and hardware.

| Result | Rounds | Reported time and scope | Collision evidence |
| --- | ---: | --- | --- |
| Mendel et al. [[MNS13]](#ref-mns13), EUROCRYPT 2013 | 38 | About 8 h on 1 CPU for the trail and pair | Pair in Table 8 |
| Li et al. [[LLW23]](#ref-llw23), ePrint 2023 | 39 | About 3 h on 120 threads for a pair | Earlier run |
| Li et al. [[LLW24]](#ref-llw24), EUROCRYPT 2024 | 39 | 120 s on 26 threads for a pair with a given trail | Pair in Table 5 |
| AIMind [[AIM26]](#ref-aim26), 2026 | 40 | 444.304 s for three GPU stages, up to 4 L20s | 12 reported, 1 supplied |
| AIMind [[AIM43]](#ref-aim43), 2026 | 43 | 294.15 s end-to-end on 1 RTX 3060 ($p=4, L=10$) | 1 complete pair |
| Wishful Cryptanalysis (Tsinghua, Prof. Hongbo Yu et al.) [[WC26]](#ref-wc26), Dec 2026 | 44 / 45 | Concurrent work ($pprox 2^{36}\,E_{44}$, double-zero interior schedule) | Public 44r & 45r pairs |
| **AIMind [[AIM44]](#ref-aim44) (this work, independent agent run)** | **44** | **738.811 s** live GPU run on **1 RTX 3060** ($p=5, L=10$, `QUAD-106`) | **1 complete pair supplied** |

The 738.811 s run time covers the live 44-round GPU+CPU search on a single RTX 3060 (excluding 360 s reusable GPU schedule hunting and under 1 s final CPU verification). The [timing breakdown](tables/complexity_breakdown.md) gives exact stage-by-stage work and bounds.

## A representative collision pair

We use rounds 0 through 43 with constants $K_0,\ldots,K_{43}$ and the wordwise feed-forward in [[FIPS]](#ref-fips). Each block contains 16 big-endian 32-bit words and enters the compression function directly, without padding. The shared chaining value is chosen for this pair. Standard SHA-256 uses its prescribed initial value, padding and 64 rounds.

**Shared chaining value $H$ (256 bits)**

```text
070b4353d7198ea3 c079f673941e72af c079457572496040 d9009378a8d7e24b
```

**Message $M_1$ (512 bits)**

```text
c420c8361f4bf618 a67299ab101de72e 4a8032b1a1edfa64 e7adc2567c386707
990bd91289bb027f 52893dce54e99b3e d947e574966edc01 4ef5e75af56e6866
```

**Message $M_2$ (512 bits)**

```text
c420c8361f4bf618 a67299ab101de72e 4a8032b17ba40cf4 7e7a2dfb245832df
dc97dd5a557e6aff 41855dd654c99b3e c945e575966edc09 009dfa1dc0cbf0b9
```

**Common compression output (256 bits)**

```text
7590933fc32a5d6a de348abb09dcf7c3 bba4e3dd716d7de1 bb63ca6f78e577b7
```

Whitespace separates 8-byte groups. The first 5 message words agree and the other 11 differ. The pair satisfies

$$
\mathrm{CF}_{44}(H,M_1)=\mathrm{CF}_{44}(H,M_2), \qquad M_1\ne M_2.
$$

Extending this pair by one round changes the result. The next schedule words differ by `11002000` under XOR and the two 45-round outputs differ.

[Verification program](verification/verify_collisions.py) · [Machine-readable pair](evidence/R44_CASCADE_COLLISION_WITNESS.json) · [Experiment details](tables/experimental_validation.md)

From the extracted directory, run the following command with Python 3.8 or later. The verifier uses only the standard library.

```bash
python verification/verify_collisions.py
```

A successful run prints four `PASS` lines and the common output above. The program checks the four displayed fields against the data and the recomputed output, then tests the 45-round boundary.

## Figures and tables

![The working states diverge in round 5 and rejoin after round 29.](figures/technical_route.png)

**Figure 1.** $S_i$ is the state entering round $i$, with $S_{44}$ taken before feed-forward. Yellow follows the two computations while their states differ. Green marks the cancellation in round 29, when the MSB difference in $W_{29}$ offsets the remaining difference in register $h$.

[Vector figure](figures/technical_route.pdf) · [Editable TikZ](figures/technical_route.tex) · [Bit-level plot](evidence/r44_differential_trail_viz.png)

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
- <a id="ref-aim43"></a>**[AIM43]** AIMind. *43-Step SHA-256 Semi-Free-Start Collision via Shift-Invariant Backward Cascade, Minimum-Weight $\sigma_0^{-1}$ Pinning, and 160-State Register Carry-DP*. Release 2026-12-23.
- <a id="ref-wc26"></a>**[WC26]** Hongbo Yu, Guoxiao Liu, Keting Jia, Xiaoyun Wang et al. (Wishful Cryptanalysis Team, Dayan Cryptography Lab, Tsinghua University). *Practical Semi-Free-Start Collisions on 44- and 45-Round SHA-256* (concurrent work). December 2026. [Repository](https://github.com/DayanCryptoLab/WishfulCryptanalysis)
- <a id="ref-aim44"></a>**[AIM44]** AIMind. *44-Step SHA-256 Semi-Free-Start Collision via No-Interior-Zero QUAD-106 Cascade, 16-State SWAR Carry-DP, and Multi-Coset Mega-Leaf Scanning*. Release 2026-12-26. [Run summary](evidence/sha256_44step_sfs_collision_summary.md) · [Audit](evidence/blind_audit_report_r44.md) · [Pair](evidence/R44_CASCADE_COLLISION_WITNESS.json)
