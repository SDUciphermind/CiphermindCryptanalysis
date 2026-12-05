# Technical Verification Report: Classical Single-Block Collisions on 6-Round NIST FIPS 202 SHA3-224 Below $2^{96.81}$

> **Verification Verdict**: **`PASS`** (`0` discrepancies across all 8 verification gates)
> **Standalone Verifier**: [`verify/verify_all.py`](verify/verify_all.py) (plus [`verify/verify_witness.py`](verify/verify_witness.py))
> **Reference Oracle**: [`oracle/sha3_224_6r_oracle.py`](oracle/sha3_224_6r_oracle.py) (`SHA-256: 0892c3cff7322466760f21d8ab4a88cca0fa5cd52cb9c3198dcc2a63d11cff6f`, [`oracle/ORACLE_SHA256.txt`](oracle/ORACLE_SHA256.txt))

---

## 1. Executive Summary

Using an independent zero-dependency verification suite importing **only** Python standard library modules and `numpy`, we rebuilt NIST FIPS 202 `Keccak-f[1600]` and `SHA3-224` directly from the official LFSR round-constant and $(\rho, \pi)$ recurrences and verified the **Fused All-19 Round-2 Algebraic Connector (`v6.0`)** on the Period-32 internal differential characteristic **`Char 44`** ([`data/p32_k0_p8_143B.json`](data/p32_k0_p8_143B.json), single-block `143`-byte messages, `bitlen = 1144`, padding byte `143 == 0x86`, standard all-zero capacity IV).

By absorbing **all `146` Round-1 equations and all `19` Round-2 equations algebraically** ($L_2 = 0$, $k_{3,\text{rem}} = 0$) via corank-inflated $P_{0,\perp}$-null outer anchors ($K_{101}$, $d_0 = 17$), rank-1 Schur-complement inner sweeps ($w_{\text{inner}} = 5 \implies D = 18$), a **universal 6-bit pure-$B_1$ linear split** collapsing 8 Round-2 equations to exact algebraic degree $\le 2$ across 64 `uint64`-sliced $\mathbb{F}_2^{12}$ cosets, 79-point quadratic ANF interpolation, and 4096-step $O(1)$ Bouillaguet Gray-code fast exhaustive search (FES), the attack **strictly surpasses the $2^{96.81}$ benchmark across all five classical complexity models**:

- **Model 1 — Nominal `[ZHL24]` Eq. (7) (`k5 = 26`, no $\sqrt{2}$, same-bucket)**: **$2^{87.70}$** (**$-9.11$ bits** below $2^{96.81}$; projected $d_5 = 24$: **$2^{86.70}$**, **$-10.11$ bits**)
- **Model 2 — `[ZHL24]` Exact Cross-Bucket (no $\sqrt{2}$, $39.35\%$ success)**: **$2^{86.23}$** (**$-10.58$ bits** below $2^{96.81}$)
- **Model 3 — Model C Strict Zero-EA Forward-Only ($63.21\%$ success, $+\frac{1}{2}$ bit)**: **$2^{86.73}$** (**$-10.08$ bits** below $2^{96.81}$)
- **Model 4 — All-Step Model A `[GLST22]` Bitwise-Op ($63.21\%$ success, all connector + search + forward ops charged)**: **$2^{94.09}$** (**$-2.72$ bits** below $2^{96.81}$; strict all-boolean-gate `XOR+AND+OR+NOT` upper bound: **$2^{94.63}$**, **$-2.18$ bits** below $2^{96.81}$)
- **Model 5 — All-Step Same-1-Core CPU Model B Wall-Clock (`OMP_NUM_THREADS=1`, $63.21\%$ success, all CPU search + setup + Schur + ANF + FES + Stage-2 + forward phases charged)**: **$2^{96.57}$** (**$-0.24$ bits** below $2^{96.81}$)
- **Memory ($63.21\%$ collision hash table)**: **$2^{82.73}$** 224-bit digest/seed entries (**$-3.58$ bits** below the $2^{86.31}$ $63.21\%$ benchmark memory / $-3.08$ bits below $2^{85.81}$ no-$\sqrt{2}$ memory)

---

## 2. Strict FIPS 202 Specification & Baseline Separation

