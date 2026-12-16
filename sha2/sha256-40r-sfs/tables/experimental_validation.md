# Table 3. Experimental validation

[Main report](../abstract_40r_sha256_sfs_practical_collision.md) · [Cost breakdown](complexity_breakdown.md) · [Round data](trail_comparison.md)

## Run on NVIDIA L20 GPUs

AIMind's [run summary](../evidence/sha256_40step_sfs_collision_summary.md) gives the following measurements. The release includes the data needed to check one final pair. Repeating the search would also require the schedule builder, GPU programs, seeds and run logs.

| Component | Parameter or sample | Observed result |
| --- | --- | --- |
| Schedule | FUSE-27 Type I, `SW10_SUPER #3`, $L=4$ | Equal $W_{17}$, target `T19 = 0xfa950959` |
| Round 19 prefilter | 8.26 billion raw trials/s | 540.5 million passes/s. Schedule estimate 6.548% |
| Partial matches | `v100`, three kernels on 4 NVIDIA L20 GPUs | 23,667 matches per minute through the first two constraints |
| 96-bit matches | 440.0 s, full cascade and round 19 check | 16 candidates |
| Core completion | `v93`, 6 stages, batch of 32 candidates | One 256-bit core in 0.302 s |
| Tail search | 23 rounds, 274.74 billion pairs/s on 4 L20s | 12 of 12 final candidates passed in 4.002 s |
| Independent audit | 1 supplied pair, receipt 2 | [Pass](../evidence/blind_audit_report_r40.md) |

The ratio of the rounded prefilter rates is about 6.544%, close to the 6.548% schedule estimate. The source reports 16 matches and a later batch of 32 candidates without a one-to-one mapping. The counts describe different stages.

## Direct checks on the supplied pair

| Check | Result |
| --- | --- |
| Input | 1 common 256-bit chaining value and 2 different 512-bit blocks |
| Block comparison | Words 0 to 3 agree. Words 4 to 15 differ. |
| Message schedule | 26 of the 40 expanded words agree, including all 14 words in rounds 26 to 39. |
| Working state | The two states differ after every round from 4 through 24. All 8 words agree after round 25 and remain equal through round 39. |
| XOR weights | 209 bits across $W$, 115 across the updated $a$ values and 138 across the updated $e$ values |
| Feed-forward | Both 40-round computations give the [displayed 256-bit output](../abstract_40r_sha256_sfs_practical_collision.md). |
| One extra round | $W_{40}$ differs by `3d5cd3ee` under XOR. The two 41-round compression outputs differ. |

**Final working state before feed-forward**

```text
ec736d0b 7f969572 54ed9b7b cb44f12b 275d9d78 207c37ed 5f9ec2a4 0fd6d121
```

## Reproduce the checks

Extract the package and run these commands from the directory containing `README.md`. Both programs use the Python standard library. Python 3.8 or later is sufficient.

```bash
python verification/verify_collisions.py
python -I -B evidence/verify_r40_independent.py
```

The [first program](../verification/verify_collisions.py) uses fixed round constants from [[FIPS]](../abstract_40r_sha256_sfs_practical_collision.md#ref-fips) and checks its full 64-round calculation on three standard-IV inputs against Python's `hashlib`. It then checks the [JSON file](../evidence/R40_FUSE27_COLLISION_WITNESS.json), each hexadecimal field in the main Markdown, the state history and the extra round. A mismatch produces a nonzero exit code.

The [original program](../evidence/verify_r40_independent.py) derives 40 constants from prime cube roots. Both programs print the same common output. The original program's `Zero-diff R` line counts equality of the updated registers $a$ and $e$ only. [Table 4](trail_comparison.md) tracks all eight registers.
