# AIMind | 40-round SHA-256 semi-free-start collision

Open the [three-page report](aimind_40r_sha256_sfs.pdf) for the result, the complete pair and the stage timings. The [Markdown paper](abstract_40r_sha256_sfs_practical_collision.md) contains the editable abstract, linked references and verification command.

Both blocks use one chosen starting value and 40 rounds of the compression function. The two outputs agree on all 256 bits. The same pair produces different outputs after 41 rounds.

## Check the result

Extract the entire ZIP, open a terminal in this folder and run

```bash
python verification/verify_collisions.py
```

Python 3.8 or later is sufficient. No other packages, GPU or internet connection are required. Four `PASS` lines and the common output confirm the checks. The verifier compares the printed values in the Markdown with the [witness](evidence/R40_FUSE27_COLLISION_WITNESS.json) and recalculates the two outputs. [Table 3](tables/experimental_validation.md) also describes the original AIMind verifier.

## Reading guide

| Question | File |
| --- | --- |
| How does the result compare with the 38- and 39-round pairs? | [Table 1. Published results](tables/results_comparison.md) |
| Which stages account for the elapsed time? | [Table 2. Cost breakdown](tables/complexity_breakdown.md) |
| Which data can be verified locally? | [Table 3. Experiment and checks](tables/experimental_validation.md) |
| Which words and registers differ in each round? | [Table 4. Differential trail](tables/trail_comparison.md) |
| Where do the two working states rejoin? | [Figure 1](figures/technical_route.pdf) · [Figure 2](figures/trail_matrix.pdf) |

Each figure includes a PNG preview and an editable TikZ source in `figures/`. Compile the source with pdfLaTeX using the `standalone`, `tikz` and `lmodern` packages.

## Source material

The [release notes](evidence/README_R40_CERTIFIED_COLLISION.md), [run summary](evidence/sha256_40step_sfs_collision_summary.md), [audit](evidence/blind_audit_report_r40.md), [bit-level plot](evidence/r40_differential_trail_viz.png), original data and programs retain their original bytes in `evidence/`. The source documents contain paths from the research environment. Use the commands above for this package.

The release reports 12 pairs and includes one complete pair. The run times describe that experiment. The supplied files support independent verification of this pair. They omit the search executables and the other 11 pairs.

The original ZIP contained a second ZIP with the same eight content files. This package keeps one copy of each file and the [inner checksum list](evidence/SHA256SUMS.txt). The [release manifest](evidence/release_manifest.json) identifies that inner ZIP. The [package checksums](SHA256SUMS.txt) cover every other file in this distribution.
