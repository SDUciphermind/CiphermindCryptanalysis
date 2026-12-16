# Practical 6-Round Semi-Free-Start Collisions for Ascon-Hash256

## Abstract

<!-- abstract:start -->
We present practical semi-free-start collisions for 6-round Ascon-Hash256, extending the 4-round practical results of Liu et al. [[LLLQS25]](#ref-lllqs25) (ToSC 2025; FSE 2026) by 2 rounds. The attack uses a common chosen 320-bit initial state and produces equal 256-bit digests with NIST message encoding and padding. We provide 6 distinct collision witnesses: 5 for the NIST Ascon-p[6] constants and 1 for the first 6 constants of Ascon-p[12]. Two witnesses also admit 15-byte messages with only 2 padded blocks.

For a representative trail class, yield-normalized GPU benchmarks reduce online work from approximately $2^{45.30}$ to $2^{43.15}$ Ascon-p[6]-equivalents, a 2.15-bit reduction under the residual-probability model and an assumed supply of comparable trails. Preprocessing takes less than 10 minutes on a multicore CPU. A separate run captured 3 new collisions in 480.49 seconds on an RTX 5080 and an L20, averaging $2^{43.96}$ p[6]-equivalents per collision. The method combines a capacity-cancelling differential tail, affine S-box decomposition, and a three-level bitmask tree that filters 64 rotations before state reconstruction. Every witness merges the full internal state before the second permutation call and remains a collision with 12-round squeezing.
<!-- abstract:end -->

## Result overview

The classical SFS model permits one shared, attacker-chosen initial chaining state $IV\in\{0,1\}^{320}$ immediately before message absorption. The state has length $n=320$, rate 64, capacity 256, and digest length 256 bits. All absorption calls use the specified 6-round permutation. The target is this reduced-round, chosen-IV variant of Ascon-Hash256; message encoding and padding follow [[NIST25]](#ref-nist25).

Dobraunig et al. [[DEMS19]](#ref-dems19) (technical report, 2019) demonstrated 4-round SFS collisions. Liu et al. used SAT-based space partitioning to reduce the 4-round trail weight from 295 to 250 and supplied 3-round and 4-round collision pairs. This work extends those practical results to 6 rounds. The internal implementation comparison below concerns the same 6-round construction; DDT trail weights and attack-time exponents measure different quantities.

The implementation benchmarks use elapsed time multiplied by raw p[6] throughput on the same devices. Their unit-yield normalization assumes the modeled residual probabilities and an equivalent supply of trails. The catalog contains only 4 trails in the benchmark class, so the normalized cost is separate from the measured collision batch.

| Result / implementation | Online cost or trail metric | Concrete result |
| --- | --- | --- |
| Dobraunig et al. [[DEMS19]](#ref-dems19), 4-round legacy Ascon-Hash | Practical; trail weight 295 | 4-round collision pair |
| Liu et al. [[LLLQS25]](#ref-lllqs25), 3-round / 4-round | Practical; trail weights 216 / 250 | 3-round and 4-round pairs |
| This work, 6-round baseline v4.1 | Yield-normalized benchmark: approximately $2^{45.30}$ p[6]-equivalents | 2 NIST witnesses and 1 prefix witness |
| This work, 6-round bitmask tree v6.5 | Yield-normalized benchmark: approximately $2^{43.15}$ p[6]-equivalents | 2.15-bit / 4.43-fold calibrated reduction |
| This work, v6.5 collision batch | **Observed mean: $2^{43.96}$ p[6]-equivalents** | **3 new NIST witnesses in 480.49 s on 2 GPUs** |

Thus, the package contains **6 searched collision witnesses and 8 message representations**, including the two derived 15-byte forms. The model reduces reconstructed candidates per expected collision from $2^{44}$ before the old $R_2$ filter to $2^{37}$ after the new early filter. This 128-fold reduction counts candidates at different filtering stages; the calibrated implementation gain is 4.43-fold. Preprocessing adds less than 10 minutes of multicore CPU time; a calibrated CPU-to-p[6] conversion is unavailable. The [complexity breakdown](tables/complexity_breakdown.md) gives the stage costs, normalization, finite-pool yield, and memory accounting.

## Representative full-output collision

NIST Witness 3, found with the bitmask-tree implementation, uses constants `96 87 78 69 5a 4b` for every absorption and reduced squeezing call. Words are ordered $(x_0,x_1,x_2,x_3,x_4)$, with $x_0$ the rate word. The IV lists numerical 64-bit words; messages and digests list bytes in transmission order. Decode each 8-byte message block little-endian. Append byte `01` and then zero bytes to the next 8-byte boundary, including a new padding block for an aligned message.

**Shared IV (320 bits, numerical words)**

```text
0000000000000000 713c9a4c773fdfd6 4afad3e68871d890
8fe47511c6275514 a3503fe5937f870b
```

**Message $M$ (16 bytes, before padding)**

```text
949b1fd59c07412c 0000000000000000
```

**Message $M'$ (16 bytes, before padding)**

```text
948b1fd59c07412c 2102008110014018
```

**Common digest (256 bits, 6-round squeezing)**

```text
0435b065d600d3b3 1b5a7c786c235981 14a7ccebe2e1baaf 5e754977397a4dfe
```

The input difference is $(\mathtt{0000000000001000},0,0,0,0)$. After the first permutation, the difference is $(\mathtt{1840011081000221},0,0,0,0)$. The second message-block difference cancels this rate word, giving an exact 320-bit state collision before the second permutation. The shared continuation therefore yields equal digests also when squeezing uses Ascon-p[12].

The [standalone verifier](verification/verify_collisions.py) requires Python 3.9 or later and only the standard library. It checks all 6 witnesses, both 15-byte forms, both squeezing conventions, intermediate states, independent S-box implementations, and the NIST empty-message known-answer test. Run from this directory:

```bash
python3 verification/verify_collisions.py
```

Complete data: [NIST 1](verification/witness_1_nist_p6.json), [NIST 2](verification/witness_2_nist_p6.json), [NIST 3](verification/witness_3_nist_p6.json), [NIST 4](verification/witness_4_nist_p6.json), [NIST 5](verification/witness_5_nist_p6.json), and [Prefix 1](verification/witness_6_prefix6.json). The 15-byte forms derive from NIST 2 and NIST 4. Machine-readable [verification results and derived trails](verification/verification_summary.json) cover all 8 cases.

## Attack mechanism

![Middle-out differential construction and exact rate cancellation](figures/technical_route.png)

*Figure 1.* State differences $\Delta X_i$ mark round boundaries; green denotes the affine connector and yellow denotes differential propagation, with support regrouped schematically. In the representative residual model, $p_{0,1}$ and $p_5$ describe the outer checks, while $p_4$ describes the remaining middle check after exact $R_2$ filtering. The next message block cancels the rate difference, merging the full state; see [[ART]](#ref-art) and the [complexity table](tables/complexity_breakdown.md).

Figure files: [TikZ source](figures/technical_route.tex), [vector PDF](figures/technical_route.pdf).

The last-round input difference is $(0,U,U,0,0)$ with $\operatorname{wt}(U)=4$. Each active S-box takes transition $\mathtt{0c}\rightarrow\mathtt{10}$, leaving only the rate word active. Exact affine decomposition handles weight-2 S-box transitions, and inactive-column linearization reduces the middle equations. The three-level solver shares elimination across 64 cyclic rotations, then combines plane masks and applies exact $R_2$ membership tests before reconstructing 320-bit states. Round-constant contributions remain separate for each rotation.

The [trail table](tables/trail_comparison.md) gives all realized round weights and the representative boundary differences. The [experiment table](tables/experimental_validation.md) connects local checks with complete captures, and the [cluster table](tables/cluster_summary.md) gives the finite 222-trail pool. A separate [7-round analysis](tables/seven_round_analysis.md) reports the 149-trail catalog and adjacent-interface calculations; no complete 7-round collision is supplied.

## References

- <a id="ref-lllqs25"></a>**[LLLQS25]** Guozhen Liu, Shun Li, Huina Li, Weidong Qiu, and Siwei Sun. *SAT-Based Space Partitioning and Applications to Ascon-Hash256 Cryptanalysis*. IACR Transactions on Symmetric Cryptology 2025(3), 577–632; presented at FSE 2026. Relevant locations: Table 1, Section 4.3.2, and Appendix D.5. [Published paper](https://doi.org/10.46586/tosc.v2025.i3.577-632), [ePrint 2025/1542](https://eprint.iacr.org/2025/1542), [conference report](https://soc.ucas.ac.cn/index.php/zh/kycgs/1541-fse-2026).
- <a id="ref-dems19"></a>**[DEMS19]** Christoph Dobraunig, Maria Eichlseder, Florian Mendel, and Martin Schläffer. *Preliminary Analysis of Ascon-Xof and Ascon-Hash*. Technical report, April 2019, Section 3; subsequently archived as ePrint 2024/908. [Designers' report](https://ascon.iaik.tugraz.at/files/Preliminary_Analysis_of_Ascon-Xof_and_Ascon-Hash_v01.pdf), [ePrint record](https://eprint.iacr.org/2024/908).
- <a id="ref-nist25"></a>**[NIST25]** Meltem Sönmez Turan, Kerry A. McKay, Donghoon Chang, Jinkeon Kang, and John Kelsey. *Ascon-Based Lightweight Cryptography Standards for Constrained Devices*. NIST SP 800-232, August 2025. Relevant locations: Sections 2, 3, and 5; Tables 5, 6, and 12. [Standard](https://doi.org/10.6028/NIST.SP.800-232).
- <a id="ref-art"></a>**[ART]** Original research package (the following three files are outside this public archive), *Practical 6-Round Semi-Free-Start Collisions on NIST SP 800-232 Ascon-Hash256*, updated package. Technical report `REPORT_AND_PROOFS.md`, verification suite `verify_all.py`, and bitmask-tree GPU solver `ascon_v62_bitmask_cuda.cu`. Collision values, performance measurements, and 7-round data appear in Sections 4–6. The implementation called v6.5 in the report is supplied under the filename `ascon_v62_bitmask_cuda.cu`.
