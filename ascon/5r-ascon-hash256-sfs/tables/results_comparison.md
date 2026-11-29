# Practical 5-round SFS collisions and static GAD solver improvements

## Common model and units

The SFS target is $H_r(IV,M)=H_r(IV,M')$ with distinct messages and a common attacker-chosen 320-bit state immediately before absorption. The rate, capacity, and digest lengths are 64, 256, and 256 bits. Each message has two 64-bit data blocks (16 bytes) before standard `0x01` padding; the additional padding block makes three absorbed blocks. All blocks are loaded little-endian. The round count applies to every permutation invocation. The public permutation is evaluated locally; no oracle data are required.

| Convention | 5-round constants |
| --- | --- |
| First-5 of $P_{12}$ | `f0 e1 d2 c3 b4` |
| NIST last-5, Eq. (3) | `87 78 69 5a 4b` |

Candidate evaluations count guesses tested by a particular static GAD circuit. A $P_r$ equivalent normalizes work to an $r$-round permutation under the stated operation-count or throughput model. These units and elapsed seconds are reported separately.

## First practical 5-round SFS collisions

The new characteristics A, B, and C yield seven complete 5-round SFS collision pairs, extending the practical 3-round and 4-round results of Liu et al. Each pair collides on the full 256-bit digest.

| SFS construction | Rounds | Characteristic weights | Complete instances |
| --- | ---: | --- | --- |
| Liu et al. [[LLLQS25]](../abstract_5r_ascon_hash256_sfs_practical_collision.md#ref-lllqs25) (FSE 2026), Tables 21–22 | 3 | 216 | Explicit collision pair |
| Liu et al. [[LLLQS25]](../abstract_5r_ascon_hash256_sfs_practical_collision.md#ref-lllqs25) (FSE 2026), Tables 23–24 | 4 | 250 | Explicit collision pair |
| **This work: A, B, C** | **5** | **308, 308, 307** | **Seven distinct pairs** |

Five pairs use first-5 constants and two use NIST last-5 constants. On characteristic A, individual runs on one RTX PRO 6000 take **1.2 s with first-5 constants** and **14.6 s with NIST last-5 constants**. All seven capture times appear in the [experiment table](experimental_validation.md). The [main document](../abstract_5r_ascon_hash256_sfs_practical_collision.md#a-complete-5-round-sfs-collision) displays P4; the [data](../verification/collisions.json) and [verifier](../verification/verify_collisions.py) cover the complete set.

## Static GAD comparison: $2^{85}$ to $2^{69}$

The following methods use first-5 constants on the **weight-310 characteristic** in Table 26 of Liu et al. [[LLLQS25]](../abstract_5r_ascon_hash256_sfs_practical_collision.md#ref-lllqs25):

| Static GAD method | Estimated candidate evaluations | Reduction vs. baseline |
| --- | ---: | ---: |
| Baseline | $2^{85}$ | Baseline |
| Exact post-elimination, $N_G=75$ | $2^{72}$ | 13 bits |
| Static circuit, $N_G=81$ | $2^{70}$ | 15 bits |
| **Improved circuit, $N_G=80$, $N_C=69$** | **$2^{69}$** | **16 bits** |

Here $N_G$ counts guessed bits and $N_C$ counts residual Boolean constraints. Revised parameterization and algebraic elimination enforce additional constraints during candidate construction, reducing the residual count from 85 to 69 and lowering estimated candidate evaluations by a factor of $2^{16}$.

## Cost normalizations

| Method on weight 310 | Converted work | Accounting convention |
| --- | --- | --- |
| Static GAD baseline | Approximately $2^{86.5}$ $P_5$ equivalents | Gate count |
| Improved static circuit | Approximately $2^{67.40}$ $P_5$ equivalents | Gate count |
| Level-2 conditional linearization | Approximately $2^{60.26}$ $P_5$ equivalents | Scalar operation-count model |
| TURBO v3 | Approximately $2^{61.6}$–$2^{62.5}$ $P_5$ equivalents | Hardware-calibrated outer traversal |

See the [complexity breakdown](complexity_breakdown.md) for the stage-by-stage equations and preprocessing terms.

Sources: Liu et al. [[LLLQS25]](../abstract_5r_ascon_hash256_sfs_practical_collision.md#ref-lllqs25), Section 4.3.2 and Tables 11, 21–26; NIST [[NIST25]](../abstract_5r_ascon_hash256_sfs_practical_collision.md#ref-nist25), Eq. (3) and Algorithm 5.
