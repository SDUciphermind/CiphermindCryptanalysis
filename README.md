**[Project Website](https://sduciphermind.github.io/CiphermindCryptanalysis/)** · **[中文说明](README.zh-CN.md)**

# CiphermindCryptanalysis

**AI-Assisted Cryptanalysis of Hash Functions**

**CipherMind**

Independently checkable practical cryptanalysis results, collision witnesses, technical routes, tables, and standalone verification scripts for **SHA-3**, **ASCON** and **RIPEMD-128**.

[Website Source](docs/) · [Repository Structure](#repository-structure) · [Target Algorithms & Results](#target-algorithms--results) · [Verify the Results](#verify-the-results)

---

## Repository Structure

```text
CiphermindCryptanalysis/
├── docs/                                         # Static project website
├── sha3/                                         # SHA-3 practical cryptanalysis results & verifier
│   ├── README.md
│   ├── verify_results.py
│   ├── sha3-384-4r/                              # First practical collisions on 4-round SHA3-384
│   │   ├── abstract_4r_sha3_384_practical_collision.md
│   │   ├── figures/                              # technical_route.{png,pdf,tex}, trail_comparison.*
│   │   ├── tables/                               # Comparison, complexity, total time, experiments & trail
│   │   ├── references/                           # Baseline reference data
│   │   └── verification/                         # verify_collisions.py & collisions.json
│   ├── sha3-224-6r/                              # 6-round SHA3-224 theoretical collision attack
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
│   ├── 5r-ascon-hash256-sfs/                     # First practical 5-round SFS collisions for Ascon-Hash256
│   │   ├── abstract_5r_ascon_hash256_sfs_practical_collision.md
│   │   ├── figures/                              # technical_route.{png,pdf,tex}
│   │   ├── tables/                               # Comparison, complexity, experiments & trail
│   │   └── verification/                         # verify_collisions.py & collisions.json (7 pairs)
│   └── 5r-ascon-hash256-fs/                      # First practical 5-round FS collisions for Ascon-Hash256
│       ├── abstract_5r_ascon_hash256_fs_practical_collision.md
│       ├── figures/                              # technical_route.{png,pdf,tex}
│       ├── tables/                               # Comparison, complexity, experiments & trail
│       └── verification/                         # verify_collisions.py & fs_collisions.json (37 pairs)
├── ripemd/                                       # RIPEMD practical cryptanalysis results & verifier
│   ├── README.md
│   ├── verify_results.py
│   └── ripemd128-64s-sfs/                        # First practical SFS collision on full-round RIPEMD-128
│       ├── abstract_64step_ripemd128_sfs_practical_collision.md
│       ├── figures/                              # ripemd128_64step_sfs_geometry.{png,pdf,tex}
│       ├── tables/                               # Comparison & complexity breakdown
│       └── verification/                         # verify_collisions.py, collisions.json (64- & 60-step pairs) & C cross-check
└── verify_all.py                                 # Unified top-level verification entrypoint
```

---

## Target Algorithms & Results

| Algorithm | Result | Attack Model | Key Highlight | Full Report | Technical Route | Verifier |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **SHA-3** | **4-Round SHA3-384** | Classical Fixed-IV Collision (2 padded blocks, 384-bit digest) | ≈ 2³⁹·⁹ perm. equiv. (1660-bit, 13.50 s); 4× 207-byte pairs in 20.29 s | [Report](sha3/sha3-384-4r/abstract_4r_sha3_384_practical_collision.md) | [technical_route.png](sha3/sha3-384-4r/figures/technical_route.png) | [verify_collisions.py](sha3/sha3-384-4r/verification/verify_collisions.py) |
| **SHA-3** | **6-Round SHAKE128 Theoretical Collision Attack** | Classical Collision, cost estimate (one 1338-bit block, 256-bit digest) | 2⁷⁹·⁷⁰ 6r evaluations (vs. 2¹²¹ [TSGWGX26], 2¹²³·⁵ [GLST22]); 2⁸⁰·⁹² with no early abort; 2⁸⁴·²⁰–2⁸⁴·⁵³ wall-clock calibrated; no complete collision, survivor witness only | [Report](sha3/shake128-6r/abstract_6r_shake128_d256_collision_cost.md) | [technical_route.svg](sha3/shake128-6r/figures/technical_route.svg) | [verify_survivor_pair.py](sha3/shake128-6r/verification/verify_survivor_pair.py) |
| **SHA-3** | **6-Round SHA3-224 Theoretical Collision Attack** | Classical Collision, cost estimate (one 143-byte block, 224-bit digest) | First classical full-digest collision attack on 6 rounds: 2⁸⁶·²³ 6r evaluations at 39.35% success (previous classical full collisions: 5 rounds, practical [GLL+20]; +1 round), below the 2¹¹² birthday bound; all steps 2⁹⁴·⁰⁹ in bit-operation Model A [GLST22], 2⁹⁶·⁵⁷ on one CPU core; no complete collision, verified round-3 witness messages only | [Report](sha3/sha3-224-6r/abstract_sha3_224_6r_full_collision.md) | [fig1_sha3_224_6r_attack_overview.png](sha3/sha3-224-6r/figures/fig1_sha3_224_6r_attack_overview.png) | [verify_witness.py](sha3/sha3-224-6r/verify/verify_witness.py) |
| **ASCON** | **6-Round Ascon-Hash256 (SFS)** | Semi-Free-Start Collision (NIST `p[6]` & prefix-6, 256-bit digest) | 6 witnesses (8 message forms incl. 2× 15 B); ≈ 2⁴³·¹⁵ `p[6]`-eq (vs. 2⁴⁵·³⁰ baseline); 3 new pairs in 480.49 s on 2 GPUs | [Report](ascon/6r-ascon-hash256-sfs/abstract_6r_ascon_hash256_sfs_practical_collision.md) | [technical_route.png](ascon/6r-ascon-hash256-sfs/figures/technical_route.png) | [verify_collisions.py](ascon/6r-ascon-hash256-sfs/verification/verify_collisions.py) |
| **ASCON** | **5-Round Ascon-Hash256 (SFS)** | Semi-Free-Start Collision (2×64-bit blocks, 256-bit digest) | 7 complete pairs (1.2 s first-5 / 14.6 s NIST last-5 on 1× RTX PRO 6000); GAD 2⁸⁵ → 2⁶⁹ | [Report](ascon/5r-ascon-hash256-sfs/abstract_5r_ascon_hash256_sfs_practical_collision.md) | [technical_route.png](ascon/5r-ascon-hash256-sfs/figures/technical_route.png) | [verify_collisions.py](ascon/5r-ascon-hash256-sfs/verification/verify_collisions.py) |
| **ASCON** | **5-Round Ascon-Hash256 (FS)** | Free-Start Collision (256-bit digest) | Nominal work 2²² (vs. 2⁴¹); 20 pairs in 0.181 s, 37 distinct pairs total | [Report](ascon/5r-ascon-hash256-fs/abstract_5r_ascon_hash256_fs_practical_collision.md) | [technical_route.png](ascon/5r-ascon-hash256-fs/figures/technical_route.png) | [verify_collisions.py](ascon/5r-ascon-hash256-fs/verification/verify_collisions.py) |
| **RIPEMD** | **Full-Round RIPEMD-128 (SFS)** | Semi-Free-Start Collision (64-step compression function, one 512-bit block, 128-bit output) | First practical full-round SFS collision: 2⁴⁹·⁵⁴ compression equivalents (vs. 2⁶¹·⁸⁸ [LP13]), 1 pair in 2.68 h on 8 CPU nodes; 60-step pair 2⁴⁵·³³ (vs. 2⁵⁷·⁸⁸ [LP13]) in 43.3 min | [Report](ripemd/ripemd128-64s-sfs/abstract_64step_ripemd128_sfs_practical_collision.md) | [ripemd128_64step_sfs_geometry.png](ripemd/ripemd128-64s-sfs/figures/ripemd128_64step_sfs_geometry.png) | [verify_collisions.py](ripemd/ripemd128-64s-sfs/verification/verify_collisions.py) |

---

## Verify the Results

Run the unified verifier from the repository root with Python 3.8+ (standard library only):

```bash
python3 -B verify_all.py
```

Or verify each algorithm or result independently:

```bash
# SHA-3 (4-round SHA3-384; 6-round SHAKE128 theoretical collision attack survivor pair; 6-round SHA3-224 witness)
python3 -B sha3/verify_results.py

# ASCON (6-round Ascon-Hash256 SFS; 5-round SFS & FS)
python3 -B ascon/verify_results.py

# RIPEMD (full-round RIPEMD-128 SFS; 60-step pair)
python3 -B ripemd/verify_results.py
```

The full 8-gate suite of the 6-round SHA3-224 result (complexity models, connector and table checks) also needs `numpy`:

```bash
python3 -B sha3/sha3-224-6r/verify/verify_all.py
```
