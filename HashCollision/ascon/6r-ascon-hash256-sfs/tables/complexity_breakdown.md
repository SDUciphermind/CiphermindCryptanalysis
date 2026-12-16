# Complexity breakdown

Let $W=\sum_{i=0}^{5}w_i$ be the sum of S-box DDT weights. For a fixed nonzero input difference, identifying $X$ and $X\oplus\Delta X$ leaves $2^{319}$ unordered state pairs. Let $\mu$ be the adjacent-plane multiplier used by the trail model and $W_{\mathrm{eff}}=W-\log_2\mu$. Over 64 rotations, the predicted trail yield is

$$
E_t=64\cdot2^{319-W_{\mathrm{eff}}}=2^{325-W_{\mathrm{eff}}}.
$$

This model combines exact local plane counts with residual transition assumptions. It does not turn local interface consistency into an exact full-trail probability. For the benchmark class $W_{\mathrm{eff}}=329$, it gives $E_t=1/16$.

## Representative solver accounting

The v6.5 performance point uses 29 selected inactive-column equations and leaves $d_4=11$ residual $R_4$ bits. The early $R_2$ filter imposes the four remaining weight-2 output-membership conditions before state reconstruction. Under the residual model, each reconstructed unordered state pair succeeds with probability

$$
q\approx2^{-(w_0+w_1+w_5+d_4)}=2^{-(2+16+8+11)}=2^{-37}.
$$

| Stage | Representative work or size | Role in the accounting |
| --- | --- | --- |
| Trail preprocessing | Less than 10 min on a multicore CPU | Construct the principal 220-trail pool; the full dataset adds 2 trails |
| Stage 1 and Stage 1.5 | About $2^{23}$ first-stage systems per trail; shared elimination of 320-bit equations | Impose selected affine planes, remove the pair symmetry, and reduce to at most 10 internal variables |
| Stage 2a | About $2^{30}$ small eliminations per trail | Typically a $9\times9$ system with 64 right-hand sides; 0 or 1 remaining variable in the tested setting |
| Stage 2b | 64-bit mask intersections and exact $R_2$ membership filtering | No Gaussian elimination in this stage; reject leaves before reconstructing the full state |
| State reconstruction and outer checks | Modeled $2^{33}$ pairs for an effective-weight-329 trail | Expected yield $2^{33}q=1/16$ |
| Normalization to unit expected yield | 16 equivalent trails | Modeled $2^{37}$ reconstructed pairs and about $2^{34}$ Stage-2a eliminations |
| Final collision check | Constant work per surviving state pair | Verify capacity equality, second-block cancellation, padding, and all 256 digest bits |

The baseline counts approximately $2^{44}$ candidates per expected collision before its remaining $R_2$ checks. The new $2^{37}$ count is after the early $R_2$ filter. The 7-bit reduction combines 3 fewer residual $R_4$ bits and 4 conditions moved before reconstruction. It is a candidate-count reduction, not a 128-fold reduction in all executed work.

For a weight-2 transition, write the exact output set as two disjoint affine planes. Inside their common affine hull, let $e_a,e_b,e_c$ be the 64-bit masks of three linear-form errors. The filter is

$$
\mathrm{pass}_{64}=(\neg e_a\land\neg e_b)\lor(e_a\land\neg e_c).
$$

This expression checks the plane union exactly. The factor $2^{-4}$ for four columns is a distributional assumption about candidates entering the filter; exhaustive truth-table membership alone does not prove that pass rate for arbitrary candidate distributions.

## Calibrated online costs

Let $R_G$ denote raw p[6] throughput on device set $G$, and let $t_G$ be elapsed solver time. The calibration is $C_G=t_G R_G$ p[6]-equivalents. This is a hardware-normalized time measure, not a count of executed permutation calls.

| Run / normalization | Time and calibration | Online p[6]-equivalents |
| --- | --- | --- |
| v4.1 baseline benchmark | Approximately $150$ s, $R_G=288.22\times10^9$ p[6]/s across 4 GPUs | $4.3233\times10^{13}\approx2^{45.30}$ |
| v6.5, effective-weight-329 benchmark | $10.982$ s per trail; normalize by $16$; RTX 5080 at $55.51\times10^9$ p[6]/s | $9.75377312\times10^{12}\approx2^{43.15}$ |
| v6.5, observed 3-collision batch | $480.49/3$ s; RTX 5080 + L20 at $106.94\times10^9$ p[6]/s | $1.7127866867\times10^{13}\approx2^{43.96}$ per captured collision |

The benchmark improvement is

$$
\frac{150\,(288.22\times10^9)}{10.982\cdot16\,(55.51\times10^9)}\approx4.43,
\qquad \log_2(4.43)\approx2.15.
$$

The v6.5 benchmark normalization gives 175.712 s on 1 RTX 5080. The baseline time uses 4 GPUs; their wall-clock numbers are not a single-device speed comparison. The actual batch mean, based on only 3 captured collisions, is an empirical average rather than a precisely estimated expected stopping time.

## Finite-pool yield and total cost

The full catalog has modeled yield $\Lambda=2.38623046875$. Under a Poisson approximation, its success probability is $1-e^{-\Lambda}\approx90.8024\%$. The 4 benchmark-class trails contribute only $0.25$ to this total. Repeating a complete deterministic sweep of the same state spaces does not create fresh independent trials.

For an actual scheduled set $\mathcal S$ of trails, the total cost is

$$
T_{\mathrm{total}}(\mathcal S)=T_{\mathrm{pre}}+T_{\mathrm{setup}}+
\sum_{t\in\mathcal S}\bigl(T_{1,t}+T_{1.5,t}+T_{2a,t}+T_{2b,t}+T_{\mathrm{check},t}\bigr)
+T_{\mathrm{final}}.
$$

A full expected first-collision cost additionally needs the per-trail runtime/yield schedule, stopping rule, and a policy for an unsuccessful exhausted pool. The $2^{43.15}$ benchmark is the unit-yield normalization of one representative class. Preprocessing is specified in CPU minutes; the report's $2^{36}$ p[6]-equivalent allowance has no supplied CPU calibration and is therefore not added as a measured quantity.

## Conditional frontier and memory

A separate high-activity point with $s_3=60$ and raw weight 336 has a measured per-trail time of 0.40 ms. Normalizing by 2,048 equivalent trails gives $0.8192$ s and $2^{35.40}$ online p[6]-equivalents on the RTX 5080. This requires an adequate supply of such trails; the reported sparse basins have modeled yields around $10^{-4}$–$10^{-3}$ each. Trail discovery and replenishment are additional costs. This point is not the complexity assigned to the captured 6-round collisions.

The report gives less than 50 MB of host storage and 80 GPU registers per thread. It does not give a complete allocation breakdown, host peak RSS, or peak GPU memory. These quantities are retained in their stated units rather than summarized as constant or negligible total memory.

Source: [[ART]](../abstract_6r_ascon_hash256_sfs_practical_collision.md#ref-art), Sections 3–5. See also the [finite-pool table](cluster_summary.md) and [experimental validation](experimental_validation.md).