All three classical single-block zero-IV 6-round SHA3-224 full-collision ($d = 224$, $k = 0$) results are strictly separated below (see also [`tables/results_comparison.md`](tables/results_comparison.md)):

| Parameter / Complexity Metric | Prior Period-32 Baseline | Unpublished SOTA Benchmark | **This Work (`Char 44` + `v6.0` All-19 R2 Connector)** | Margin vs. $2^{96.81}$ |
| :--- | :---: | :---: | :---: | :---: |
| **FIPS 202 Compliance** | `r=1152, c=448, d=224`, Zero IV, `143B` (`0x86`) | `r=1152, c=448, d=224`, Zero IV, Single-Block | **`r=1152, c=448, d=224`, Zero IV, `143B` (`0x86`)** | Exact match |
| **Trail Weights $(k_1, k_2, k_3, k_4, k_5)$** | $(276, 146, 19, 4, 26)$, $d_5=24$ | $(\text{N/A}, 99, 7, 4, 26)$ | **$(276, 146, 19, 4, 26)$, $d_5 = 24$** | Distinct trail |
| **Unabsorbed $(L_2, k_{3,\text{rem}})$** | $L_2 \in \{0,1,2\}$, $k_{3,\text{rem}} = 19$ | $L_2 = 0$, $k_{3,\text{rem}} = 7$ | **$L_2 = 0,\; k_{3,\text{rem}} = 0$ (`19/19` R2 absorbed)** | $-7$ fwd filter bits |
| **Tail Collision Subset $\log_2(s)$ ($m_{\mathrm{AE}}$)** | $141.40$ | $145.61$ | **$141.402707$** (exact $2^{24}$ enum) + **$-0.4755\text{b}$** cross-bucket | $-3.58\text{b}$ tail bday |
| **Model 1: `[ZHL24]` Eq. (7) (`k5=26`, no $\sqrt{2}$)** | $2^{106.70}$ (`d5=24`: $2^{105.70}$) | **$2^{96.81}$** (`96.805`) | **$2^{87.701}$** (`d5=24`: **$2^{86.701}$**) | **$-9.11\text{b}$** (`-10.11b`) |
| **Model 2: `[ZHL24]` Exact Cross (no $\sqrt{2}$)** | — | $2^{96.81}$ | **$2^{86.226}$** (conservative: $2^{86.228}$) | **$-10.58\text{b}$** |
| **Model 3: Model C Zero-EA Fwd ($63.21\%$)** | $2^{106.20}$ | $2^{97.31}$ | **$2^{86.726}$** (conservative: $2^{86.728}$) | **$-10.08\text{b}$** |
| **Model 4: All-Step Model A `[GLST22]` ($63.21\%$)** | $2^{107.36}$ | Not reported | **$2^{94.086}$** (`StrictAllGate`: **$2^{94.629}$**; no-$\sqrt{2}$: **$2^{93.586}$**) | **$-2.72\text{b}$** (`-2.18b`) |
| **Model 5: All-Step Same-1-Core CPU Model B ($63.21\%$)** | $2^{108.57}$ | Not reported | **$2^{96.566}$** (conservative: $2^{96.568}$) | **$-0.24\text{b}$** |
| **Memory ($63.21\%$ Birthday Table)** | $2^{83.20}$ | $2^{86.31}$ ($2^{85.81}$ no-$\sqrt{2}$) | **$2^{82.726}$** (conservative: $2^{82.728}$) | **$-14.08\text{b}$** vs $2^{96.81}$ |

---

## 3. Gate-by-Gate Standalone Verification Results

### Gate 1 — Isolation, FIPS 202 KATs & Oracle Integrity (`PASS`)
- **Zero-Dependency Self-Audit**: Static AST inspection and runtime `sys.modules` verification inside [`verify/verify_all.py`](verify/verify_all.py) confirm zero imports outside Python stdlib and `numpy`.
- **Standalone FIPS 202 Implementation**: `RC[0..23]` and `RHO[0..24]` are derived directly from the official NIST FIPS 202 Sec. 3.2 recurrences. All `18/18` 24-round KAT vectors (`0..576` bytes, covering single-block `142B, 143B` and multi-block `144B, 145B, 288B` boundaries) match `hashlib.sha3_224` bit-for-bit.
- **Locked Oracle Check**: [`oracle/sha3_224_6r_oracle.py`](oracle/sha3_224_6r_oracle.py) matches [`oracle/ORACLE_SHA256.txt`](oracle/ORACLE_SHA256.txt) (`0892c3cff7322466760f21d8ab4a88cca0fa5cd52cb9c3198dcc2a63d11cff6f`) and passes isolated subprocess `selftest`.

