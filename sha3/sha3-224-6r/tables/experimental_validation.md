# Experimental Validation and Hardware Calibration

## 1. Theory-to-Experiment Correspondence by Evidence Tier

| Tested step and scope | Evidence tier | Theoretical prediction | Observed result | Trials / sample size | Error / z-score |
| --- | --- | --- | --- | --- | --- |
| **6-bit pure-$B_1$ split degree collapse** (`[0, 10, 11, 12, 7, 16^17, 3, 4]`) | Exact algebraic + numerical cube check | 3rd-order derivatives vanish ($\deg \le 2$) | $32 / 32$ cubes sum to $0^8$ | $32$ random 3-cubes across split fibers | $0$ failures |
| **Symbolic $R_2$ equivalence vs. standalone 6r SHA3-224** | Exact implementation check | `f_sym(x) == 0` iff $\Delta_{32}(A_3) = \alpha_3$ | $112 / 112$ exact matches | $112$ random subspace points | $0$ false positives / negatives |
| **Subspace pairwise disjointness** ($d_0=17, w=5, D=18$) | Algebraic coset proof + empirical check | $0$ pairwise overlaps | $256$ distinct cosets ($0$ overlaps) | $256$ subspaces across $4$ anchors | Exact ($148/148$ syndromes) |
| **Round-2 pass rate** ($\alpha_2 \to \alpha_3$, single-core CPU `v6.0`) | Local stage experiment | $p_2 = 2^{-19}$ ($37{,}523.5$ hits) | $37{,}387$ oracle-verified 143B hits | $75{,}048$ subspaces ($19{,}673{,}120{,}768$ $\alpha_2$-pts) | $z = -0.7047$ ($0$ FP) |
| **Round-2 pass rate** ($\alpha_2 \to \alpha_3$, GPU `v5.0` kernel) | Local stage experiment | $p_2 = 2^{-19}$ ($12{,}333.1$ hits) | $12{,}230$ oracle-verified 143B hits | $561{,}436$ subspaces ($6{,}466{,}082{,}816$ $\alpha_2$-pts) | $z = -0.9281$ ($0$ FP) |
| **Round-3 pass rate** ($\alpha_3 \to \alpha_4$, CPU `v6.0` + GPU `v5.0`) | Local stage experiment | $p_3 = 2^{-4} = 0.062500$ | $2{,}341 / 37{,}387 = 0.062615$ (CPU); $759 / 12{,}230 = 0.062061$ (GPU) | $49{,}617$ live 143B $\alpha_3$-messages ($3{,}100$ $\alpha_4$-hits) | $z = +0.0921$ (CPU) |
| **Round-4/5 bucket membership & $-\log_2 P_0(\Delta)$** | Exact $2^{24}$ enumeration + live check | $\Delta \in \mathcal{B}_5|_{y=0}$, $m_{\mathrm{GE}} = 142.2316$ | $64 / 64$ in $\mathcal{B}_5|_{y=0}$; mean $-\log_2 P_0 = 142.2828$ | All $16{,}777{,}216$ buckets + $64$ exported live $\alpha_4$-witnesses | Consistent |
| **Reduced 3-slice (`21b`) live cross-bucket collisions** | Scaled collision experiment | $62.77$ same-bucket + $1{,}378.97$ cross-bucket = $1{,}441.74$ total | $76$ same-bucket + $1{,}383$ cross-bucket = $1{,}459$ total | $30{,}000$ live oracle states on slices `{27, 29, 18}` | $+1.20\%$ vs. expectation |

## 2. Contention-Free Single-Core CPU `v6.0` Per-Anchor Calibration

Measured on an Intel Core i7-12700 workstation pinned to `OMP_NUM_THREADS=1` (`OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`). Same-core vectorized `uint64` 6-round `Keccak-f[1600]` throughput: $1{,}272{,}006.5\text{ evals/s}$ (independent zero-import AOS/SOA benchmarks on the same core: $1{,}233{,}923.1\text{ evals/s}$ and $1{,}346{,}143.8\text{ evals/s}$). Every emitted message was verified directly on the 6-round FIPS 202 SHA3-224 reference implementation (`0` false positives).

| Anchor ID | Outer $d_0$ | Inner $w$ | Subspace $D$ | Subspaces solved | $\alpha_2$ points ($N \cdot 2^{18}$) | Verified $\alpha_3$ / $\alpha_4$ hits | All-in 1-core time ($\text{ms}$) | Model A evals / $\alpha_3$-hit | 1-Core CPU Model B evals / $\alpha_3$-hit | Implied $63.21\%$ Model B total |
| :---: | :---: | :---: | :---: | ---: | ---: | :---: | ---: | ---: | ---: | :---: |
| `0` | $17$ | $5$ | $18$ | $14{,}382$ | $3{,}769{,}892{,}864$ | $7{,}324$ / $469$ | $5{,}287.99$ | $159.45$ | $918.40$ | $2^{96.573}$ |
| `1` | $17$ | $5$ | $18$ | $20{,}480$ | $5{,}368{,}709{,}120$ | $10{,}191$ / $648$ | $7{,}120.77$ | $163.73$ | $888.79$ | $2^{96.526}$ |
| `2` | $17$ | $5$ | $18$ | $20{,}480$ | $5{,}368{,}709{,}120$ | $10{,}064$ / $619$ | $7{,}420.53$ | $165.23$ | $937.89$ | $2^{96.603}$ |
| `3` | $17$ | $5$ | $18$ | $19{,}706$ | $5{,}165{,}809{,}664$ | $9{,}808$ / $605$ | $7{,}074.82$ | $163.81$ | $917.54$ | $2^{96.572}$ |
| **Total / Aggregate** | **$17$** | **$5$** | **$18$** | **$75{,}048$** | **$19{,}673{,}120{,}768$** | **$37{,}387$ / $2{,}341$** | **$26{,}904.11$** | **$163.31$** | **$915.35$** *(Core: $852.79$)* | **$2^{96.568} < 2^{96.81}$** |

## 3. Standalone Witness Reproduction

Run the zero-dependency Python standard-library verifier from the release root:

```bash
python verify/verify_witness.py --markdown abstract_sha3_224_6r_full_collision.md
```
