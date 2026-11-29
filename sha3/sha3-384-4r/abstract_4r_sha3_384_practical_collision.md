# First Practical Collisions on 4-Round SHA3-384

## Abstract

<!-- abstract:start -->
We present the first practical full 384-bit collisions on 4-round SHA3-384 for two-block messages with the standard fixed IV, domain separation, and padding. The estimated total work is approximately $2^{39.9}$ 4-round permutation equivalents for 1660-bit messages, improving upon the previous best $2^{56.11}$ attack of Cui et al. [[CHCW26]](#ref-chcw26) (CT-RSAC 2026) by 16.2 bits, while reducing prefix storage from $2^{45.92}$ to $2^{28}$. On a workstation with one NVIDIA RTX PRO 6000 Blackwell GPU, we generate one 1660-bit collision pair in 13.50 seconds and four 207-byte pairs in a single 20.29-second run.

Building on the three-stage framework of Huang et al. [[HBDM22]](#ref-hbdm22) (ToSC 2022; FSE 2023), we jointly select the differential trail and connector, lowering the first suffix transition weight from 26 to 24. Retaining two disjoint continuations raises the 3-round suffix probability from $2^{-42}$ to $2^{-39}$. Capacity and padding filtering, compact SAT solving, and GPU enumeration complete the attack. Every permutation uses rounds 0–3. A representative collision pair and standalone verifier accompany the results.
<!-- abstract:end -->

## First practical 4-round collisions

Two completed runs yield five full collision pairs. Both message formats occupy two padded 832-bit blocks and use the standard IV, domain separation, and padding [[FIPS202]](#ref-fips202). Work is measured in 4-round Keccak-f[1600] permutation equivalents; storage counts first-block prefix records.

| Result | Estimated total work | Prefix storage | Full collision pairs |
| --- | ---: | ---: | --- |
| Huang et al. [[HBDM22]](#ref-hbdm22) (FSE 2023), 1660 bits | $2^{59.64}$ | $2^{45.92}$ | — |
| Cui et al. [[CHCW26]](#ref-chcw26) (CT-RSAC 2026), 1660 bits | $2^{56.11}$ | $2^{45.92}$ | — |
| This work, 1660 bits | $\approx 2^{39.9}$ | $2^{28}$ | **1 pair in 13.50 s** |
| This work, 207 bytes | $\approx 2^{40.4}$ | $2^{30}$ | **4 pairs in 20.29 s** |

**Time.** Total work includes preparation, host overhead, complete GPU batches, and restarts, charging both CPU and GPU resources throughout. The 1660-bit attack reduces total work by approximately 16.2 bits compared with [[CHCW26]](#ref-chcw26); see [total-time analysis](tables/total_time_complexity.md) for the normalization and restart derivation.

**Storage.** Prefix hash tables dominate storage in the earlier attacks. Prefix generation and bucketing allocate 5.37 GiB on the GPU for the 1660-bit run ($2^{28}$ prefixes) and 21.21 GiB for the 207-byte run ($2^{30}$ prefixes); see [storage details](tables/complexity_breakdown.md#storage).

**Implementation.** Both runs use one NVIDIA RTX PRO 6000 Blackwell GPU, an AMD Threadripper 9980X CPU, and CaDiCaL 3.1.0 with 128 CPU threads. The four byte-aligned pairs are generated in a single run; see [experimental validation](tables/experimental_validation.md) for stage timings and candidate counts.

## A complete 4-round collision

Let $H_4$ denote SHA3-384 with every permutation call restricted to rounds 0–3. The representative pair `pad8_hit0` consists of distinct 207-byte messages satisfying $H_4(M)=H_4(M')$ in all 384 output bits.

<!-- model:start -->
The target uses $IV=0^{1600}$, an 832-bit rate, a 768-bit capacity, and a 384-bit digest. Each of the two padded blocks is followed by rounds 0–3 of Keccak-f[1600]. The round constants, written as 64-bit numerical values, are:

```text
0000000000000001 0000000000008082
800000000000808a 8000000080008000
```

Messages and digests are byte strings in absorption/output order, with little-endian lanes and lane index $x+5y$. Each byte is processed LSB-first. SHA-3 domain separation `01` followed by `pad10*1` appends the byte `86` to each 207-byte message. The digest is taken from lanes 0–5 after the second absorption.
<!-- model:end -->

Spaces separate hexadecimal groups of up to eight bytes; line breaks only format the byte strings. Both messages are shown in full, before padding.

<!-- collision:pad8_hit0:start -->
**Message M (207 bytes)**

```text
e29ec91027112620 3438335f33414853 0000000000000000 0000000000000000
0000000000000000 0000000000000000 0000000000000000 0000000000000000
0000000000000000 0000000000000000 0000000000000000 0000000000000000
0000000000000000 583d9f0ee0e062c8 7edb7ba7f035e84f 238a5e0bae759525
07a63bd393861621 1f0d5dd372d3666d 72646b9339399630 489b0f940373990c
2dfc5e5bdae64a8c ab5dc6e2ed6c1ba9 b699675a5331105d 63613265a9c8d013
168f0655e4d43d73 3b737706666c57
```

**Message M' (207 bytes)**

```text
6848db2527112620 3438335f33414853 0000000000000000 0000000000000000
0000000000000000 0000000000000000 0000000000000000 0000000000000000
0000000000000000 0000000000000000 0000000000000000 0000000000000000
0000000000000000 6b103e832cb53dd0 bf0c783be677024d fa87cc401486d45d
4b02f36b1e82e589 87a4dedc91dbcd9a 2ba15afa8ab5eab5 cc13519077b9e81f
6e174e7e8d36c4b3 4e4eb6a0b3680bb4 1038e5b5fb699109 904dfcfd67536af3
346b57b0f99322d5 c388ddacda9ae2
```

**Common digest (48 bytes)**

```text
61ad86215e7e6f5f 96b9ac75ca4ec2d0 602592cacd0c8323
e7b50229c5a3c65a 538317c528fa1f0e e47fdf5baa76a1e9
```
<!-- collision:pad8_hit0:end -->

The [standalone verifier](verification/verify_collisions.py) recomputes both hashes and checks the displayed messages, digest, and target parameters against the [collision data](verification/collisions.json). Its 24-round implementation is also checked against `hashlib.sha3_384`. From this directory, run with Python 3.8 or later; only the standard library is required:

```bash
python3 -B verification/verify_collisions.py
```

Expected final line: `PASS: 1 collision pair and its displayed target parameters.`

## 4-round attack mechanism

First-block generation supplies the chaining values for the second absorption. The 1-round SAT connector enforces the capacity and padding constraints together with the selected difference $\Delta\alpha_1$, yielding an affine space of second-block pairs. GPU enumeration searches this space for either of two disjoint 3-round continuations with zero digest difference.

![State geometry of the two-block attack](figures/technical_route.png)

**Figure 1.** Second-block attack geometry following [[HBDM22]](#ref-hbdm22), Figure 3: gray marks the capacity fixed by the first-block chaining values, green the 1-round connector, and yellow the 3-round differential. The branches are disjoint, and their probabilities use the DDT model; band shapes are schematic.

[Editable TikZ](figures/technical_route.tex) · [Vector PDF](figures/technical_route.pdf)

Connector constraints and filtering methods are given in the [stage-by-stage analysis](tables/complexity_breakdown.md); exact bit positions are compared below.

## Differential comparison

![Exact active-bit patterns of the old and new suffixes](figures/trail_comparison.png)

**Figure 2.** Active-bit states at the inputs to $\chi_1,\chi_2,\chi_3$, with DDT-model probabilities. Arrows apply $\chi_i$ then $\lambda=\pi\circ\rho\circ\theta$; the final arrows apply $\chi_3$ and digest projection. Baseline states are redrawn from [[HBDM22]](#ref-hbdm22), Table 4; new states follow the selected trail and collision traces.

[Editable TikZ](figures/trail_comparison.tex) · [Vector PDF](figures/trail_comparison.pdf)

## Supporting tables

- [Comparison with previous collision attacks](tables/results_comparison.md)
- [Stage-by-stage complexity and technical improvements](tables/complexity_breakdown.md)
- [Total time in 4-round permutation equivalents](tables/total_time_complexity.md)
- [Experiments and reproduction](tables/experimental_validation.md)
- [Exact trail data and notation](tables/trail_comparison.md)

## References

- <a id="ref-hbdm22"></a>**[HBDM22]** Senyang Huang, Orna Agmon Ben-Yehuda, Orr Dunkelman, and Alexander Maximov. *Finding Collisions against 4-Round SHA-3-384 in Practical Time*. IACR ToSC 2022(3), 239–270; presented at FSE 2023. [Published article](https://doi.org/10.46586/tosc.v2022.i3.239-270), [local copy](references/hbdm22.pdf), [FSE 2023 slides](https://iacr.org/submit/files/slides/2023/fse/fse2023/tosc2022_3_34/slides.pdf). Figure 3, Table 4, and Section 7.
- <a id="ref-chcw26"></a>**[CHCW26]** Longzheng Cui, Kai Hu, Jiamin Cui, and Meiqin Wang. *Improved Collision Attacks on 4-Round SHA3-384*. CT-RSAC 2026, LNCS 16496, 291–309. [Publication](https://doi.org/10.1007/978-3-032-22931-1_11), [local copy](references/chcw26.pdf), [conference manuscript](https://conference.wsu.edu/ct-rsa-2026/documents/2026/02/improved-collision-attacks-on-4-round-sha3-384.pdf/), [proceedings](https://link.springer.com/book/10.1007/978-3-032-22931-1). Sections 2.4 and 5.1–5.3.
- <a id="ref-fips202"></a>**[FIPS202]** NIST. *SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions*, 2015. [Official standard](https://doi.org/10.6028/NIST.FIPS.202), Sections 3–6.
