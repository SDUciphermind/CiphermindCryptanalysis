# Free-start experiments and validation

## Concrete instances of the first practical 5-round FS collisions

All four configurations were implemented in this work, including the GPU implementation of the connector from [[FLYS25]](../abstract_5r_ascon_hash256_fs_practical_collision.md#ref-flys25). All 37 reported pairs satisfy their complete prescribed characteristics and yield equal 256-bit digests after cancellation of the rate difference. FLYS25 gives a theoretical 5-round cost of $2^{41}$ without a concrete pair for that variant. B3PA counts unique pairs modulo branch exchange; the baseline GPU counter retains its original convention. Predicted hits use the conditional sampling model, and batch times measure collision generation.

| Configuration | Enumerated candidates | Predicted hits | Complete pairs | Batch wall time |
| --- | ---: | ---: | ---: | ---: |
| FLYS25 connector, our GPU implementation | 2,220,498,092,032 (original counter) | Not normalized | 2 | 18.8183 s |
| Step 1: unchanged original trail + B3PA | 1,127,656,700 unique pairs | 2.100 | 5 | 1.520 s |
| W297 + B3PA | 38,485,127 unique pairs | 4.588 | 10 | 0.094 s |
| Step 2: W299 + B3PA | 42,917,866 unique pairs | 20.465 | 20 | 0.181 s |

The unchanged-trail B3PA and W299 configurations provide five and 20 complete pairs, respectively, demonstrating both stages of the improvement.

For W299, the measured mean is 2,145,893.3 unique candidates per complete collision, or $2^{21.033}$, compared with the model value $2^{21}$. The round 3 filter retains 5,259 candidates versus 5,239.0 predicted; the round 2 filter retains 78 versus 81.86 predicted. Of the 36 hits at the weaker entrance test, 20 satisfy the complete characteristic.

The W299 batch averages 9.05 ms per collision pair on 32 CPU threads, while the baseline GPU run uses an NVIDIA RTX PRO 6000 Blackwell Workstation Edition.

## Reproducible FS instance verification

The [dataset](../verification/fs_collisions.json) contains all 37 complete IV/message/digest tuples together with their exact differential trails. The [standalone verifier](../verification/verify_collisions.py) checks every round transition, capacity equality, full-state merging after first-block absorption, padding, and all 256 digest bits, as well as the representative pair displayed in [the main document](../abstract_5r_ascon_hash256_fs_practical_collision.md) and negative controls. The output summary is recorded in [verification_report.json](../verification/verification_report.json).
