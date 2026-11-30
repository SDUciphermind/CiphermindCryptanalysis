# 6-Round SHAKE128 Full-256-Bit Collision Attack: Cost Results

<!-- Abstract: 144 English words; count excludes formulas and citation links. -->

## Abstract

<!-- abstract:start -->
For 6-round SHAKE128 with the full 256-bit digest and one 1338-bit message block, we lower the estimated cost of a classical collision attack from $2^{121}$ six-round evaluations (Tu et al. [[TSGWGX26]](#ref-tsgwgx26), theoretical) and $2^{123.5}$ (Guo et al. [[GLST22]](#ref-glst22), ASIACRYPT 2022) to $2^{79.70}$ in a standardized 56k-bit operation model with the exact early-abort factor, and to $2^{80.92}$ in a constructive 64-bit word-operation model that assumes no early abort ($2^{81.95}$ without BMI2). Wall-clock calibration gives $2^{84.20}$--$2^{84.53}$ six-round evaluation units on two x86-64 CPUs.

The attack retains the GLST22 three-round colliding tail but replaces its $2^{105}$ extrapolated connectors with four explicitly stored two-round connectors. The 155-dimensional connector space absorbs 67 of the 105 third-round equations, leaving 88 free bits per connector; the 38 residual conditions and the $2^{51}$ clustered tail weight set a $2^{89}$ candidate-pair budget, and the four connectors give $\sum E[\mathrm{Coll}]=2.53$ ($1.27$ without clustering). Measurements cover 423,088,256 candidates, 25,520 full 6-round checks, and 64 oracle-verified early-abort survivors, supplied as witness data rather than full collisions.
<!-- abstract:end -->

## Results overview

All rows target a full 256-bit output collision of 6-round NIST FIPS 202 SHAKE128 [[FIPS202]](#ref-fips202) with the standard zero IV, rate 1344 bits, capacity 256 bits, domain separation `1111`, and one 1338-bit message block. Work is normalized to one 6-round Keccak-f[1600] evaluation; nominal operation counts and wall-clock-calibrated units are listed separately. No row exhibits a complete 256-bit collision: the prior bounds are theoretical, and this work supplies early-abort survivors as witness data.

| Result / format | Total work (6r evaluations) | Connectors |
| --- | ---: | ---: |
| Guo, Liu, Song, Tu [[GLST22]](#ref-glst22), ASIACRYPT 2022, Trail No. 3 | $2^{123.5}$ at EA $8.8$; $2^{125.10}$ at EA $\leq 7$ | $2^{105}$ extrapolated, 27 free bits each |
| Tu, Song, Wu, Guo, Weng, Xing [[TSGWGX26]](#ref-tsgwgx26), ePrint 2026/2107, Sect. 5.1 | $2^{121}$, theoretical full 256-bit; $2^{47.82}$ for $d=160$ / 8-bit near-collision | $\approx 2^{105}$ implied by their accounting, 24 free bits each |
| This work, BitOp-56k, 68 of 105 third-round equations absorbed | **$2^{79.70}$** (EA exact); $2^{81.16}$ at EA $\leq 7$ | $4$ explicit |
| This work, BitOp-56k, 67 of 105 third-round equations absorbed | $2^{80.34}$ (EA exact); $2^{82.03}$ at EA $\leq 7$ | $4$ explicit |
| This work, constructive WordOp-64b, zero assumed EA, 67 of 105 absorbed | **$2^{80.92}$** BMI2; $2^{81.95}$ strict RISC | $4$ explicit |
| This work, calibrated native C++17 wall-clock, 67 of 105 absorbed | **$2^{84.20}$--$2^{84.53}$** | $4$ explicit |

Two connector operating points appear above. They share the same trail, the same 155-dimensional connector space and the same four explicitly stored connectors, and differ only in how many third-round equations the connector absorbs (68 or 67 of the 105). The $2^{79.70}$ row is the best total in the standardized 56k-bit model; the same point gives $2^{81.89}$ in the zero-early-abort word model. The $2^{80.92}$ row is the strongest bound that assumes no early abort, and the wall-clock row replaces the assumed early-abort gain by a measured one ($4.25$--$5.06$ bits on real silicon).

## A representative validated survivor pair

The witness below is an early-abort survivor from connector 0 of the Xeon 8558P `native` receipt. Both messages are 1338 bits long; each block is 168 bytes and the final byte carries two message bits in its low positions and the fixed `111111` padding in its high positions. The state uses little-endian 64-bit lanes and $IV=0^{1600}$. The two 256-bit digests differ, so this pair validates the connector and early-abort conditions, not a full collision.

**Message M (168 bytes, 1338 bits)**

```text
a3df89abbffd123c63a9952817e1f9f442aee4ed362111b306e513ddbb8c1762
376e1d2cd307d4ccab289188055ee0560450da0a4d52d3490e8c9c8fa9011f69
f9426a77b4900f966f72428d56053c47de713e13167e2e3879b7ccb41bbbf680
2548d9c32d0e565ec51710f549026fbb14eca9060fc1113c7be3cb1b3ab8ed7f
6fb9a7c15f222aa7d8917e9e4cd72437a4e84e42227e14358bfdadf31f2b5535
2eff0ac575784403
```

**Message M' (168 bytes, 1338 bits)**

```text
e681303f5bc7ac1ea1d381014768550e53bb9fe32c489272e6067f9db28e05a0
8cf9887f9306dec27178486a7c8ada2606a2f5042951e7fa3dcc274d90ba8d6d
21885d32b452119ff6371ed84c8a9ec8dc659d87f5bed66b1bf9c5b213a050d2
406e7993456240d355dca5966d85edbbed6ff857cdd375925aa74b599ec4165d
0d7b80d13b292e27da872f90acff2e36650a76352360863192f9bf46d27f563e
7aa32a479804dc00
```

**Digest of M (256 bits)**

```text
e32cf926a4b37e4b7238bd4610a62ce66176ebf758b8e0933747872c7a8e578e
```

**Digest of M' (256 bits)**

```text
d078a5fa1f2329d72eae63647c21378aca0292545e2264502a89449d0d77ceea
```

Whitespace only separates hexadecimal groups. [Verification program](verification/verify_survivor_pair.py) · [Machine-readable witness](verification/survivor_pair.json)

```bash
python3 verification/verify_survivor_pair.py --markdown abstract_6r_shake128_d256_collision_cost.md
python3 verification/verify_survivor_pair.py --selftest
```

The verifier uses only the Python standard library. Expected output is `SURVIVOR PAIR CHECK: PASS`, a full 256-bit collision reported as `No`, and `FIPS 202 24-round self-test: PASS`.

## Figures and tables

![Technical route](figures/technical_route.svg)

**Figure 1.** The green region is the explicitly constructed 2-round connector; the yellow band is the controlled 3-round colliding tail. Probabilities are the 38 unabsorbed third-round conditions and the exact $2^{-51}$ suffix weight under the stated trail-clustering model.

- [Results comparison](tables/results_comparison.md)
- [Technical improvements and step-by-step complexity](tables/complexity_breakdown.md)
- [Experimental validation](tables/experimental_validation.md)

## References

<a id="references"></a>

- <a id="ref-glst22"></a>**[GLST22]** J. Guo, G. Liu, L. Song, and Y. Tu. *Exploring SAT for Cryptanalysis: (Quantum) Collision Attacks against 6-Round SHA-3*. ASIACRYPT 2022, LNCS 13793, 645--674. [Paper record](https://iacr.org/cryptodb/data/paper.php?pubkey=32645); DOI [10.1007/978-3-031-22969-5_22](https://doi.org/10.1007/978-3-031-22969-5_22).
- <a id="ref-tsgwgx26"></a>**[TSGWGX26]** Y. Tu, L. Song, H. Wu, J. Guo, J. Weng, and C. Xing. *Enhancing SAT Solving to Find (Near) Collisions in 6-Round SHA-3 Variants*. IACR ePrint 2026/2107, 2026. [ePrint](https://eprint.iacr.org/2026/2107).
- <a id="ref-fips202"></a>**[FIPS202]** National Institute of Standards and Technology. *FIPS PUB 202: SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions*. 2015. [Standard](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.202.pdf).
