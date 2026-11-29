# Instances and experiments

## First practical 5-round SFS collisions: seven complete instances

Each message has two 64-bit data blocks before standard padding (16 bytes); padding adds one 64-bit block. Every pair starts from a common chosen 320-bit chaining state, merges the states at second-block absorption, and produces the same full 256-bit digest. Each row gives the capture time for one instance. The two constant conventions are defined in [the result table](results_comparison.md).

| Pair | Constants | Characteristic | Platform | Elapsed time | Witness ID |
| --- | --- | --- | --- | ---: | --- |
| 1 | First-5 | A, $w=308$ | CPU, 96 threads | 206.6 s | `P1` |
| 2 | First-5 | A, $w=308$ | One RTX PRO 6000 | 1.2 s | `P2` |
| 3 | First-5 | B, $w=308$ | One RTX PRO 6000 | 91.5 s | `P3` |
| 4 | NIST last-5 | A, $w=308$ | One RTX PRO 6000 | 14.6 s | `P4` |
| 5 | NIST last-5 | B, $w=308$ | One RTX PRO 6000 | 33.2 s | `P5` |
| 6 | First-5 | A, $w=308$ | AMD EPYC 9684X, 112 threads, TURBO v3 | 27.82 s | `P6` |
| 7 | First-5 | C, $w=307$ | Intel Xeon Platinum 8558P, 96 threads, TURBO v3 | 108.96 s | `P7` |

A is `m5r_rank00_w308`, B is `m5v2_rank00_w308`, and C is `m5r_rank01_w307`; exact endpoint differences appear in [the characteristic table](trail_comparison.md). Pair 6 evaluates approximately $2^{28.81}$ outer assignments and Pair 7 evaluates $2^{29.79}$ outer assignments. All seven complete witness pairs are archived in [collisions.json](../verification/collisions.json).

The [standalone verifier](../verification/verify_collisions.py) independently recomputes all seven digests and 320-bit state merges, verifies the displayed P4 hexadecimal fields against [collisions.json](../verification/collisions.json), and includes negative controls altering the round count, round constants, and message bits.

The [main document](../abstract_5r_ascon_hash256_sfs_practical_collision.md#a-complete-5-round-sfs-collision) displays P4 in full; [collisions.json](../verification/collisions.json) contains all seven complete IVs, messages, and digests. For P4 (NIST last-5 constants), the message differences are $\Delta M_0=\mathtt{8000000000000000}$ and $\Delta M_1=\mathtt{2d6a8e1a210f89fd}$ as little-endian word integers.

## Experiments supporting the weight-310 solver improvement

On the weight-310 characteristic, the following experiments validate the algebraic elimination identities, local solving completeness, and residual statistics for the $2^{85}\rightarrow 2^{69}$ static GAD improvement:

| Experiment | Parameters and theoretical quantity | Observation | Finding |
| --- | --- | --- | --- |
| Static 69-conflict circuit | $2^{32}$ sampled candidates; mean Hamming weight $69/2=34.5$, variance $69/4=17.25$ | Mean 34.50000816; variance 17.25025515; zero elimination failures | Sampled residual distribution matches theory |
| Marginal and pairwise checks | 69 marginals; 2,346 pairs | Maximum marginal $z=2.9445$; pairwise $z_{00}=3.9308$; pairwise XOR $z=3.7862$ | Low-order marginal and pairwise independence confirmed |
| Static elimination identities | Exact Boolean equivalence over the 81-bit input space; elimination map from 80 free bits | Z3 UNSAT checks for unit coefficient and identically zero eliminated conflict | Algebraic exactness of elimination proved |
| Condition coverage | 2,048 conditioned lanes; all 310 differential equations | Zero equations outside the sampled conflict span | Full coverage across all 310 differential equations |
| Level-2 reconstruction | 2,000 sampled outer seeds; 1,024 full reconstructed trajectories | All trajectory and equation checks pass | Validates the Level-2 solver and cost model |
| TURBO v3 local recall | 24,000 enumerated leaves, exhaustive local comparison | 6 / 6 local solutions recovered; zero false positives or false negatives | Exact local completeness |
| TURBO v3 middle-round solutions | 152 surviving round-2/3/4 solutions | All satisfy 269 of 310 trail equations; 41 early-round equations remain | Confirms final filtering behavior |

## Verification command

Run from this directory with Python 3.8+ (standard library only):

```bash
python3 verification/verify_collisions.py \
  --markdown abstract_5r_ascon_hash256_sfs_practical_collision.md \
  --negative-controls
```
