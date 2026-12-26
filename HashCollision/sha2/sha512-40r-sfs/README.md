# AIMind | 40-round SHA-512 semi-free-start collision

Open the [Markdown paper](abstract_40r_sha512_sfs_practical_collision.md) for the abstract, both complete 40-round collision pairs (`SFS-COLL` and strict 512-bit `FS-COLL`), linked references, and verification command.

Both 1,024-bit message blocks use a single chosen 512-bit chaining value and 40 rounds of the full 512-bit SHA-512 compression function (50% of the 80-round specification). The two outputs agree on all 512 bits after Davies--Meyer feed-forward and under FIPS 180-4 length padding. Extending the same pair to 41 rounds produces distinct outputs.

This package also archives and independently verifies a companion **40-round strict 512-bit free-start collision** ($CV_1 \neq CV_2$, genuine 8-word Davies--Meyer feed-forward cancellation across all 512 output bits) in `verification/collisions.json` and `evidence/fs_coll_40_practical.json`.

## Check the results

Extract the archive, open a terminal in this directory, and run:

```bash
python3 -B verification/verify_collisions.py
```

Python 3.8 or later is sufficient. No external packages, GPU, or network access are required. Six `PASS` lines confirm:

1. NIST FIPS 180-4 80-round SHA-512 self-tests against `hashlib.sha512`.
2. SHA-256 integrity of `evidence/sfs_coll_40_practical.json`, `evidence/fs_coll_40_practical.json`, and all nine hexadecimal blocks displayed in `abstract_40r_sha512_sfs_practical_collision.md` (both the 40-round `SFS-COLL` pair and the 40-round strict 512-bit `FS-COLL` pair).
3. Full 512-bit 40-round `SFS-COLL` equality (unpadded compression and FIPS 180-4 padded digest) with identical $CV$ and distinct $M_1 \neq M_2$.
4. Exact internal state merge $S_{26}\dots S_{40}$ and 41-round separation ($\Delta_\oplus W_{40} = \texttt{4080000000000000}$).
5. Full 512-bit 40-round strict `FS-COLL` equality ($CV_1 \neq CV_2$, $\mathrm{pre\_ff}_1 \neq \mathrm{pre\_ff}_2$, $\mathrm{post\_ff}_1 = \mathrm{post\_ff}_2$) and strict 39/41-round separation.
6. Negative 1-bit tamper rejection on both pairs.

An independent zero-import prime-root verifier that derives $IV_0$ and $K_0\dots K_{79}$ directly from integer square and cube roots of the first 80 primes is also included:

```bash
python3 -I -B evidence/verify_r40_independent.py
```

## Reading guide

| Question | File |
| --- | --- |
| How do the 40-round SFS and strict FS pairs compare with 38- and 39-round prior work? | [Table 1. Results comparison](tables/results_comparison.md) |
| How does the bidirectional `BMI2` waterfall reduce the complexity to $2^{41.10}\,\mathrm{CF}_{40}$? | [Table 2. Cost breakdown](tables/complexity_breakdown.md) |
| What were the live 16-thread CPU measurements and independent checks? | [Table 3. Experimental validation](tables/experimental_validation.md) |
| Which schedule words and 64-bit registers differ in each round? | [Table 4. Round-by-round differences](tables/trail_comparison.md) |
| Where do the two working states merge? | [Figure 1](figures/technical_route.pdf) · [Figure 2](figures/trail_matrix.pdf) |

Each figure includes a high-DPI PNG preview, a vector PDF, and an editable TikZ source in `figures/`. Compile the TikZ sources with `pdflatex` using the `standalone`, `tikz`, and `lmodern` packages.

## Integrity manifests

The raw witness files and standalone prime-root verifier in `evidence/` are covered by [evidence/SHA256SUMS.txt](evidence/SHA256SUMS.txt). The top-level [SHA256SUMS.txt](SHA256SUMS.txt) covers every file in this distribution.
