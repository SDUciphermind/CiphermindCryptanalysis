# Table 1. SHA-256 semi-free-start collisions

[Main report](../abstract_40r_sha256_sfs_practical_collision.md) · [Stage timings](complexity_breakdown.md)

For a chosen 256-bit chaining value $H$, find two distinct 512-bit blocks whose $R$-round compression outputs agree on all 256 bits. Both computations use the same $H$. The comparison covers concrete message pairs in this model.

| Work | Rounds | Search and measured effort | Evidence |
| --- | ---: | --- | --- |
| Mendel, Nad and Schläffer [[MNS13]](../abstract_40r_sha256_sfs_practical_collision.md#ref-mns13), EUROCRYPT 2013 | 38 | About 8 h on 1 CPU for the differential characteristic and confirming pair. The authors estimate about $2^{37}$ SHA-256 evaluations. | §6.3, Tables 5 and 8 |
| Li, Liu and Wang [[LLW23]](../abstract_40r_sha256_sfs_practical_collision.md#ref-llw23), ePrint 2023 | 39 | SAT/SMT search. The authors report about 3 h on 120 threads to find a pair. | Earlier preprint, abstract |
| Li, Liu and Wang [[LLW24]](../abstract_40r_sha256_sfs_practical_collision.md#ref-llw24), EUROCRYPT 2024 | 39 | The authors first found a sparse characteristic. Solving for a pair took 120 s on 26 threads with that characteristic. | ePrint §4.1, Tables 4 and 5 |
| **AIMind [[AIM]](../abstract_40r_sha256_sfs_practical_collision.md#ref-aim)** | **40** | FUSE-27 Type I. Three GPU stages took 444.304 s in a run using up to 4 NVIDIA L20 GPUs. CPU setup and verification took under 11 s combined. | [One complete pair](../evidence/R40_FUSE27_COLLISION_WITNESS.json) from 12 reported |

## What changed

Mendel et al. used a local collision in the message expansion to reach 38 rounds. Li et al. combined a search for a sparse differential characteristic with a separate search for messages that follow it. The two 39-round entries describe the same research group's results at different stages of publication.

AIMind reaches one additional round relative to the 39-round pair in [[LLW24]](../abstract_40r_sha256_sfs_practical_collision.md#ref-llw24). The observed cancellation in round 25 leaves 14 rounds in which both states receive identical schedule words. [Table 4](trail_comparison.md) shows the exact difference at each round.

## Cost units

The 38-round estimate counts SHA-256 evaluations. The 39-round measurements count time on CPU threads. The 40-round run combines CPU steps and GPU batches. The timed stages cover different work. A speed ratio would require a shared unit, equivalent timing boundaries and a common success criterion. The 40-round data support a round-count comparison and a breakdown of one run.
