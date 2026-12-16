# F4 Matrix Bounds and Their MQ Cryptanalytic Application

## Target and principal result

The uov-Ip public system contains 45 equations in 119 variables over $\mathbb F_{256}$. Conditional on regular highest parts, an almost-revlex initial ideal, the square prefix profiles and a compatible recorded homogeneous run, learning plus affine replay costs an estimated $2^{128.96}$ field operations at $\omega=2.81$. The Lean formalization places the model exponent in $(128.964,128.965)$.

The uniform conversion of 136 gate equivalents per field operation gives $2^{136.05}$, 6.95 bits below the $2^{143}$-gate security target. The peak coefficient storage is $2^{93.25}$ bits.

## Why the matrix estimate changes

The Thomae--Wolf reduction starts from the 45 public quadrics in 119 variables. An affine slice eliminates one equation and yields a reduced system of 44 equations in 44 variables, without outer enumeration. We apply homogeneous learning and affine replay to this square system.

An ambient Macaulay matrix includes every monomial at the relevant degree. Symbolic preprocessing in F4 reaches only monomials appearing in selected rows and introduced reducers. We use a standard divisor of each selected least common multiple to constrain those supports. Lefschetz reflection bounds the columns for generic square quadrics in characteristic zero without assuming Moreno--Socias.

Under an almost-revlex staircase, prefix constraints turn the support problem into monomial-path reachability. Every permitted reducer step preserves these constraints. A single-round pivot argument supplies a lower bound with the same exponential growth rate. Row counting includes selected pairs, reducers and zero reductions. The resulting matrix-phase cost is $O^*(2^{\omega m})$ under the structural assumptions, compared with $O^*(2^{(\omega+\log_2(27/16))m})$ on the broader generic characteristic-zero locus.

For affine inputs, the highest homogeneous parts supply a trace. Learning pays for finding useful rows, and replay uses the recorded information together with lower-degree reducers. Both stages include input-matrix work. Replay can have a wider matrix yet fewer target rows, explaining why its arithmetic and storage costs are smaller than learning's.

## Finite-field assumptions and probability

For a fixed oil subspace, independently uniform UOV quadrics restricted to a transverse slice chosen from the first equation have independent uniform remaining affine equations, conditional on the slice and first equation. This distribution statement connects the UOV core to the finite-field experiments.

The square finite-field model requires regularity, almost-revlex leading ideal and all square prefix profiles. A degree-wise random-pivot model estimates their joint probability, conditional on transversality, as

$$
\widehat p_m(q)=\left(\prod_{j=1}^{m}(1-q^{-j})\right)(1-q^{-1})^{m-1}.
$$

At $(m,q)=(44,256)$ the model predicts a joint structural probability of about 84.18%. All 4,096 full-parameter reduction trials produced transverse slices. The 1,024-system experiments per dimension tested the square hypotheses at dimensions 3 through 10.

## Comparable costs

Direct affine F4 and the learning/replay route use the same square-core accounting, so their rounded costs give a 4.50-bit arithmetic improvement and a 3.32-bit coefficient-storage improvement. The two-stage field cost sums learning and replay. Sequential execution gives peak storage equal to the larger batch peak.

The main application tables convert both F4 and HybridF5 with $2(\log_2 q)^2+\log_2 q$ gate equivalents per field operation. The circuit-specific estimate instead prices aggregate dense work and Schur work at a multiplier cost and sparse updates at a multiply-add cost. This circuit-specific accounting gives $2^{134.81}$ gates for the two-stage matrix work. The uniform conversion gives $2^{136.05}$ gate equivalents, 9.95 exponent bits below the direct PWXL estimate of $2^{146}$ RAM-model gates. Both uniform estimates use the factor 136; see the [cost comparison](tables/complexity_breakdown.md).

The independently optimized HybridF5 example in the appendix uses CE bit operations and gives 170.90 at five guesses. The main matched comparison gives 171.99 gate equivalents. Different accounting and optimization conventions explain why these columns are kept separate. Likewise, the main tables use round-three MQOM parameters, whereas a separate appendix table uses MQOM v2.1.

## Experiments and formal proofs

Across 48 msolve systems, all 248 critical-pair rounds stayed within both column bounds. The three planted 11-variable affine examples over $\mathbb F_{17}$ returned the same reduced grevlex basis for direct F4 and replay. Median operation counts were approximately $2^{34.77}$ and $2^{31.92}$, with a ratio of 7.19 between the median counts.

The column, pair-count and trace-cost results are formalized in Lean declarations including `width_all`, `roundColumns_subset_reachable`, `quadratic_priced_trace`, `squareModel44_log_bounds` and `quadratic_trace_price_128965`. The formalization derives the matrix bounds from the stated structural hypotheses.

## Verification

`src/recompute_summary.py` parses the included manuscript table sources and recomputes sums, conversions, ratios, the structural-probability model and the change-of-order exponent. `verify/verify_all.py` checks those records against the packaged data, rounding intervals, table coverage, document links and file hashes. These checks cover source consistency and the arithmetic used in the presentation.

The [complexity table](tables/complexity_breakdown.md) gives the stage costs, gate conversions and change-of-order estimate. Further details appear in the [full paper](sources/paper/main.pdf), [application section](sources/paper/07_applications.tex), [cost appendix](sources/paper/app_cost_and_data.tex), [experimental appendix](sources/paper/app_experiments.tex) and [Lean appendix](sources/paper/app_lean.tex).
