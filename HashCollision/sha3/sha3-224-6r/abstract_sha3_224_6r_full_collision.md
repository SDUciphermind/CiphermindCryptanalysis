# Classical Single-Block Collision Attacks on 6-Round SHA3-224 Below $2^{96.81}$

<!-- Abstract: 100-200 English words -->

## Abstract

<!-- abstract:start -->
We present classical single-block collision attacks on 6-round NIST FIPS 202 SHA3-224 ($r_{\mathrm{rate}}=1152$, $c=448$, $d=224$, $IV=0^{448}$, 143-byte `0x86`-padded inputs). Within the internal-differential framework of Zhang, Hou, and Liu [[ZHL24]](#ref-zhl24) at CRYPTO 2024, we surpass our prior Period-32 baseline ($2^{107.36}$ bitwise-operation work; $2^{108.57}$ single-core CPU work) and an unpublished single-block benchmark ($2^{96.81}$ at $39.35\%$ success; $2^{97.31}$ and $2^{86.31}$ entries at $63.21\%$ success). Expected nominal cost drops from $2^{96.81}$ to $2^{86.23}$ ($-10.58$ bits) at $39.35\%$ success, while zero-early-abort hashing at $63.21\%$ success requires $2^{86.73}$ 6-round evaluations and $2^{82.73}$ 48-byte table entries ($2^{88.31}$ bytes, $-3.58$ bits). Including all connector steps at $63.21\%$ success, total work is $2^{94.09}$ ($-2.72$ bits below $2^{96.81}$) under the 56,064-bit-operation model of Guo, Liu, Song, and Tu [[GLST22]](#ref-glst22) at ASIACRYPT 2022, and $2^{96.57}$ ($-0.24$ bits) on one CPU core.

A 6-bit pure-$B_1$ split reduces eight round-2 equations to degree at most two for 64-way Gray-code fast exhaustive search of Bouillaguet et al. [[BCCC+10]](#ref-bccc10) (CHES 2010), absorbing all $k_3=19$ conditions without Keccak calls, while unextracted lane $x=4$ yields a $1.93\times$ ($-0.47$-bit) cross-bucket gain. Across $75{,}048$ subspaces, our solver produced $49{,}617$ verified 143-byte round-3 messages ($3{,}100$ reaching round 4), matching $2^{-19}$ and $2^{-4}$.
<!-- abstract:end -->

## Results overview

All entries below analyze classical single-block full 224-bit collisions on 6-round SHA3-224 [[FIPS202]](#ref-fips202) ($n=1600$-bit state, $r_{\mathrm{rate}}=1152$, $c=448$, standard zero capacity initial value $IV=0^{448}$, round constants $RC_0,\dots,RC_5$, domain suffix `01` and `pad10*1`). One work unit equals one 6-round `Keccak-f[1600]` evaluation; flat-table storage counts 48-byte aligned `(digest_224, seed_128)` records. Earlier 5-round practical collisions of Guo et al. [[GLL+20]](#ref-gll20) (*J. Cryptol.* 2020), 5-round 2-block internal differentials of [[ZHL24]](#ref-zhl24), and 6-round quantum attacks of [[GLST22]](#ref-glst22) ($2^{193}$ classically) address distinct round counts or settings (see [tables/results_comparison.md](tables/results_comparison.md)).

| Result / format | Total work | Flat-table storage | Empirical verification |
| --- | ---: | ---: | --- |
| Generic classical birthday ($39.35\%$ / $63.21\%$ success) | $2^{112.00}$ / $2^{112.50}$ | $2^{112.00}$ / $2^{112.50}$ entries | Standard reference |
| Prior Period-32 baseline ($k_2{=}146, k_3{=}19, k_4{=}4, d_5{=}24$, $63.21\%$) | $2^{107.36}$ (Model A) / $2^{108.57}$ (Model B) | $2^{83.20}$ entries ($2^{88.79}\text{ B}$) | $358$ live $\alpha_3$-hits, $31$ $\alpha_4$-hits |
| Unpublished benchmark ($k_2{=}99, k_3{=}7, k_4{=}4, k_5{=}26, s{=}2^{145.61}$) | $2^{96.81}$ ($39.35\%$) / $2^{97.31}$ ($63.21\%$) | $2^{85.81}$ / $2^{86.31}$ entries | Theoretical ledger |
| This work, nominal SOTA-0 ($k_5{=}26$ unprojected, $39.35\%$) | **$2^{87.70}$** ($-9.10\text{b}$ vs. $2^{96.81}$) | **$2^{83.70}$** entries | Exact $2^{24}$ $m_{\mathrm{AE}}=141.40$ |
| This work, `[ZHL24]`-exact ($d_5{=}24$, cross-bucket, $39.35\%$) | **$2^{86.23}$** ($-10.58\text{b}$ vs. $2^{96.81}$) | **$2^{82.23}$** entries ($2^{87.81}\text{ B}$) | $160/160$ rank + $2^{24}$ exact |
| This work, Model C strict zero-early-abort ($63.21\%$) | **$2^{86.73}$** ($-10.08\text{b}$ vs. $2^{96.81}$) | **$2^{82.73}$** entries ($2^{88.31}\text{ B}$) | $49{,}617$ live $\alpha_3$-hits ($0$ FP) |
| This work, all-step Model A [[GLST22]](#ref-glst22) ($63.21\%$ / $39.35\%$) | **$2^{94.09}$** / **$2^{93.59}$** ($-2.72\text{b}$ / $-3.22\text{b}$) | **$2^{82.73}$** / **$2^{82.23}$** entries | $163.31$ bit-op evals / $\alpha_3$-hit |
| This work, all-step 1-core CPU Model B ($63.21\%$ / $39.35\%$) | **$2^{96.57}$** / **$2^{96.07}$** ($-0.24\text{b}$ / $-0.74\text{b}$) | **$2^{82.73}$** / **$2^{82.23}$** entries | $915.35$ 1-core evals / $\alpha_3$-hit |

## Stage-by-stage complexity summary

For $63.21\%$ collision success ($N_5 = \sqrt{2 \cdot 2^{24} \cdot 2^{141.402707} / 1.928246} = 2^{82.7278}$, $N_{\alpha_3} = 2^4 N_5 = 2^{86.7278}$; conservative $\mathrm{wt}\le 7$ cross-bucket bound shifts exponents by $+0.0102$ bits, keeping all five models strictly below $2^{96.81}$):

| Stage | Executions ($N_i$) | Unit cost ($c_i$, 6r-evals) | Time ($\log_2(N_i c_i)$) | Live memory | Verified condition |
| --- | --- | --- | --- | --- | --- |
| Offline algebraic bundle ($T_{\mathrm{pre}}$) | $1$ | $2^{21.28}$ ($\approx 2.0\text{ s}$) | $2^{21.28}$ | $< 16\text{ MiB}$ | Reusable `s=148` symbolic tables |
| All-19-$R_2$ symbolic connector (`v6.0`) | $2^{86.73}$ $\alpha_3$-hits ($2^{87.73}$ subspaces) | $163.31$ (A) / $915.35$ (B) | $2^{94.08}$ (A) / $2^{96.57}$ (B) | $\le 64\text{ MiB}$ | $k_{3,\mathrm{rem}}=0$; disjoint pool $2^{102.61}$ |
| Forward 6-round `Keccak-f[1600]` | $2^{86.73}$ 143B messages | $1.00$ | $2^{86.73}$ (Model C) | $O(1)$ | Zero early-abort; $p_3 = 2^{-4}$ |
| Flat-table insert & cross-bucket match | $2^{82.73}$ $\alpha_4$-messages | $0.0365$ (A) / $2.00$ (B) | $2^{77.95}$ (A) / $2^{83.73}$ (B) | $2^{82.73}$ entries ($2^{88.31}\text{ B}$) | $\Gamma_{\mathrm{cross}}=1.9282\times$ ($-0.4736\text{b}$) |
| Final collision check ($T_{\mathrm{verify}}$) | $\approx 1$ digest match | $16.0$ ($2^{4.00}$) | $2^{4.00}$ | Negligible | Seed bijection $\implies M \ne M'$ |

$$
\log_2 T = \log_2\!\left(T_{\mathrm{pre}} + N_{\alpha_3} c_{\mathrm{conn}} + N_{\alpha_3} + N_5 c_{\mathrm{table}} + T_{\mathrm{verify}}\right) = 94.09\text{ (Model A)},\quad 96.57\text{ (Model B)}.
$$

## A representative verified 143-byte connector witness

Because the birthday stage requires $2^{82.73}$ table entries, we display one representative unpadded 143-byte (`bitlen = 1144`) single-block message $M$ from the $3{,}100$ live $\alpha_0 \to \alpha_4$ witnesses generated by our connector under standard FIPS 202 little-endian lane packing, round constants $RC_0,\dots,RC_5$, padding byte $143 = \texttt{0x86}$, and zero capacity $IV = 0^{448}$ in the $n=1600$-bit state ($S_0[18..24] = 0$). Under Period-32 internal-differential symmetry $\Delta_{32}(S) = S_{\mathrm{lo}} \oplus S_{\mathrm{hi}}$, $M$ satisfies $\Delta_{32}(A_r) = \alpha_r$ across rounds $r \in \{0,1,2,3,4\}$ and maps into the 24-dimensional bucket subspace $\mathcal{B}_5|_{y=0}$.

**Unpadded single-block message M (143 bytes, 1144 bits)**

```text
d844da761ac58c4e 4f5466e90c944200 77cf7a5fed24081d e90c9633db08e21b
94061ae56d03f2c5 c6e3a63ddb6bffd8 0b9acc2fcabae09d e54506be6e1a6485
9d1b02139d1b020c c16802ba68a32acc a7a90b82a2e11353 5599b194c4b89029
876440c8d42ec2eb 34e4422929f51236 1ac00247ebc48bb9 f9389abde4738bb4
d45492fd93f4b34b d1fa2e84d0912f
```

**6-round SHA3-224 digest (28 bytes, 224 bits)**

```text
95eeaf5e49cefeae f298168ec8b8179e 99e950930d61589f 7437f479
```

Whitespace only separates hexadecimal groups.

[Standalone verifier](verify/verify_witness.py) · [Machine-readable witness](data/representative_witness.json)

```python
# Inline Python 3 standard-library verification snippet (zero external dependencies)
RC6 = (1, 0x8082, 0x800000000000808A, 0x8000000080008000, 0x808B, 0x80000001)
RHO = (0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI  = tuple(y + 5 * ((2 * x + 3 * y) % 5) for y in range(5) for x in range(5))
rol = lambda v, s: ((v << s) | (v >> (64 - s))) & ((1 << 64) - 1) if s else v

msg = bytes.fromhex(
    "d844da761ac58c4e4f5466e90c94420077cf7a5fed24081de90c9633db08e21b"
    "94061ae56d03f2c5c6e3a63ddb6bffd80b9acc2fcabae09de54506be6e1a6485"
    "9d1b02139d1b020cc16802ba68a32acca7a90b82a2e113535599b194c4b89029"
    "876440c8d42ec2eb34e4422929f512361ac00247ebc48bb9f9389abde4738bb4"
    "d45492fd93f4b34bd1fa2e84d0912f"
)
raw = msg + b"\x86" + b"\x00" * 56  # 143B || 0x86 (01 + pad10*1) || 0^448 capacity IV
st = [int.from_bytes(raw[8 * i : 8 * i + 8], "little") for i in range(25)]
for rc in RC6:
    c = [st[x] ^ st[x+5] ^ st[x+10] ^ st[x+15] ^ st[x+20] for x in range(5)]
    d = [c[(x-1)%5] ^ rol(c[(x+1)%5], 1) for x in range(5)]
    b = [0] * 25
    for i in range(25): b[PI[i]] = rol(st[i] ^ d[i % 5], RHO[i])
    st = [b[5*y+x] ^ ((~b[5*y+(x+1)%5] & ((1<<64)-1)) & b[5*y+(x+2)%5]) for y in range(5) for x in range(5)]
    st[0] ^= rc
dig = b"".join(st[i].to_bytes(8, "little") for i in range(3)) + (st[3] & 0xFFFFFFFF).to_bytes(4, "little")
assert dig.hex() == "95eeaf5e49cefeaef298168ec8b8179e99e950930d61589f7437f479"
print("Verified 6-round SHA3-224 witness digest:", dig.hex())
```

Run full round-by-round differential and Markdown block verification via:

```bash
python verify/verify_witness.py --markdown abstract_sha3_224_6r_full_collision.md
```

## Attack schematics and supporting tables

![6-round SHA3-224 attack overview](figures/fig1_sha3_224_6r_attack_overview.png)

**Figure 1.** Overview of the 6-round single-block SHA3-224 internal-differential collision attack (`[ZHL24]` framework). Green denotes the 3-round zero-Keccak symbolic connector ($R_0$–$R_2$, absorbing all $k_3=19$ round-2 conditions from 143-byte `0x86`-padded inputs with gray zero capacity $IV=0^{448}$), yellow denotes the round-3 transition ($p_3=2^{-4}$) and round-4 expansion onto the 24-dimensional zero-bias bucket space $\mathcal{B}_5|_{y=0}$, and blue denotes the round-5 flat-table cross-bucket match onto $\Delta H = 0^{224}$. ([TikZ](figures/fig1_sha3_224_6r_attack_overview.tex) · [PDF](figures/fig1_sha3_224_6r_attack_overview.pdf) · [SVG](figures/fig1_sha3_224_6r_attack_overview.svg))

![Connector algebra and cross-bucket geometry](figures/fig2_connector_and_cross_bucket_geometry.png)

**Figure 2.** (a) Algebraic connector pipeline combining `Pure-R1-Support` ($s=148$), $P_{0,\perp}$-null anchor selection ($d_0=17$), $w=5$ Rank-1 Schur-Woodbury updates ($D=18$), a 6-bit pure-$B_1$ split collapsing 8 round-2 equations to degree $\le 2$, and 64-way Gray-code FES [[BCCC+10]](#ref-bccc10). (b) Asymmetric $3.5$-lane ($4\text{b}+3\text{b}$) SHA3-224 squeezing in plane $y=0$, where unextracted lane $x=4$ permits cross-bucket digest collisions ($\Delta_1 \ne \Delta_2$, $\Gamma_{\mathrm{cross}}=1.9282\times$). ([TikZ](figures/fig2_connector_and_cross_bucket_geometry.tex) · [PDF](figures/fig2_connector_and_cross_bucket_geometry.pdf) · [SVG](figures/fig2_connector_and_cross_bucket_geometry.svg))

- [Complete five-model results comparison and GPU roof-line note](tables/results_comparison.md)
- [Technical improvements and stage-by-stage complexity breakdown](tables/complexity_breakdown.md)
- [Experimental validation and single-core CPU per-anchor calibration](tables/experimental_validation.md)

## References

- <a id="ref-bccc10"></a>**[BCCC+10]** C. Bouillaguet, H.-C. Chen, C.-M. Cheng, T. Chou, R. Niederhagen, A. Shamir, and B.-Y. Yang. *Fast Exhaustive Search for Polynomial Systems in $\mathbb{F}_2$*. CHES 2010, LNCS 6225, pp. 203–218, 2010. [DOI](https://doi.org/10.1007/978-3-642-15031-9_14).
- <a id="ref-fips202"></a>**[FIPS202]** National Institute of Standards and Technology. *SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions*. Federal Information Processing Standards Publication 202 (FIPS 202), August 2015. [DOI](https://doi.org/10.6028/NIST.FIPS.202).
- <a id="ref-gll20"></a>**[GLL+20]** J. Guo, G. Liao, G. Liu, M. Liu, K. Qiao, and L. Song. *Practical Collision Attacks against Round-Reduced SHA-3*. Journal of Cryptology, 33(1), pp. 228–270, 2020 (Cryptology ePrint Archive, Report 2019/147). [DOI](https://doi.org/10.1007/s00145-019-09313-3) · [ePrint 2019/147](https://eprint.iacr.org/2019/147).
- <a id="ref-glst22"></a>**[GLST22]** J. Guo, G. Liu, L. Song, and Y. Tu. *Exploring SAT for Cryptanalysis: (Quantum) Collision Attacks against 6-Round SHA-3*. ASIACRYPT 2022, LNCS 13793, pp. 645–674, 2022 (Cryptology ePrint Archive, Report 2022/184). [DOI](https://doi.org/10.1007/978-3-031-22969-5_22) · [ePrint 2022/184](https://eprint.iacr.org/2022/184).
- <a id="ref-zhl24"></a>**[ZHL24]** Z. Zhang, C. Hou, and M. Liu. *Probabilistic Linearization: Internal Differential Collisions in up to 6 Rounds of SHA-3*. CRYPTO 2024, LNCS 14927, 2024 (Cryptology ePrint Archive, Report 2024/1136). [ePrint 2024/1136](https://eprint.iacr.org/2024/1136).
