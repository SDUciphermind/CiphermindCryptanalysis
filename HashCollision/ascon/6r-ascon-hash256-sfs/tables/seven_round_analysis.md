# Supplemental 7-round analysis

The 149-trail catalog `trails_7r_master_149.json` extends the differential construction to 7 rounds. It contains unique trails modulo 64 rotations, with valid local DDT transitions and linear-layer propagation. Its raw weights range from **373 to 386**. The catalog records 98 trails with 64/64 consistent joint-linear rotations and 51 with only a subset. No complete 7-round SFS collision is supplied. Source: [[ART]](../abstract_6r_ascon_hash256_sfs_practical_collision.md#ref-art), Sections 3 and 6.

Use constants `a5 96 87 78 69 5a 4b` for NIST p[7] and `f0 e1 d2 c3 b4 a5 96` for the prefix variant. The following leading entries have the same displayed statistics under both selections.

| Catalog entry | Raw weight and local consistency | Plane-adjusted model |
| --- | --- | --- |
| `w3_b09_a04_s32_p45_s18_m58_r16` | $W=373$; joint-linear and plane-compatible rotations: 3/64 | $\bar\mu=2.25$; $W_{\mathrm{eff}}=371.8301$; $E_{64}\approx2^{-46.8301}$ |
| `w3_b09_a00_s28_p98_s19_m56_r25` | $W=375$; joint-linear and plane-compatible rotations: 64/64 | $\bar\mu=2$; $W_{\mathrm{eff}}=374$; $E_{64}=2^{-49}$ |

| Entry | Active S-boxes in rounds 0–6 | DDT weights in rounds 0–6 |
| --- | --- | --- |
| Weight 373 | 1, 5, 18, 49, 32, 11, 7 | 2, 16, 58, 155, 100, 28, 14 |
| Weight 375 | 1, 5, 19, 51, 28, 11, 7 | 2, 16, 56, 164, 95, 28, 14 |

## Adjacent-interface calculation

Let $\mu_{i,j}$ be the exact local plane multiplier at adjacent interface $i$ in rotation $j$, including zero for a contradictory interface. The model first multiplies the six interface factors within a rotation, then averages over rotations:

$$
\bar\mu=\frac1{64}\sum_{j=0}^{63}\prod_{i=0}^{5}\mu_{i,j},
\qquad W_{\mathrm{eff}}=W-\log_2\bar\mu,
\qquad E_{64}=64\cdot2^{319-W_{\mathrm{eff}}}.
$$

For the weight-373 entry, the product is 48 on 3 rotations and zero on the other 61, giving $\bar\mu=3\cdot48/64=2.25$. Multiplying the separately averaged interface factors would instead give $1.5\cdot1.6875=2.53125$ and is incorrect. The dataset's older rank-only field `W_eff=367` is not the plane-adjusted value used here.

The local plane enumeration is exact for each interface. Treating its product as a full 7-round probability remains a model assumption because the interfaces share state constraints. Summing the catalog's plane-model yields gives

$$
\sum_t E_{64,t}=1.80489304058\times10^{-14}\approx2^{-45.6551}.
$$

This sum is a modeled yield over the listed trail spaces, not a complete collision witness or a bound on every 7-round attack.

## Local experiments and structural scope

The GPU local test enumerates approximately $13.77\times10^9$ candidate pairs in 0.24 s, with 7 survivors of the residual $R_3$–$R_6$ checks against 7.55 predicted. This evaluates a local solver stage. The report's $2^{74.42}$ p[7]-equivalent forecast is retained as an uncalibrated full-attack projection: a per-trail runtime/yield schedule and fresh-pool policy would be needed to reproduce that complete-cost estimate.

For one fixed $A_5$ with the stated $u=1$ pinch, the supplied suffix enumerator `r5_r6_rigidity_proof_7r.py` checks all 1,024 reachable $B_5$ choices. Exactly 1 reaches a rate-only output after round 6, with combined weight 28 and cluster gain 1. This is an exact result for that fixed boundary; the script does not enumerate all $2^{25}-1$ possible boundaries or all claimed pinch families.

The accompanying barrier script prints algebraic-degree recurrences and several cost bounds. A recurrence of the form $d_{i+1}\leq2d_i$ gives an upper bound on degree, not a certificate that the bound is attained. These outputs therefore do not establish a universal 7-round practicality barrier. The result presented here is the concrete catalog, its local consistency checks, and its explicitly defined probability model.

**Archive note.** The following paths refer to the original research package and are not included in this public archive.

- `code/algebra/r5_r6_rigidity_proof_7r.py`
- `data/trails_7r_master_149.json`