### Gate 2 & 3 — Trail `Char 44` & All 192 Live `143B` `0x86` Zero-IV Witnesses (`PASS`)
- **Trail Propagation**: Verified zero input capacity internal difference (`a0[18..24] == 0`), exact linear-layer relations $\beta_r = \lambda_{32}(\alpha_r)$ for $r \in \{0..4\}$, and exact 5-bit $\chi$ DDT weights $(k_1, k_2, k_3, k_4, k_5) = (276, 146, 19, 4, 26)$ across $(96, 61, 7, 2, 13)$ active S-boxes.
- **Round-0 Exact Solution Space $E_0$**: Rebuilding the $800 \times 568$ Round-0 internal-differential system directly from standalone `Keccak-f[1600]` round 0 proves exact GF(2) rank **`269`**, leaving exact affine solution dimension **`568 - 269 = 299`** (`raw_df_after_E0 = 299`).
- **Live Witness Audit (`192/192` + `20/20` Pareto + Representative Witness)**:
  - Audited all `20` `a2` witnesses in [`data/p32_k0_p8_143B.json`](data/p32_k0_p8_143B.json), the representative witness in [`data/representative_witness.json`](data/representative_witness.json) and [`abstract_sha3_224_6r_full_collision.md`](abstract_sha3_224_6r_full_collision.md), and all **`192` live `143B` witnesses** in [`data/char44_143B_live_a3_a4_witnesses.json`](data/char44_143B_live_a3_a4_witnesses.json) (`128` in `a3_witnesses` + `64` in `a4_witnesses`; `182` unique messages and `182` unique 6-round digests across their union, as `10/128` of the exported `a3` sample naturally hit `a4` at empirical rate $7.81\% \approx 2^{-4} = 6.25\%$).
  - Every witness has exact length `143` bytes (`bitlen = 1144`), legal FIPS 202 single-block padding byte `143 == 0x86`, identically zero capacity lanes `18..24 == 0`, exact round-by-round Period-32 internal differences $\alpha_0 \to \alpha_1 \to \alpha_2 \to \alpha_3$ (`192/192`) and $\alpha_4 \to \mathcal{A}_5$ (`64/64` in `a4_witnesses`), and bit-exact 224-bit 6-round SHA3-224 digest.

### Gate 4 — Exact `160/160` GF(2) Conditional Uniformity Theorem (`PASS`)
- Because 5-bit $\chi : \mathbb{F}_2^5 \to \mathbb{F}_2^5$ is a bijection and $\beta_4$ has **`147` inactive slice-pairs** ($\beta_4[y, z] = 0$), varying the $147 \times 5 = 735$ symmetric input bits on those 147 inactive S-boxes preserves $\alpha_5 = \Delta_{32}(A^{(5)})$ (and hence preserves every Round-5 bucket $\delta \in \mathcal{B}_5|_{y=0}$) identically.
- Constructing the exact $160 \times 735$ GF(2) linear matrix mapping those $735$ inactive $\hat{A}^{(5)}$ output bits through $\lambda_{32}$ onto $\hat{B}^{(5)}|_{y=0} \in \mathbb{F}_2^{160}$ proves **exact full row rank `160 / 160`**, guaranteeing zero-bias uniformity of $\hat{B}^{(5)}|_{y=0}$ conditioned on every bucket $\delta \in \mathcal{B}_5|_{y=0}$ (empirically corroborated by bit-mean `0.50361` across the 64 unique live `a4` witnesses).

