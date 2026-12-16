# First practical 4-round collisions: comparison with previous work

## Common model and work unit

The target is a classical collision in all 384 output bits of SHA3-384, with every permutation call restricted to rounds 0–3 and constants $RC_0,\ldots,RC_3$. Messages occupy two padded 832-bit blocks and use the standard zero IV, domain separation, and padding. The state has 1600 bits and a 768-bit capacity.

Let $P_4$ denote the 4-round Keccak-f[1600] permutation. Work is counted in $P_4$-equivalents; a complete two-block hash uses two such calls. Prefix storage $N$ counts first-block records. Suffix-search work is also compared separately in candidate-pair trials.

## Earlier attacks and estimated total work

Huang et al. [[HBDM22]](../abstract_4r_sha3_384_practical_collision.md#ref-hbdm22) introduced the three-stage framework in ToSC 2022 and presented it at FSE 2023. Cui et al. [[CHCW26]](../abstract_4r_sha3_384_practical_collision.md#ref-chcw26) at CT-RSAC 2026 reduced its dominant filtering and SAT costs, giving the previous best total-work estimate. Our estimates assume independent DDT-model trials and use recorded preparation and batch costs as means, charging both CPU and GPU resources throughout.

| Work and format | Estimated total work | Prefix storage $N$ |
| --- | ---: | ---: |
| Huang et al. [[HBDM22]](../abstract_4r_sha3_384_practical_collision.md#ref-hbdm22) (FSE 2023), 1660 bits | $2^{59.64}$ | $2^{45.92}$ |
| Cui et al. [[CHCW26]](../abstract_4r_sha3_384_practical_collision.md#ref-chcw26) (CT-RSAC 2026), 1660 bits | $2^{56.11}$ | $2^{45.92}$ |
| This work, 1660 bits | $\approx 2^{39.9}$ | $2^{28}$ |
| This work, 207 bytes | $\approx 2^{40.4}$ | $2^{30}$ |

For 1660-bit messages, the calibrated total is approximately 16.2 bits below the previous best estimate. The new storage figures are the prefix-list sizes used in the completed runs.

**Storage.** The prefix hash table dominates memory in [[HBDM22]](../abstract_4r_sha3_384_practical_collision.md#ref-hbdm22), Sections 5.3 and 7, and [[CHCW26]](../abstract_4r_sha3_384_practical_collision.md#ref-chcw26), Section 5.1, where $2^{45.92}$ prefix entries are required. Our runs store $2^{28}$ and $2^{30}$ prefix entries, allocating 5.37 GiB and 21.21 GiB on the GPU, respectively.

**Time.** The estimates include host overhead, complete GPU batches, and restarts. The cost model allows up to 13 batches per prepared connector, giving about 99.15% suffix success probability before restarting. The [total-time analysis](total_time_complexity.md) derives the work-unit conversion and expected total. Measured run times appear below.

## Suffix comparison in a common DDT model

| Quantity | [[HBDM22]](../abstract_4r_sha3_384_practical_collision.md#ref-hbdm22) characteristic | This work |
| --- | ---: | ---: |
| First transition weight | 26 | **24** |
| Weight of each retained 2-round continuation | 16 | 16 |
| Continuations included in the comparison | 1 | **2** |
| Aggregate collision probability | $2^{-42}$ | **$2^{-39}$** |
| Reciprocal probability, in candidate-pair trials | $2^{42}$ | **$2^{39}$** |

Lowering the first transition weight contributes two bits, and summing two disjoint continuations contributes one further bit. The estimate assumes that samples from the connector's affine space follow the DDT transition model. The baseline is the characteristic in [[HBDM22]](../abstract_4r_sha3_384_practical_collision.md#ref-hbdm22), Table 4, also used by [[CHCW26]](../abstract_4r_sha3_384_practical_collision.md#ref-chcw26).

## Complete collision runs

Both runs use one NVIDIA RTX PRO 6000 Blackwell GPU and an AMD Threadripper 9980X CPU with 128 threads. Times include prefix generation, filtering, connector search, suffix search, host setup, and witness checking.

| Message length | Prefixes $N$ | Prefix-stage GPU allocation | End-to-end time | Full collision pairs |
| --- | ---: | ---: | ---: | ---: |
| 1660 bits | $2^{28}$ | 5.37 GiB | **13.50 s** | 1 |
| 207 bytes | $2^{30}$ | 21.21 GiB | **20.29 s** | 4 in one sweep |

The four byte-aligned pairs share one 20.29-second run. The [stage-by-stage analysis](complexity_breakdown.md) explains the connector and filtering improvements; the [experimental table](experimental_validation.md) gives the candidate counts, timings, and collision data.

Bibliographic details and primary-paper links are collected in the [References](../abstract_4r_sha3_384_practical_collision.md#references).
