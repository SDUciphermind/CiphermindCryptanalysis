# Experimental results

All complete witnesses use a common chosen 320-bit state, a 64-bit rate, NIST padding, and the full 256-bit output. Distinct searched state pairs are counted separately from alternate message representations. Measurements and parameters are given in [[ART]](../abstract_6r_ascon_hash256_sfs_practical_collision.md#ref-art), Sections 3–6.

## Complete collisions and implementation benchmarks

| Experiment | Workload / hardware | Result |
| --- | --- | --- |
| Baseline v4.1 collision searches | NIST and prefix-constant runs | NIST 1, NIST 2, and Prefix 1 |
| v6.5 live collision batch | 105 remaining trails, effective weights 331–333; RTX 5080 + L20 | NIST 3, NIST 4, and NIST 5 in 480.49 s |
| v6.5 empirical mean | Aggregate calibration $106.94\times10^9$ p[6]/s | 160.16 s and $2^{43.96}$ p[6]-equivalents per captured collision |
| v6.5 representative benchmark | Effective-weight-329 trail; 1 RTX 5080 | 10.982 s per trail; model-normalized cost $2^{43.15}$ p[6]-equivalents |
| Alternate short messages | NIST 2 and NIST 4, truncated to 15 bytes before padding | 2 padded blocks; no additional search success |
| Complete reference verification | 6 state-pair witnesses, 8 message representations; ANF and LUT S-box implementations | All stored digests and intermediate states agree; both reduced and 12-round squeezing collide |

The representative benchmark is normalized by a modeled yield of $1/16$ per trail and an assumed equivalent supply of trails. The actual catalog has 4 such trails. The measured 3-collision batch comes from a different trail range; its sample mean is kept separate from the benchmark estimate.

## Local survival and algebraic checks

| Check | Sample / configuration | Observation and scope |
| --- | --- | --- |
| v4.1 local survivor census | Approximately $21.49\times10^{12}$ candidates | 320,963 survivors versus 320,256.1 predicted; residual local checks before the final backward prefix |
| Exact weight-2 output filter | All 20 weight-2 S-box transitions, all 32 possible output values | Affine hull plus two-plane filter gives exact membership in every case |
| 29-equation reduced-system test | Selected sampled systems, all 64 rotation right-hand sides | 228/228 surviving reconstructed states match full 320-bit elimination and satisfy fixed $R_2$, $R_3$, and 82 kept $R_4$ equations |
| 30-equation bitmask-tree test | 2,048 Stage-2b leaves, 131,072 rotation systems; $d_4=10$ | 958 states after the selected $R_4$ constraints; 54 after exact $R_2$ filtering; all 54 satisfy full $R_2$, $R_3$, and 83 kept $R_4$ equations |
| 6-round catalog | 222 unique trails modulo 64 rotations | DDT and linear-layer propagation checks pass |
| 7-round catalog | 149 unique trails modulo 64 rotations | DDT and linear-layer propagation checks pass; top 2 trails also have full 64-rotation joint-linear and adjacent-plane censuses |
| 7-round GPU local test | $13.77\times10^9$ pairs in 0.24 s on 1 GPU | 7 residual $R_3$–$R_6$ survivors versus 7.55 predicted; 0 reported overflows |

For the baseline local census,

$$
\rho=\frac{320963}{320256.1}=1.0022073.
$$

The approximate $\pm0.0035$ interval follows from $1.96\sqrt{320963}/320256.1$ under a Poisson count model. For the 7-round sample, $7/7.55\approx0.927$ is a local survivor ratio based on only 7 observations. Neither ratio measures the complete collision-arrival distribution.

The 30-equation Python test uses a different parameter split from the 29-equation v6.5 performance point. It establishes bitmask correctness on its enumerated systems, not a complete execution trace of the measured GPU run. It observed 0 or 1 remaining variable after Stage 2a, despite the script's abbreviated “k_mid=0” label.

## Reproduction

From the presentation directory, run:

```bash
python3 verification/verify_collisions.py
```

To regenerate the derived traces and digest summary:

```bash
python3 verification/verify_collisions.py --json verification/verification_summary.json
```

The broader input checks are available through `verify_all.py`, the exact output-filter test `verify_r2_or_filter.py`, and the bitmask-tree test `verify_v62_bitmask_tree.py`. The supplied GPU source is `ascon_v62_bitmask_cuda.cu`, called v6.5 in the report. CPU model, full GPU build and launch logs, the 105-trail launch order, and peak device allocation are not specified in the package.

**Archive note.** The following paths refer to the original research package and are not included in this public archive.

- `code/algebra/verify_r2_or_filter.py`
- `code/algebra/verify_v62_bitmask_tree.py`
- `code/gpu_solver/ascon_v62_bitmask_cuda.cu`
- `verify/verify_all.py`
