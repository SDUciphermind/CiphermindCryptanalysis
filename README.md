**[Project Website](https://sduciphermind.github.io/CiphermindCryptanalysis/)** · **[中文说明](README.zh-CN.md)**

# <picture><source media="(prefers-color-scheme: dark)" srcset="docs/ciphermind-mark-on-dark.png"><img src="docs/ciphermind-mark.png" alt="" width="36" height="36"></picture> CipherMind Lab

**AI for Crypto**

This repository collects collision results for RIPEMD-128, RIPEMD-160, SHA-256, SHA-3, Ascon-Hash256, Monolith-64 and Tip4. It also includes a mathematical research draft on algebraic approximation under tilting and the accompanying Lean 4 project.

[Target Algorithms & Results](#target-algorithms--results) · [Theoretical Mathematics](#theoretical-mathematics) · [Website Source](docs/) · [Repository Structure](#repository-structure) · [Verify the Results](#verify-the-results)

---

## Target Algorithms & Results

### Full-Round Collisions

| Target | Previous best (SOTA) | Improvement |
| :--- | :--- | :--- |
| [Practical SFS collision on all 64 steps of RIPEMD-128](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ripemd128-64s-sfs) | [54 steps, practical collision](https://doi.org/10.46586/tosc.v2025.i2.16-33) | +10 steps |

### Round-Reduced Practical Collision

| Target | Previous best (SOTA) | Improvement |
| :--- | :--- | :--- |
| [First practical 58-step RIPEMD-160 FS collision](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ripemd160-58s-fs) | [42 steps, practical semi-free-start collision](https://eprint.iacr.org/2025/1531) | +16 steps |
| [First practical 40-round SHA-256 SFS collision](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha256-40r-sfs) | [39 rounds, practical semi-free-start collision](https://doi.org/10.1007/978-3-031-58716-0_6) | +1 round |
| [First practical 4-round SHA3-384 collision](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-384-4r) | [3 rounds, practical collision](https://doi.org/10.1007/978-3-662-43933-3_12) | +1 round |
| [First practical 6-round Ascon-Hash256 SFS collision](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ascon-hash256-6r-sfs) | [4 rounds, practical semi-free-start collision](https://doi.org/10.46586/tosc.v2025.i3.577-632) | +2 rounds |
| [First practical 3-round Monolith-64 compression function collision](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=monolith64-3r-comp) | [2 rounds, theoretical collision](https://doi.org/10.46586/tosc.v2025.i3.337-367) | +1 round |
| [First practical 3-round Tip4 collisions in both fixed- and variable-length modes](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=tip4-3r-official-modes) | [3 rounds, practical fixed-length near-collision](https://doi.org/10.46586/tosc.v2024.i4.97-137) | First full 3-round collision |

### Theoretical Collision Attacks

| Target | Previous best (SOTA) | Improvement |
| :--- | :--- | :--- |
| [Full 64-step RIPEMD-128 standard-IV theoretical collision attack](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ripemd128-64s-std-iv) | [54 steps, practical collision](https://doi.org/10.46586/tosc.v2025.i2.16-33) | +10 steps (theoretical) |
| [6-round SHAKE128 theoretical collision attack](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=shake128-6r) | [6 rounds, theoretical complexity 2<sup>121</sup>](https://eprint.iacr.org/2026/2107) | 41.3 bits lower |
| [6-round SHA3-224 theoretical collision attack](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-224-6r) | [5 rounds, practical collision](https://doi.org/10.1007/s00145-019-09313-3) | +1 round (theoretical) |
| [6-round SHA3-256 theoretical collision attack](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-256-6r) | [5 rounds, practical collision](https://doi.org/10.1007/s00145-019-09313-3) | +1 round (theoretical) |

---

## Theoretical Mathematics

| Research question | Known results | This work |
| :--- | :--- | :--- |
| [Same-dimensional algebraic approximation under tilting](docs/mathematics/Tilting-Obstruction-v2-Chi-Zhang.pdf) | [Local approximation holds](https://arxiv.org/pdf/1303.5948#page=9) | [Candidate counterexample to global approximation (Lean 4 proof code)](docs/mathematics/Tilting-Obstruction-Lean.zip) |

The draft addresses Conjecture 2.15 in Scholze’s survey and has not been peer-reviewed. The Lean 4 proof depends on geometric hypotheses that remain to be verified together for the proposed example.

---

## Repository Structure

```text
CiphermindCryptanalysis/
├── docs/                                         # Project website and current reports in reports/
│   └── mathematics/                              # Research draft (PDF) and Lean 4 project (ZIP)
├── monolith/                                     # Monolith-64 compression function and sponge
│   ├── monolith64-3r-comp/
│   └── monolith64-3r-sponge-sfs/
├── tip4/                                         # Fixed- and variable-length Tip4
│   └── tip4-3r-official-modes/
├── sha2/
│   └── sha256-40r-sfs/                           # 40-round SHA-256 semi-free-start collision, report and verifier
├── sha3/                                         # SHA-3 practical cryptanalysis results & verifier
│   ├── README.md
│   ├── verify_results.py
│   ├── sha3-384-4r/                              # First practical collisions on 4-round SHA3-384
│   │   ├── abstract_4r_sha3_384_practical_collision.md
│   │   ├── figures/                              # technical_route.{png,pdf,tex}, trail_comparison.*
│   │   ├── tables/                               # Comparison, complexity, total time, experiments & trail
│   │   ├── references/                           # Baseline reference data
│   │   └── verification/                         # verify_collisions.py & collisions.json
│   ├── sha3-224-6r/                              # Earlier SHA3-224 experiment. See the current report above.
│   │   ├── abstract_sha3_224_6r_full_collision.md
│   │   ├── figures/                              # Attack overview & connector geometry {png,pdf,svg,tex}
│   │   ├── tables/                               # Comparison, complexity breakdown & experimental validation
│   │   ├── data/ · oracle/ · src/                # Witness data, reference oracle & attack source
│   │   └── verify/                               # verify_witness.py & verify_all.py (8 gates, needs numpy)
│   └── shake128-6r/                              # 6-round SHAKE128 theoretical collision attack
│       ├── abstract_6r_shake128_d256_collision_cost.md
│       ├── figures/                              # technical_route.{svg,tex}
│       ├── tables/                               # Comparison, complexity breakdown & experimental validation
│       └── verification/                         # verify_survivor_pair.py & survivor_pair.json (early-abort survivor, not a collision)
├── ascon/                                        # ASCON practical cryptanalysis results & verifier
│   ├── README.md
│   ├── verify_results.py
│   ├── 6r-ascon-hash256-sfs/                     # First practical 6-round SFS collisions for Ascon-Hash256
│   │   ├── abstract_6r_ascon_hash256_sfs_practical_collision.md
│   │   ├── figures/                              # technical_route.{png,pdf,tex}
│   │   ├── tables/                               # Comparison, complexity, experiments, trails, cluster & 7-round analysis
│   │   └── verification/                         # verify_collisions.py & 6 witness JSONs (8 message forms)
│   └── 5r-ascon-hash256-sfs/                     # First practical 5-round SFS collisions for Ascon-Hash256
│       ├── abstract_5r_ascon_hash256_sfs_practical_collision.md
│       ├── figures/                              # technical_route.{png,pdf,tex}
│       ├── tables/                               # Comparison, complexity, experiments & trail
│       └── verification/                         # verify_collisions.py & collisions.json (7 pairs)
├── ripemd/                                       # RIPEMD results and verification scripts
│   ├── README.md
│   ├── verify_results.py
│   ├── ripemd128-64s-std-iv/                     # Theoretical attack on full RIPEMD-128 with the standard IV
│   ├── ripemd160-58s-fs/                         # Practical 58-step RIPEMD-160 free-start collision and verifier
│   └── ripemd128-64s-sfs/                        # First practical SFS collision on all 64 steps of RIPEMD-128
│       ├── abstract_64step_ripemd128_sfs_practical_collision.md
│       ├── figures/                              # ripemd128_64step_sfs_geometry.{png,pdf,tex}
│       ├── tables/                               # Comparison & complexity breakdown
│       └── verification/                         # verify_collisions.py, collisions.json (64- & 60-step pairs) & C cross-check
└── verify_all.py                                 # Unified top-level verification entrypoint
```

---

## Verify the Results

- [Full 64-step RIPEMD-128 with the standard IV (ZIP)](docs/reports/ripemd128-64s-std-iv/RIPEMD128_Full64_StdIV_PublicClaim_20261216.zip) · The package checks the reference implementation and compares six reported estimates with the birthday bound. It contains no standard-IV collision pair.
- [Download the 58-step RIPEMD-160 result package (ZIP)](docs/reports/ripemd160-58s-fs/ripemd160_58step_fs_only_website_package.zip)
- [40-round SHA-256 report (PDF)](docs/reports/sha256-40r-sfs/aimind_40r_sha256_sfs.pdf) · [Result package (ZIP)](docs/reports/sha256-40r-sfs/aimind_40r_sha256_sfs.zip)
- [First practical 3-round Monolith-64 compression function collision (ZIP)](docs/reports/monolith64-3r-comp/monolith64-3r-comp.zip)
- [First practical 3-round Monolith-64 sponge SFS collision (ZIP)](docs/reports/monolith64-3r-sponge-sfs/monolith64-3r-sponge-sfs.zip)
- [First practical 3-round Tip4 collisions in both fixed- and variable-length modes (ZIP)](docs/reports/tip4-3r-official-modes/tip4-3r-official-modes.zip)

Run the unified verifier from the repository root with Python 3.8+ (standard library only):

```bash
python3 -B verify_all.py
```

Or verify each algorithm or result independently:

```bash
# SHA-2 (40-round SHA-256 semi-free-start collision)
python3 -B sha2/sha256-40r-sfs/verification/verify_collisions.py

# SHA-3 (4-round SHA3-384; 6-round SHAKE128 theoretical collision attack survivor pair; archived SHA3-224 witness)
python3 -B sha3/verify_results.py

# ASCON (5- and 6-round Ascon-Hash256 SFS)
python3 -B ascon/verify_results.py

# RIPEMD (RIPEMD-128 SFS pairs, standard-IV reference checks and the RIPEMD-160 FS pair)
python3 -B ripemd/verify_results.py

# Monolith-64 & Tip4
python3 -B monolith/monolith64-3r-comp/verification/verify_collisions.py --markdown monolith/monolith64-3r-comp/abstract_3r_monolith64_compression_practical_collision.md
python3 -B monolith/monolith64-3r-sponge-sfs/verification/verify_collisions.py --markdown monolith/monolith64-3r-sponge-sfs/abstract_3r_monolith64_sponge_sfs_practical_collision.md
python3 -B tip4/tip4-3r-official-modes/verification/verify_collisions.py --markdown tip4/tip4-3r-official-modes/abstract_3r_tip4_official_modes_practical_collision.md
```

The full 8-gate suite of the archived SHA3-224 experiment (complexity models, connector and table checks) also needs `numpy`:

```bash
python3 -B sha3/sha3-224-6r/verify/verify_all.py
```