### Gate 5 — Exhaustive $2^{24}$ `m_AE` & Exact $2^{48}$ Cross-Bucket Collision Gain (`PASS`)
- **Asymmetric `(0x0F, 0x07)` Slice-Pair Law**: Exhaustive evaluation over $32 \times 32 = 1024$ pairs confirms exact $\delta \leftrightarrow \delta \oplus 1$ invariance and the 5 exact collision tiers $\{64, 48, 40, 36, 32\} / 1024$.
- **Exact $2^{24}$ Enumeration**: Projecting the 26-dimensional Round-4 output space $\mathcal{A}_5$ through $\lambda_{32}|_{y=0}$ yields exact projected dimension **$d_5 = 24$** ($16,777,216$ buckets). Exhaustive enumeration over all $2^{24}$ buckets yields:
  $$m_{\text{AE}} = 141.402707 \text{ bits}, \qquad m_{\text{GE}} = 142.231583 \text{ bits}, \qquad -\log_2 P_{\text{same}} = 165.402707 \text{ bits}.$$
- **Exact $2^{48}$ Cross-Bucket Tensor Contraction**: Because all 24 projected basis vectors of $\mathcal{B}_5|_{y=0}$ touch only 2–3 slices each, 4-state variable elimination (`max treewidth = 5`, verified to `0.0` relative error against $2^{16}$ brute force on 8 basis vectors) evaluates the **exact $2^{48}$ double sum** across all $(\delta, \delta') \in \mathcal{B}_5|_{y=0}^2$ in `2 ms`:
  $$-\log_2 P_{\text{total}} = 164.451770 \text{ bits} \implies \text{bday}_{\text{no-}\sqrt{2}} = \mathbf{82.225885}\text{ bits}, \quad \text{bday}_{63.2\%} = \mathbf{82.725885}\text{ bits},$$
  proving an exact cross-bucket birthday gain of **`-0.475469` bits** and confirming the conservative `-0.4736` bits (`82.228` / `82.728`) bound.

### Gate 6 & 7 — Symbolic Bundle, Universal 6-Bit `B_1` Split & Disjoint `K101` Pool (`PASS`)
- **Exact Affine Bijection & Disjointness**: Verified $\langle \text{frozen\_vecs}, \text{basis\_pre} \rangle = 0$ ($148 \times 151$), $\langle \text{frozen\_vecs}, d_{\text{shifts}} \rangle = I_{148}$ ($148 \times 148$), and $\text{rank}([d_{\text{shifts}}; \text{basis\_pre}]) = 299 = \dim E_0$ in [`data/char44_all19_r2_algebraic_bundle.npz`](data/char44_all19_r2_algebraic_bundle.npz). Thus $\langle \text{frozen\_vecs}, v(c, x) \oplus v_{\text{wit}} \rangle = c$ holds identically for all $(c, x) \in \mathbb{F}_2^{148} \times \mathbb{F}_2^{151}$, algebraically guaranteeing **zero overlap** between any distinct coset labels $c \neq c'$ (numerically verified on `256` independent subspaces $\to 256$ distinct syndromes, `1024/1024` distinct states).
- **Symbolic Exactness vs. Standalone `Keccak-f[1600]`**: Across 32 unrestricted random $(c, x)$ pairs and 32 R1-consistent $(c, x)$ pairs, `M(c)x = b(c)`, `B1[504]`, `A2[218]`, and all 19 Round-2 polynomials `f[0..18]` match standalone `Keccak-f[1600]` bit-for-bit (`0` discrepancies).
- **Universal $2^{148}$-Coset Degree-2 Collapse Theorem**: Solving the $22,499 \times 146$ GF(2) system $[M_0^T; dM_0^T; \dots; dM_{147}^T] w_p = [B1\_l_0[p]; B1\_dl[:, p]]$ proves **universally for all $2^{148}$ cosets $c$** that `B1[182, 265, 267, 401, 104]` lie in $\text{rowspace}(M(c))$ (hence are constant in $x$ on $M(c)x = b(c)$). Consequently, across the 8 FES equations `{0, 3, 4, 6, 7, 10, 11, 12}`, the **only** non-constant multipliers of quadratic `B_1` bits are the **5 purely affine (`W == 0`) `B_1` bits `[13, 16, 158, 252, 258]`**. Splitting $\mathbb{F}_2^{18}$ on 6 independent linear forms spanning those 5 bits partitions $\mathbb{F}_2^{18}$ into $2^6 = 64$ `uint64`-packed $\mathbb{F}_2^{12}$ cosets on which all 8 equations have **exact Mobius ANF degree $\le 2$** (`max_deg == 2`, `0` cubic/quartic terms). Standalone 79-point `uint64` ANF + 4096-step Bouillaguet FES + Stage-2 matches $2^{18}$ brute force with **`0` false positives and `0` false negatives** (`4/4` subspaces, `100%` `a3`-verified on standalone `Keccak-f[1600]`).
- **`P0_bot`-Null `K101` Supply**: Because $\text{rank}(M_0) = 139$ ($\dim L_0 = 7$) and $\text{rank}(L_0 \, dM_{\text{out}}) = 6$ on $\mathbb{F}_2^{107}$, the `101`-dimensional subspace $K_{101} = \ker(L_0 \, dM_{\text{out}})$ yields $d_0 \ge 17$ at empirical rate `33.5%` (`335/1000`), and self-consistent $d_0 = 17$ anchors (`4 / 12,288 ≈ 2^{-11.585}`) each yield $> 20,480$ consistent $w_{\text{inner}} = 5, D = 18$ subspaces, providing **`2^{102.74}` disjoint $\alpha_3$ hits** vs. $2^{86.73}$ needed (**`+16.01` bits = $> 65,000\times$ surplus**).

### Gate 8 — Honest All-Step 5-Model Complexity & Calibration Audit (`PASS`)
- **Statistical & Anti-DCE Integrity**: Audited the 4-anchor, `75,048`-subspace (`19,673,120,768` $\alpha_2$ points) single-core calibration (`OMP_NUM_THREADS=1`, [`data/calibration_receipt.json`](data/calibration_receipt.json)): `37,387` oracle-verified $\alpha_3$ hits ($z = -0.7047$ vs. $2^{-19}$) with `37,387` distinct 6-round digests (`0` false positives) and `2,341` oracle-verified $\alpha_4$ hits ($z = +0.0921$ vs. $2^{-4}$).
- **Model A All-Step Audit**: Charging all search (`1,706.9` `word64` ops/hit), setup, Schur, 79-point ANF, 4096-step FES, and Stage-2 operations against `56,064` bit-ops (`876` `word64` ops) per 6-round `Keccak-f[1600]` gives `163.31` evals/$\alpha_3$ hit $\implies T_{\text{Model A}} = 2^{86.7259} \times (1 + 163.31) = \mathbf{2^{94.086}}$ (`2^94.088` conservative). Even adding a strict upper bound of `4096 * 8 = 32,768` boolean mask `OR/NOT` ops per subspace (`+75.09` evals/hit $\to 238.40$ evals/hit) yields **$2^{94.629}$**, still **$2.18$ bits below $2^{96.81}$**.
- **Model B Same-1-Core CPU All-Step Audit**: Charging all 1-core CPU wall-clock phases (`search_ms = 1673.27` + `setup_ms = 165.65` + `schur_ms = 1737.56` + `solve_ms = 23327.63` = `26.904 s` for `37,387` $\alpha_3$ hits = `1,389.64` hits/s) against peak L2-cached 1-core NumPy 6-round `Keccak-f[1600]` throughput (`1,272,006.5` evals/s) gives `915.35` evals/$\alpha_3$ hit $\implies T_{\text{Model B, 1-core CPU}} = 2^{86.7259} \times (1 + 915.35) = \mathbf{2^{96.566} < 2^{96.81}}$ (`-0.244` bits margin; core-only excluding one-time anchor search: $2^{96.466}$). *(Secondary hardware diagnostic note: the older unported GPU `v5.0` kernel at $d_0 = 12..15$ measured $2^{102.77}$ against register-resident GPU Keccak `4.08e9/s` and is recorded in [`tables/results_comparison.md`](tables/results_comparison.md).)*

---

## 4. Reproducibility

Run the standalone verification suite from the root of this archive:

```bash
python verify/verify_all.py
```

And verify the representative 143-byte witness with Python standard library only:

```bash
python verify/verify_witness.py --markdown abstract_sha3_224_6r_full_collision.md
```
