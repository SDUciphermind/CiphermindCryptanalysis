**[Project Website](https://sduciphermind.github.io/CiphermindCryptanalysis/)** · **[中文说明](README.zh-CN.md)**

# CiphermindCryptanalysis

**AI-Assisted Cryptanalysis of Hash Functions**

**CipherMind**

Independently checkable practical cryptanalysis results, collision witnesses, technical routes, tables, and standalone verification scripts for **SHA-3** and **ASCON**.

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
└── verify_all.py                                 # Unified top-level verification entrypoint
```

---

## Target Algorithms & Results

| Algorithm | Result | Attack Model | Key Highlight | Full Report | Technical Route | Verifier |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **SHA-3** | **4-Round SHA3-384** | Classical Fixed-IV Collision (2 padded blocks, 384-bit digest) | ≈ 2³⁹·⁹ perm. equiv. (1660-bit, 13.50 s); 4× 207-byte pairs in 20.29 s | [Report](sha3/sha3-384-4r/abstract_4r_sha3_384_practical_collision.md) | [technical_route.png](sha3/sha3-384-4r/figures/technical_route.png) | [verify_collisions.py](sha3/sha3-384-4r/verification/verify_collisions.py) |
| **SHA-3** | **6-Round SHAKE128 Theoretical Collision Attack** | Classical Collision, cost estimate (one 1338-bit block, 256-bit digest) | 2⁷⁹·⁷⁰ 6r evaluations (vs. 2¹²¹ [TSGWGX26], 2¹²³·⁵ [GLST22]); 2⁸⁰·⁹² with no early abort; 2⁸⁴·²⁰–2⁸⁴·⁵³ wall-clock calibrated; no complete collision, survivor witness only | [Report](sha3/shake128-6r/abstract_6r_shake128_d256_collision_cost.md) | [technical_route.svg](sha3/shake128-6r/figures/technical_route.svg) | [verify_survivor_pair.py](sha3/shake128-6r/verification/verify_survivor_pair.py) |
| **ASCON** | **6-Round Ascon-Hash256 (SFS)** | Semi-Free-Start Collision (NIST `p[6]` & prefix-6, 256-bit digest) | 6 witnesses (8 message forms incl. 2× 15 B); ≈ 2⁴³·¹⁵ `p[6]`-eq (vs. 2⁴⁵·³⁰ baseline); 3 new pairs in 480.49 s on 2 GPUs | [Report](ascon/6r-ascon-hash256-sfs/abstract_6r_ascon_hash256_sfs_practical_collision.md) | [technical_route.png](ascon/6r-ascon-hash256-sfs/figures/technical_route.png) | [verify_collisions.py](ascon/6r-ascon-hash256-sfs/verification/verify_collisions.py) |
| **ASCON** | **5-Round Ascon-Hash256 (SFS)** | Semi-Free-Start Collision (2×64-bit blocks, 256-bit digest) | 7 complete pairs (1.2 s first-5 / 14.6 s NIST last-5 on 1× RTX PRO 6000); GAD 2⁸⁵ → 2⁶⁹ | [Report](ascon/5r-ascon-hash256-sfs/abstract_5r_ascon_hash256_sfs_practical_collision.md) | [technical_route.png](ascon/5r-ascon-hash256-sfs/figures/technical_route.png) | [verify_collisions.py](ascon/5r-ascon-hash256-sfs/verification/verify_collisions.py) |
| **ASCON** | **5-Round Ascon-Hash256 (FS)** | Free-Start Collision (256-bit digest) | Nominal work 2²² (vs. 2⁴¹); 20 pairs in 0.181 s, 37 distinct pairs total | [Report](ascon/5r-ascon-hash256-fs/abstract_5r_ascon_hash256_fs_practical_collision.md) | [technical_route.png](ascon/5r-ascon-hash256-fs/figures/technical_route.png) | [verify_collisions.py](ascon/5r-ascon-hash256-fs/verification/verify_collisions.py) |

---

## Verify the Results

Run the unified verifier from the repository root with Python 3.8+ (standard library only):

```bash
python3 -B verify_all.py
```

Or verify each algorithm or result independently:

```bash
# SHA-3 (4-round SHA3-384; 6-round SHAKE128 theoretical collision attack survivor pair)
python3 -B sha3/verify_results.py

# ASCON (6-round Ascon-Hash256 SFS; 5-round SFS & FS)
python3 -B ascon/verify_results.py
```
