# AIMind | 44-round SHA-256 semi-free-start collision

Open the [three-page report](aimind_44r_sha256_sfs.pdf) for the result, the complete pair, concurrent work context, and the stage timings. The [Markdown paper](abstract_44r_sha256_sfs_practical_collision.md) contains the editable abstract, concurrent work note (crediting Prof. Hongbo Yu's team at Tsinghua University / Wishful Cryptanalysis team), linked references, and verification command.

Both blocks use one chosen starting value and 44 rounds of the compression function. The two outputs agree on all 256 bits. The same pair produces different outputs after 45 rounds. This pair is an independently discovered collision produced by our own autonomous agent system (`QUAD-106` route), not a first-result claim.

## Check the result

Extract the entire ZIP, open a terminal in this folder and run

```bash
python verification/verify_collisions.py
```

Python 3.8 or later is sufficient. No other packages, GPU or internet connection are required. Four `PASS` lines and the common output confirm the checks. The verifier compares the printed values in the Markdown with the [witness](evidence/R44_CASCADE_COLLISION_WITNESS.json) and recalculates the two outputs. [Table 3](tables/experimental_validation.md) also describes the standalone zero-import verifier.

## Reading guide

| Question | File |
| --- | --- |
| How does the result compare with prior and concurrent 38–45 round pairs? | [Table 1. Published & concurrent results](tables/results_comparison.md) |
| Which stages account for the elapsed time? | [Table 2. Cost breakdown](tables/complexity_breakdown.md) |
| Which data can be verified locally? | [Table 3. Experiment and checks](tables/experimental_validation.md) |
| Which words and registers differ in each round? | [Table 4. Differential trail](tables/trail_comparison.md) |
| Where do the two working states rejoin? | [Figure 1](figures/technical_route.pdf) · [Figure 2](figures/trail_matrix.pdf) |

Each figure includes a PNG preview and an editable TikZ source in `figures/`. Compile the source with pdfLaTeX using the `standalone`, `tikz` and `lmodern` packages.

## Source material

The [release notes](evidence/README_R44_CERTIFIED_COLLISION.md), [run summary](evidence/sha256_44step_sfs_collision_summary.md), [audit](evidence/blind_audit_report_r44.md), [bit-level plot](evidence/r44_differential_trail_viz.png), witness data and standalone verifiers live in `evidence/`. All checksums are recorded in [evidence/SHA256SUMS.txt](evidence/SHA256SUMS.txt) and the top-level [SHA256SUMS.txt](SHA256SUMS.txt).
