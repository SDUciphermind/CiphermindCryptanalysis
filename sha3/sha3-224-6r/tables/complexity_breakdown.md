# Technical Improvements and Stage-by-Stage Complexity Breakdown

## 1. Bottleneck-to-Improvement Summary

1. **Round-2 $k_3=19$ probabilistic bottleneck $\to$ Zero-Keccak symbolic absorption (`v6.0`)**:
   - *Prior bottleneck*: Solving only rounds 0–1 ($k_1=276, k_2=146$) left all $k_3=19$ round-2 conditions unabsorbed, multiplying forward hashing by $2^{19}$.
   - *New step*: Freezing $s=148$ linear functionals (`Pure-R1-Support`, leaving $q_{R_1}=0$ quadratic terms in round 1 and $q_{A_1}=13$ quadratic pairs in $\hat{A}_1$), restricting outer anchors to the $101/107$-dimensional $P_{0,\perp}$-null kernel ($d_0=17$, $w=5$ Rank-1 Schur-Woodbury flips $\to D=18$ subspaces), eliminating degree-1 $f_6$, and splitting 6 pure-affine $B_1$ coordinates (`B1_W = 0`) collapses 8 round-2 equations (`[0, 10, 11, 12, 7, 16^17, 3, 4]`) to exact algebraic degree $\le 2$ for 64-way Gray-code fast exhaustive search [[BCCC+10]](../abstract_sha3_224_6r_full_collision.md#ref-bccc10), followed by 4-bit G-LUT filtering of the remaining 10 equations.
   - *Net gain*: Reduces unabsorbed round-2 conditions from $k_3=19$ to $k_{3,\mathrm{rem}}=0$ ($L_2=0$) at an amortized cost of $163.31$ (Model A) or $915.35$ (single-core CPU Model B) 6-round evaluations per emitted $\alpha_3$-conforming message, cutting total work by $13.28$ bits (Model A) and $12.01$ bits (Model B) relative to the prior Period-32 baseline.
2. **Per-bucket collision counting $\to$ Flat-table cross-bucket digest matching**:
   - *Prior bottleneck*: Standard internal-differential accounting [[ZHL24]](../abstract_sha3_224_6r_full_collision.md#ref-zhl24) counts collisions only within identical internal-difference buckets $\Delta_1 = \Delta_2 \in \mathcal{B}_5|_{y=0}$.
   - *New step*: Because SHA3-224 squeezes 4 bits ($x \in \{0..3\}$) in slices $z \in [0,31]$ and 3 bits ($x \in \{0..2\}$) in slices $z+32 \in [32,63]$, lane $x=4$ (and lane $x=3$ on $z \ge 32$) never enters the 224-bit digest. Storing `(digest_224, seed_128)` in a single flat table captures genuine 224-bit collisions across distinct buckets $\Delta_1 \ne \Delta_2$, multiplying total collision probability by $\Gamma_{\mathrm{cross}} = 1.928246\times$.
   - *Net gain*: Reduces both expected time and table size by $-\frac{1}{2}\log_2(1.928246) = -0.4736$ bits (strict $\mathrm{wt}\le 7$ deterministic lower bound: $-0.4634$ bits) with zero extra hashing.

## 2. Stage-by-Stage Complexity Table ($63.21\%$ Collision Success, All-Shell Cross-Bucket)

Counts below correspond to achieving one full 224-bit collision with probability $P_{\mathrm{succ}} = 1 - e^{-1} \approx 63.21\%$ ($N_5 = 2^{82.7278}$, $N_{\alpha_3} = 2^4 N_5 = 2^{86.7278}$). One work unit equals one 6-round `Keccak-f[1600]` evaluation ($56{,}064$ bit operations in Model A; $1 / 1{,}272{,}006.5\text{ s} = 786.16\text{ ns}$ on the calibrated single CPU core in Model B).

| Stage / ID | Calls or candidates ($N_i$) | Cost per call ($c_i$) | Time contribution ($\log_2(N_i c_i)$) | Simultaneous live memory | Conditions / verification |
| --- | --- | --- | --- | --- | --- |
| **S0. Offline algebraic bundle** ($T_{\mathrm{pre}}$) | $1$ (reusable across runs) | $2^{21.28}$ ($\approx 2.0\text{ s}$ 1-core) | $2^{21.28}$ | $< 16\text{ MiB}$ (`345 KB` `.npz`) | Builds `s=148` $\ker(E_0)$ basis, $P_{0,\perp}$ nullspace, symbolic $R_2$ tables |
| **S1. $P_{0,\perp}$-null anchor + Schur** | $2^{87.73}$ $D{=}18$ subspaces ($2^{69.73}$ anchors) | $25.73$ (A) / $121.66$ (B) per $\alpha_3$-hit | $2^{91.41}$ (A) / $2^{93.65}$ (B) | $\le 64\text{ MiB}$ working RAM | $101/107$ outer kernel ($d_0=17$), $w=5$ Rank-1 Woodbury updates |
| **S2. $f_6{=}0$ + 6b split + 8-eq Gray FES** | $2^{87.73}$ subspaces ($2^{105.73}$ $\alpha_2$-pts) | $96.84$ (A) / $500.50$ (B) per $\alpha_3$-hit | $2^{93.33}$ (A) / $2^{95.69}$ (B) | Reuses $\le 64\text{ MiB}$ buffer | Collapses 8 $R_2$ eqs to $\deg \le 2$ ($32/32$ cube tests = 0 failures) |
| **S3. 4-bit G-LUT Pass 1 + Pass 2** | $\approx 2^{96.73}$ FES roots $\to 2^{86.73}$ $\alpha_3$-hits | $40.74$ (A) / $293.19$ (B) per $\alpha_3$-hit | $2^{92.08}$ (A) / $2^{94.92}$ (B) | Reuses $\le 64\text{ MiB}$ buffer | Exact $2^{-19}$ $R_2$ filter ($37{,}387$ hits / $1.97\times 10^{10}$ pts, $z=-0.70$) |
| *Subtotal S1–S3 (Connector)* | $N_{\alpha_3} = 2^{86.7278}$ emitted $\alpha_3$-hits | $163.31$ (A) / $915.35$ (B) | $2^{94.08}$ (A) / $2^{96.57}$ (B) | $\le 64\text{ MiB}$ | Zero Keccak calls inside connector; disjoint pool $2^{102.61} \gg 2^{86.73}$ |
| **S4. Forward 6-round hashing** | $N_{\alpha_3} = 2^{86.7278}$ 143B messages | $1.00$ full 6r evaluation | $2^{86.73}$ (Model C) | Streaming ($O(1)$) | Strict zero-early-abort; $p_3 = \Pr[\Delta_{32}(A_4)=\alpha_4] = 2^{-4}$ ($z=+0.09$) |
| **S5. Flat-table insert & match** | $N_5 = 2^{82.7278}$ $\alpha_4$-messages | $0.0365$ (A) / $2.00$ (B) | $2^{77.95}$ (A) / $2^{83.73}$ (B) | **$2^{82.73}$ entries ($2^{88.31}\text{ B}$)** | 48-byte records `(digest_224, seed_128)`; $\Gamma_{\mathrm{cross}}=1.9282\times$ |
| **S6. Final pair verification** ($T_{\mathrm{verify}}$) | $\approx 1$ colliding digest pair | $16.0$ ($2^{4.00}$) evals | $2^{4.00}$ | Negligible | Reconstructs $M, M'$ from distinct 128b seeds ($M \ne M'$) and checks $H_6(M)=H_6(M')$ |

## 3. Exact Unsimplified Complexity Equations

1. **Birthday table size and required $\alpha_3$-conforming messages**:
   Exhaustive evaluation over all $2^{24} = 16{,}777{,}216$ buckets $\Delta \in \mathcal{B}_5|_{y=0}$ (proven zero-bias uniform via $\operatorname{rank}_{\mathbb{F}_2}(M_{\mathrm{inact}}) = 160/160$) gives $m_{\mathrm{AE}} = -\log_2 \mathbb{E}_{\Delta}[P_0(\Delta)] = 141.40270656$. With cross-bucket multiplier $\Gamma_{\mathrm{cross}} = 1.928246$ ($\Delta b_{\mathrm{cross}} = -0.4736$ bits), achieving collision probability $P_{\mathrm{succ}} = 1 - e^{-1} \approx 63.21\%$ requires

$$
N_5 = \sqrt{\frac{2 \cdot 2^{d_5} \cdot 2^{m_{\mathrm{AE}}}}{\Gamma_{\mathrm{cross}}}} = 2^{\frac{24 + 141.402707}{2} + 0.50 - 0.473600} = 2^{82.727753}, \qquad N_{\alpha_3} = 2^{k_4} N_5 = 16 N_5 = 2^{86.727753}.
$$

   Under the $1 - e^{-1/2} \approx 39.35\%$ convention of [[ZHL24]](../abstract_sha3_224_6r_full_collision.md#ref-zhl24) Eq. (7) (omitting the $\sqrt{2}$ factor), $N_5^{(39.3\%)} = 2^{82.227753}$ and $N_{\alpha_3}^{(39.3\%)} = 2^{86.227753}$.

2. **Explicit stage-sum and per-attempt early-stop equivalence**:
   Summing all stages without dropping subdominant terms gives

$$
T = T_{\mathrm{pre}} + N_{\alpha_3} c_{\mathrm{conn}} + N_{\alpha_3} \cdot 1 + N_5 c_{\mathrm{table}} + T_{\mathrm{verify}},
$$

   yielding $\log_2 T^{(A)} = \log_2(2^{21.28} + 2^{86.7278}\cdot 163.31 + 2^{86.7278} + 2^{82.7278}\cdot 0.03653 + 16) = 94.0881 \approx 2^{94.09}$ in Model A ($2^{93.59}$ at $39.35\%$) and $\log_2 T^{(B)} = \log_2(2^{21.28} + 2^{86.7278}\cdot 915.3503 + 2^{86.7278} + 2^{82.7278}\cdot 2.0 + 16) = 96.5677 \approx 2^{96.57}$ in single-core CPU Model B ($2^{96.07}$ at $39.35\%$). Equivalently, viewing each of the $N_{\alpha_2} = 2^{19} N_{\alpha_3} = 2^{105.7278}$ candidates inside $D=18$ subspaces as an attempt with stage arrival probabilities $(a_{\mathrm{conn}}, a_{\mathrm{fwd}}, a_{\mathrm{tbl}}) = (1, 2^{-19}, 2^{-23})$, the per-attempt expected cost $C_{\mathrm{try}} = 2^{-19} c_{\mathrm{conn}} + 2^{-19} + 2^{-23} c_{\mathrm{table}}$ satisfies $T_{\mathrm{pre}} + C_{\mathrm{try}} N_{\alpha_2} + T_{\mathrm{verify}} = T$ identically (verified numerically to $< 10^{-12}$ bits).

3. **Simultaneous peak memory**:
   At any instant $t$, the solver holds one batch of connector workspace ($\le 2^{26}\text{ B} = 64\text{ MiB}$) alongside the flat collision table of $N_5$ 48-byte records (`28 B` 224-bit digest + `16 B` aligned subspace/point seed + `4 B` metadata):

$$
M_{\mathrm{peak}} = \max_t \sum_{L \in \mathcal{L}(t)} \operatorname{bytes}(L) = 2^{26} + 48 \cdot 2^{82.727753} = 2^{88.3127}\text{ bytes}\quad (2^{82.73}\text{ entries}).
$$

4. **Subspace disjointness and pool supply**:
   Biorthogonality of the 148 frozen linear functionals (`frozen_vecs @ d_shifts^T = I_148` and `frozen_vecs @ basis_pre^T = 0` over $\mathbb{F}_2$) guarantees that distinct `(c_out, flip_idx, tx_pt)` seeds map injectively to distinct 143-byte messages ($0/256$ subspace overlaps). The verified $d_0 \ge 17, w=5, D=18$ configuration supplies $2^{102.61}$ strictly disjoint $\alpha_3$-conforming messages, exceeding $N_{\alpha_3} = 2^{86.73}$ by $2^{15.88}\times$.
