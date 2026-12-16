# Classical Single-Block Collision Attacks on 6-Round SHA3-224 Below $2^{96.81}$

Self-contained artifact package for classical single-block full 224-bit collision analysis of 6-round NIST FIPS 202 SHA3-224 ($r_{\mathrm{rate}}=1152$, $c=448$, $d=224$, $IV=0^{448}$, 143-byte `0x86`-padded inputs).

## Quick-Start Verification

Requirements: Python 3.10+ and `numpy` (all verification suites resolve every path relative to the archive root; `src/fused_all_r2_connector_gpu.py` optionally uses `cupy` for the secondary GPU benchmark).

Run the complete 8-gate standalone verification suite (verifies NIST 24-round SHA3-224 KATs, locked 6-round oracle SHA-256 integrity, all 192 live 143-byte witnesses, the `160/160` GF(2) uniformity rank theorem, exhaustive $2^{24}$ `m_AE` & exact $2^{48}$ cross-bucket tensor contraction, `.npz` symbolic polynomials & universal 6-bit pure-$B_1$ degree-2 collapse, subspace disjointness, and all five complexity models strictly $< 2^{96.81}$):

```bash
python verify/verify_all.py
```

Verify the representative 143-byte witness using Python standard library only (zero external dependencies):

```bash
python verify/verify_witness.py --markdown abstract_sha3_224_6r_full_collision.md
```

Independently recompute the exact $2^{24}$ tail entropy, $2^{48}$ cross-bucket multiplier, and all five complexity formulations:

```bash
python src/recompute_all_complexities.py
```

## Headline Verified Complexities

| Accounting Model | Success Prob. | Total Work | Flat-Table Storage |
| --- | :---: | :---: | :---: |
| Model 1: `[ZHL24]` Eq. (7) (`k5 = 26`, no $\sqrt{2}$) | $39.35\%$ | **$2^{87.70}$** | $2^{83.70}$ entries |
| Model 2: `[ZHL24]`-Exact (`d5 = 24`, cross-bucket, no $\sqrt{2}$) | $39.35\%$ | **$2^{86.23}$** | $2^{82.23}$ entries |
| Model 3: Model C Strict Zero-Early-Abort Forward-Only | $63.21\%$ | **$2^{86.73}$** | $2^{82.73}$ entries |
| Model 4: All-Step `[GLST22]` Bitwise-Op Model A ($56{,}064$ bit-ops/eval) | $63.21\%$ | **$2^{94.09}$** | $2^{82.73}$ entries |
| Model 5: All-Step Same-1-Core CPU Model B (`OMP_NUM_THREADS=1`) | $63.21\%$ | **$2^{96.57}$** | $2^{82.73}$ entries |

## Repository Layout

- **Reports & Abstract**
  - [`abstract_sha3_224_6r_full_collision.md`](abstract_sha3_224_6r_full_collision.md) — Publication summary abstract, results overview, representative 143-byte witness, and references.
  - [`REPORT.md`](REPORT.md) — Full 8-gate technical verification report.
- **Verification & Reference Oracle**
  - [`verify/verify_all.py`](verify/verify_all.py) — Standalone 8-gate zero-dependency verification suite (`stdlib` + `numpy`).
  - [`verify/verify_witness.py`](verify/verify_witness.py) — Pure-stdlib verifier for the representative 143-byte witness and Markdown blocks.
  - [`oracle/sha3_224_6r_oracle.py`](oracle/sha3_224_6r_oracle.py) — Reference pure-stdlib FIPS 202 6-round SHA3-224 oracle.
  - [`oracle/ORACLE_SHA256.txt`](oracle/ORACLE_SHA256.txt) — Expected SHA-256 digest of `oracle/sha3_224_6r_oracle.py`.
- **Source Code (`src/`)**
  - [`src/fused_all_r2_connector_gpu.py`](src/fused_all_r2_connector_gpu.py) — Fused $P_{0,\perp}$-null Schur-Woodbury + 6-bit pure-$B_1$ split + 8-equation Bouillaguet FES all-19-R2 algebraic connector (`v6.0`).
  - [`src/keccak_p32_gpu_cpu.py`](src/keccak_p32_gpu_cpu.py) — Vectorized NumPy (CPU) and CuPy RawKernel (GPU) 6-round `Keccak-f[1600]` evaluators and Model A bitwise-op counter.
  - [`src/gf2_fast_linalg.py`](src/gf2_fast_linalg.py) — Packed-`uint64` GF(2) RREF, affine solver, GPU batch solver, and quadratic form linearizer.
  - [`src/recompute_all_complexities.py`](src/recompute_all_complexities.py) — Executable complexity and cross-bucket re-verification script.
- **Verified Data (`data/`)**
  - [`data/p32_k0_p8_143B.json`](data/p32_k0_p8_143B.json) — Period-32 characteristic `Char 44` definition and 20 `a2` witnesses.
  - [`data/char44_all19_r2_algebraic_bundle.npz`](data/char44_all19_r2_algebraic_bundle.npz) & [`data/char44_all19_r2_algebraic_bundle.json`](data/char44_all19_r2_algebraic_bundle.json) — Symbolic Round-1/Round-2 algebraic bundle (`s=148`).
  - [`data/char44_143B_live_a3_a4_witnesses.json`](data/char44_143B_live_a3_a4_witnesses.json) — 192 live oracle-verified 143-byte `0x86`-padded single-block witnesses (`128` $\alpha_3$ + `64` $\alpha_4$).
  - [`data/representative_witness.json`](data/representative_witness.json) — Machine-readable representative 143-byte $\alpha_0 \to \alpha_4$ witness.
  - [`data/calibration_receipt.json`](data/calibration_receipt.json) — Per-anchor 1-core CPU (`v6.0`) and GPU (`v5.0`) calibration measurements (`75,048` subspaces, `37,387` $\alpha_3$ hits, `2,341` $\alpha_4$ hits).
- **Tables & Figures**
  - [`tables/results_comparison.md`](tables/results_comparison.md) — Five-model results comparison and GPU roof-line note.
  - [`tables/complexity_breakdown.md`](tables/complexity_breakdown.md) — Stage-by-stage complexity equations and memory accounting.
  - [`tables/experimental_validation.md`](tables/experimental_validation.md) — Evidence-tier correspondence and per-anchor calibration table.
  - [`figures/fig1_sha3_224_6r_attack_overview.tex`](figures/fig1_sha3_224_6r_attack_overview.tex) (`.svg`, `.pdf`, `.png`) — Figure 1: 6-round attack overview.
  - [`figures/fig2_connector_and_cross_bucket_geometry.tex`](figures/fig2_connector_and_cross_bucket_geometry.tex) (`.svg`, `.pdf`, `.png`) — Figure 2: Algebraic connector pipeline and 3.5-lane cross-bucket geometry.
- **Integrity Manifest**
  - `SHA256SUMS.txt` — Deterministic SHA-256 checksums for all files in the release archive.
