# Table 2. Construction and computational cost

[Main report](../abstract_40r_sha256_sfs_practical_collision.md) · [Experimental data](experimental_validation.md) · [Release summary](../evidence/sha256_40step_sfs_collision_summary.md)

The times below cover one AIMind run [[AIM]](../abstract_40r_sha256_sfs_practical_collision.md#ref-aim). The 96-bit matching step accounts for **99.03%** of the three GPU stages by elapsed time.

| Stage | Work and output | Device | Elapsed time |
| --- | --- | --- | ---: |
| 0. Select a schedule | Select `SW10_SUPER #3` with equal $W_{17}$. One schedule passes selection. | CPU | Under 10 s |
| 1. Match 96 bits | The `v100` search returns 16 candidates that also satisfy the round 19 condition. | 4 L20s | 440.0 s |
| 2. Complete the core | The `v93` solver checks a batch of 32 candidates and completes the 256-bit core. | L20 | 0.302 s |
| 3. Complete the 23-round tail | The tail search reports 12 exact pairs among 12 final candidates. | 4 L20s | 4.002 s |
| 4. Check the supplied pair | The [original audit](../evidence/blind_audit_report_r40.md) checks both blocks and the common output. | CPU | Under 1 s |

## Where the time goes

The FUSE-27 Type I schedule starts with 4 equal words. The construction fixes the difference at $W_{17}$ to zero and uses a condition on $A_4$ to filter candidates for round 19. It then solves three constraints in sequence, from the least significant bit upward.

$$
C_1(W_{12}^{(1)}) \longrightarrow C_2(W_{11}^{(1)}) \longrightarrow C_3(W_{10}^{(1)}).
$$

The superscript identifies the first block. For the first constraint, the [release notes](../evidence/README_R40_CERTIFIED_COLLISION.md) describe a tree of about 30 visited nodes in place of enumeration over $2^{32}$ word values. A node and a complete candidate have different costs. The three GPU kernels keep intermediate counters on the device, avoiding a host synchronization between kernels.

## Time accounting

Let $t_s$ be CPU schedule selection and $t_v$ be CPU verification, in seconds. Adding the GPU stages as listed gives

$$
T_{\mathrm{GPU}} = 440.0 + 0.302 + 4.002 = 444.304\ \mathrm{s} \approx 7.405\ \mathrm{min}.
$$

For sequential execution, using the displayed stage times and $0 \le t_s < 10$, $0 \le t_v < 1$,

$$
T_{\mathrm{listed}} = t_s + 444.304 + t_v,\qquad
444.304\ \mathrm{s} \le T_{\mathrm{listed}} < 455.304\ \mathrm{s}.
$$

The interval covers the five listed stages. It excludes development and earlier exploration of candidate trails. Device counts describe parallelism. Multiplying wall time by four would change the unit to device-seconds for the four-device stages.

## Interpreting the measurements

- **Throughput.** The rounded rates imply about $8.26 \times 10^9 \times 440 = 3.6344 \times 10^{12}$ raw trials and $5.405 \times 10^8 \times 440 = 2.3782 \times 10^{11}$ filter passes. These are estimates from rates, separate from the 16 completed matches.
- **Cost units.** The summary also lists about $2^{37}$ GPU operations and $1.082 \times 10^{16}$ effective trials per second. It gives no conversion from either quantity to a SHA-256 compression. The operation estimate cannot be reconciled with the timing data alone.
- **Success and repetition.** The final count of 12 out of 12 refers to selected candidates in one batch. No independent-run distribution or time to the first pair is available. Dividing the batch time by 12 would give an amortized rate for this batch only.
- **Memory.** The source describes device counters and candidate buffers without sizes. Peak device allocation and peak host memory remain unknown.
