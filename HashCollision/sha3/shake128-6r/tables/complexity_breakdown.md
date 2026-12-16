# Technical improvements and step-by-step complexity

The attack inherits the three-round colliding tail of [[GLST22]](../abstract_6r_shake128_d256_collision_cost.md#ref-glst22) and changes the connector side. Three changes determine the attack cost: (i) trail/kernel co-design raises the 2-round connector space to $DF_{2r}=155$; (ii) four explicit connectors remove online connector rebuilding and survivorship screening; (iii) a two-level Gray-code solver with 64-way bit-sliced early abort replaces the legacy full connector reconstruction. Original bottleneck $\to$ new step $\to$ local effect: connector rebuilding $\to$ explicit stores $\to$ online Phase 2 cost about zero; cross-layer dependence $\to$ aligned $\chi_0$ subspaces $\to$ 67 of 105 third-round equations absorbed with no triple-query search; full candidate checking $\to$ 14-equation bit-sliced filter $\to$ about $1/2^{14.02}$ candidates reach a full 6-round check.

| Stage / ID | Calls or candidates | Cost per call | Time contribution | Live memory | Conditions / source |
| --- | ---: | ---: | ---: | --- | --- |
| Trail and kernel co-design (offline) | One trail | One-time research cost | Excluded from online $T$ | One stored bundle | Weights $(650,295,105,24,20,8)$, recomputed from the stored trail by the exact 5-bit $\chi$ DDT; $w_{\mathrm{col}}=51$ clustered, $52$ otherwise |
| Connector pre-alignment | $4$ connectors | $\approx 2^{23}$ 6r-equivalents each | $2^{25}$, negligible versus $2^{80}$ | Four explicit strategy records | Pre-aligned offline; no pre-screening |
| Phase 2 online rebuild | $0$ for the stored attack | $0$ | $\approx 0$ | None | Unordered-pair disjointness proved for all $2\times 2$ tags |
| Outer coset setup | $2^{68}$--$2^{70}$ outer cosets | $0.01$--$0.07$ word ops per candidate | 28.1--32.6% of wall time | 192-bit GF(2) basis and row projections | Consistency probability $0.73$--$0.83$, measured |
| Inner Gray walk, RREF, bit-sliced filter | $2^{11}$--$2^{13}$ micro-cosets per outer state; about $2^{7.5}$ candidates each | $3.27$--$3.76$ word ops per candidate (BMI2); $6.58$--$7.73$ strict RISC | 67.1--71.6% of wall time | Single-word RREF plus 14-equation tables | 64 lanes evaluated per bit-sliced batch |
| Survivor full check | $\approx 1/2^{14.02}$ of candidates | $936$ word ops (BMI2), $1136$ strict RISC | 0.27--0.34% of wall time | Two 1600-bit states | Two full 6-round Keccak-f evaluations; digest compared |
| Pooled expected-collision normalization | $4$ disjoint connectors | $\sum E[\mathrm{Coll}]=2.531$; $1.266$ without clustering | Divides total work by the expectation | None | No-cluster model adds one bit to $w_{\mathrm{col}}$ |

The linear budget is audited per connector in GF(2). Round indices $R_0$--$R_5$ denote the six Keccak-f rounds in execution order, so $R_2$ is the third round and the colliding tail is $R_3 \to R_4 \to R_5$.

$$
1600-262-949-234-67=88,\qquad 155-67=88,
$$

where $262$ is the sponge/padding rank (the 262 equations fixing the 1338-bit padded block and the zero capacity), $949$ is the rank increment of the first round ($R_0$) including $650$ value equations and $299$ independent linearization equations, $234$ is the independent rank of the second round ($R_1$) equations, and $67$ is the absorbed part of the 105 third round ($R_2$) equations. The remaining $105-67=38$ bits are probabilistic checks, not further rank reductions; they are modelled as 38 independent fair conditions, and the engine audits that model directly with a 4096-sample deep XOR test (no stuck pair, maximum 1-/2-/3-way deviation $0.02$--$0.05$, $\Pr(1,1)\in[0.203,0.291]$). Both the total $DF_{2r}=155$ and the $949$/$234$ split are certified by an independent GF(2) elimination that rebuilds the connector equations from the S-box DDT, the exact $\chi_0$ linearizations, and the Keccak linear layer, and then agrees with the connector builder and with the stored bundle value for all four connectors (rank decomposition audit `audit_rank_decomposition.py`, stored result `s1d_w1_295_rank_decomposition.json`). With the exact clustered tail weight $51$,

$$
\mathrm{Data}=38+51=2^{89},\qquad T=\log_2\frac{E[\mathrm{Work}]}{\sum_{i=0}^{3}E[\mathrm{Coll}_i]}.
$$

Here $\mathrm{Data}=2^{89}$ is the candidate-pair budget of the whole attack, not of a single connector: each connector spends 67 of its 155 dimensions on the absorbed third-round equations and supplies about $2^{88}$ candidate pairs, so the four connectors together cover the budget and yield $\sum E[\mathrm{Coll}]=2.53$ ($1.27$ without clustering). The pooled expectation is $2.46$ ($1.23$) for the 68-of-105 operating point; the independent random-start audit returns $2.55$ and $2.33$ for the two points respectively, so the margin above one collision is not sensitive to the estimator.

After substituting the measured per-candidate costs and expectations, the totals are $2^{80.92}$ (BMI2 word model), $2^{81.95}$ (strict RISC-ALU), $2^{80.34}$ (BitOp-56k with the exact early-abort factor), and $2^{84.20}$--$2^{84.53}$ in wall-clock-calibrated six-round units, all for the 67-of-105 operating point. The 68-of-105 operating point gives $2^{79.70}$ in the same BitOp-56k model and $2^{81.89}$ in the zero-early-abort word model. A legacy connector-rebuild model gives $2^{84.67}$. The clustered tail weight $51$ comes from exact enumeration of the compatible $R_3 \to R_4 \to R_5$ transitions; without that clustering the same attack gives $2^{85.20}$--$2^{85.53}$ while retaining $\sum E[\mathrm{Coll}]=1.266$.

Host peak memory was not measured. The algorithm uses no large matching lists: simultaneously live objects are the stored connector records, one GF(2) basis, and two Keccak states. The wall-clock figures extrapolate measured nanoseconds per candidate to the full search using the exhaustive $128$ sampled outer cosets and the per-connector scaling factors; they are calibrated estimates, not the runtime of a completed full collision search.

**Archive note.** The following paths refer to the original research package and are not included in this public archive.

- `data/rank_audit/s1d_w1_295_rank_decomposition.json`
- `src/verify/audit_rank_decomposition.py`
