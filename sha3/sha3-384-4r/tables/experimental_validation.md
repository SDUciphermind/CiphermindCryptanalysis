# Experiments and reproduction

## Complete attack runs

Both runs use one NVIDIA RTX PRO 6000 Blackwell GPU and an AMD Threadripper 9980X CPU, with CaDiCaL 3.1.0 and 128 CPU threads for connector search.

| Parameter or observation | 1660-bit messages | 207-byte messages |
| --- | ---: | ---: |
| Prefix entries | $2^{28}$ | $2^{30}$ |
| Prefix-stage GPU allocation | 5.37 GiB | 21.21 GiB |
| $E_C$-compatible pairs | approximately 67.1 million | approximately 1.074 billion |
| $E_{\mathrm{cond}}$ threshold | 646.5 | 650.0 |
| Retained candidates | 9,464 | 4,883 |
| Prefix generation and filtering | 0.762 s | 8.920 s |
| SAT search to viable connector | 3.969 s | 2.137 s |
| Entropy score at selected connector | 652.30 | 653.57 |
| Affine dimension | 85 | 72 |
| Suffix candidate pairs | approximately $2^{37.55}$ | approximately $2^{37.55}$ |
| Suffix sweep time | 1.853 s | 2.053 s |
| First-transition survivors | 11,856 | 96,256 |
| Full collision pairs | 1 | 4 |
| Host setup and checking | approximately 6.92 s | approximately 7.18 s |
| End-to-end time | **13.50 s** | **20.29 s** |

The timing columns each describe one completed run. The four byte-aligned pairs share a single suffix sweep and its preceding connector search.

## Theory and observation

| Object | Model or structural calculation | Observation |
| --- | --- | --- |
| Suffix branches | $4^6\cdot8=32768$ admissible intermediate differences; two pass the final digest condition | Both branches occur in the collision instances |
| Unamplified first-transition rate | $2^{-24}$; approximately 12,000 survivors for the recorded sweep budget | 11,856 in the bit-oriented run |
| Selected byte-aligned connector space | Viability screening selects a space before enumeration | 96,256 first-transition survivors and four collisions |
| Complete hash output | All six digest lanes must match | All five pairs have zero 384-bit digest difference |

The launch geometry gives one batch of $188\cdot16\cdot256\cdot2^{18}=201{,}863{,}462{,}912$ pairs, or $2^{37.554589}$. The unamplified DDT model predicts 12,032 first-transition survivors. The 1660-bit run yields 11,856, close to this prediction; the selected byte-aligned space yields 96,256, eight times the prediction. These counts describe the two sampled spaces. The [total-time analysis](total_time_complexity.md) retains the unamplified DDT probability and accounts for checking success after each complete batch.

## Representative collision

The [main document](../abstract_4r_sha3_384_practical_collision.md) displays one complete 207-byte pair (`pad8_hit0`), accompanied by its [JSON dataset](../verification/collisions.json). This pair follows branch B and has intermediate difference weight 12.

## Connector calibration

The RREF calibration experiment (`SF0_8_dz55_pad4_z320`) yields:

| Quantity | Value |
| --- | ---: |
| Draws | 20,000,000 |
| Adjusted effective draws | 8,403,361.34 |
| Score-passing candidates | 833 |
| Candidates selected for testing | 350 |
| Difference-filter rejections | 36 |
| Additional joint-filter rejections | 94 |
| SAT calls | 220 |
| Satisfiable / unsatisfiable / timed out | 5 / 206 / 9 |
| Mean SAT time | 1,079.2 ms |
| Calls per observed satisfiable connector | 44 |
| Affine dimensions | 62–73 |

See the [complexity breakdown](complexity_breakdown.md) for the derived prefix-scale estimate.

## Verification

To verify the displayed collision pair from this directory using Python 3.8+ (standard library only):

```bash
python3 -B verification/verify_collisions.py
```

The standalone program hashes each unpadded message at its exact bit length and checks the main Markdown against the verified data and target model. It includes 12 comparisons against `hashlib.sha3_384` at 24 rounds and tests both byte and bit-padding boundaries. Expected final line: `PASS: 1 collision pair and its displayed target parameters.` The [verification receipt](../verification/verification_results.json) records the common digest and input hashes.
