# F4 / MQ Cryptanalysis Results

Results, figures and supporting data for *On the Complexity of the F4 Algorithm for MQ Systems*.

The principal result is a conditional uov-Ip matrix estimate: $2^{128.96}$ field operations, or $2^{136.05}$ gate equivalents, with $2^{93.25}$ coefficient bits at peak storage. Start with the [English abstract and illustrated overview](abstract_uov_ip_f4_matrix_complexity.md).

## Quick start

From the release directory, using Python 3.10+ with no external dependencies:

```bash
python verify/verify_all.py
python src/recompute_summary.py
```

The verifier checks the integrity manifest, exact extraction of 16 application rows, eight experimental rows and five matrix-cost rows from the included manuscript, arithmetic identities with rounding tolerances, abstract length and local Markdown links.

Regenerate the data, tables and resource plot:

```bash
python src/build_tables.py
MPLCONFIGDIR=/tmp/f4-release-mpl python src/plot_resources.py
```

Plot generation requires matplotlib. To regenerate the TikZ figure, compile its `.tex` file in a temporary directory with `pdflatex`, then export with Poppler's `pdftoppm` and `pdftocairo`. After intentional changes, regenerate the integrity manifest:

```bash
python src/write_manifest.py
python verify/verify_all.py
```

## Release contents

| Path | Contents |
| --- | --- |
| [Main abstract](abstract_uov_ip_f4_matrix_complexity.md) | 100--200-word abstract, headline comparison, figures and source links |
| [REPORT.md](REPORT.md) | Target, theory, cost model, evidence and reproducibility scope |
| [Complexity breakdown](tables/complexity_breakdown.md) | Learning, replay, conversion and separate extraction cost |
| [Theoretical bounds](tables/theoretical_bounds.md) | Asymptotic comparisons and peak-dimension bounds |
| [Parameter comparison](tables/parameter_comparison.md) | UOV, QR-UOV, MQOM, MAYO and SNOVA |
| [Experiments](tables/experimental_validation.md) | Structural checks, observed widths and replay results |
| [data/results.json](data/results.json) | Structured table values and recomputed arithmetic |
| [verify/verify_all.py](verify/verify_all.py) | Lightweight standalone consistency checks |
| `figures/` | Two editable figures with PDF, SVG and PNG exports |
| `sources/paper/` | Paper PDF, TeX sources and bibliography |
| `sources/original_build_report.py` | Original one-page summary generator, retained as source evidence |
| `SHA256SUMS.txt` | Checksums for every release file except the manifest itself |

The source snapshot contains the manuscript PDF, TeX files and bibliography used to prepare this release.
