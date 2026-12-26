**[Project Website](https://sduciphermind.github.io/CiphermindCryptanalysis/)** · **[中文说明](README.zh-CN.md)**

# <picture><source media="(prefers-color-scheme: dark)" srcset="docs/ciphermind-mark-on-dark.png"><img src="docs/ciphermind-mark.png" alt="" width="36" height="36"></picture> CipherMind Lab

**AI for Crypto**

## Repository Structure

| Directory | Research materials |
| :--- | :--- |
| [HashCollision](HashCollision/) | [RIPEMD](HashCollision/ripemd/) · [SHA-2](HashCollision/sha2/) · [SHA-3](HashCollision/sha3/) · [AES-192-DM](HashCollision/aes-192-dm/) · [Ascon](HashCollision/ascon/) · [Monolith-64](HashCollision/monolith/) · [Tip4](HashCollision/tip4/) |
| [BlockCipher](BlockCipher/) | [Full-round PRESENT-128 and PRESENT-80](BlockCipher/2026-3128.pdf) |
| [PQC](PQC/) | [Exact Euclidean CVP](PQC/exact-euclidean-cvp/) · [UOV](PQC/uov-ip-f4/) |
| [MathTheory](MathTheory/) | [Algebraic approximation under tilting](MathTheory/Hexagon-Tilting-Chi-Zhang.pdf) · [CY3 weight-monodromy](MathTheory/CY3-Weight-Monodromy.pdf) · [Lean materials](MathTheory/) |

[Website source](docs/) · [Verify the results](#verify-the-results)

---

## Post-Quantum Cryptography

| Target | Previous best (SOTA) | Improvement |
| :--- | :--- | :--- |
| [Exact Euclidean closest vector problem (CVP)](PQC/exact-euclidean-cvp/) | [Time 2<sup>n+o(n)</sup>](https://arxiv.org/pdf/1504.01995v2#page=21) | Reduced to 2<sup>0.776n+o(n)</sup> |
| [Estimated F4 matrix cost for UOV (uov-Ip)](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=uov-ip-f4) | [Direct PWXL at 2<sup>146</sup> gates](https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/UOV_Specification_R3.pdf) | 9.95 bits lower |

For CVP, n is the lattice rank. Both time bounds omit polynomial factors in the input bit length. [Paper (PDF)](PQC/exact-euclidean-cvp/Exact_CVP_0776.pdf) · [Numerical verification](PQC/exact-euclidean-cvp/#numerical-verification)

Under the paper's structural assumptions, the estimated F4 matrix cost is 2<sup>136.05</sup> gate equivalents in the RAM model. [Paper (PDF)](PQC/uov-ip-f4/sources/paper/main.pdf) · [Original release (ZIP)](PQC/uov-Ip_f4mq_release.zip)

---

<a id="target-algorithms--results"></a>

## Hash Function Security Analysis

### Full-Round Collisions

| Target | Previous best (SOTA) | Improvement |
| :--- | :--- | :--- |
| [Practical SFS collision on all 64 steps of RIPEMD-128](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ripemd128-64s-sfs) | [54 steps, practical collision](https://doi.org/10.46586/tosc.v2025.i2.16-33) | +10 steps |

### Round-Reduced Practical Collision

| Target | Previous best (SOTA) | Improvement |
| :--- | :--- | :--- |
| [First practical 58-step RIPEMD-160 FS collision](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=ripemd160-58s-fs) | [42 steps, practical semi-free-start collision](https://eprint.iacr.org/2025/1531) | +16 steps |
| [Practical 44-round SHA-256 SFS collision](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha256-44r-sfs) | [Concurrent 44/45-round SFS collision (Prof. Hongbo Yu et al., Tsinghua / Wishful Cryptanalysis)](https://github.com/DayanCryptoLab/WishfulCryptanalysis) | Independent QUAD-106 route (+1r over our 43r) |
| [First practical 43-round SHA-256 SFS collision](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha256-43r-sfs) | [39 rounds, practical semi-free-start collision](https://doi.org/10.1007/978-3-031-58716-0_6) | +4 rounds |
| [First practical 40-round SHA-512 SFS collision](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha512-40r-sfs) | [39 rounds, practical semi-free-start collision](https://doi.org/10.1007/978-3-662-48800-3_25) | +1 round |
| [First practical 4-round SHA3-384 collision](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-384-4r) | [3 rounds, practical collision](https://doi.org/10.1007/978-3-662-43933-3_12) | +1 round |
| [First practical fixed-IV collision on 8-round AES-192-DM](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=aes-192-dm-8r-fixed-iv) | [7-round practical fixed-IV collision](https://eprint.iacr.org/2026/1050) | +1 round |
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

## Block Cipher Security Analysis

[Spectral Puncturing: Statistical Theory and Key Recovery for Full-Round PRESENT](BlockCipher/2026-3128.pdf) · [IACR ePrint 2026/3128](https://eprint.iacr.org/2026/3128)

| Target | Previous best (SOTA) | Improvement |
| :--- | :--- | :--- |
| [Full-round (31-round) PRESENT-128 key recovery](BlockCipher/) | [30 rounds](https://doi.org/10.46586/tosc.v2026.i1.318-344) | 1 more round |
| [Full-round (31-round) PRESENT-80 key recovery](BlockCipher/) | [29 rounds](https://doi.org/10.1109/TIT.2024.3474701) | 2 more rounds |

---

## Theoretical Mathematics

| Research question | Known results | This work |
| :--- | :--- | :--- |
| [Same-dimensional algebraic approximation under tilting](MathTheory/Hexagon-Tilting-Chi-Zhang.pdf) | [Local approximation holds](https://arxiv.org/pdf/1303.5948#page=9) | [Candidate counterexample to global approximation (Lean 4 proof code)](MathTheory/Tilting-Obstruction-Lean.zip) |
| [Proof of the weight-monodromy conjecture for Calabi–Yau threefolds](MathTheory/CY3-Weight-Monodromy.pdf) | [Known for certain strictly semistable threefolds](https://doi.org/10.1155/S1073792804130250) | [Proposed proof for p > 5 (Lean 4 formalization material)](MathTheory/CY3-Weight-Monodromy-Lean-Materials.zip) |

The tilting draft addresses Conjecture 2.15 in Scholze’s survey and has not been peer-reviewed. Its Lean 4 archive includes the supplied proof-path change record; the existing formal result is conditional. The CY3 draft has not been peer-reviewed and cites external results [SR26] and [OAI26] for its general conclusion. Its ZIP contains theorem declarations, not a standalone Lean project. See [MathTheory](MathTheory/) for details.

---

## Verify the Results

The UOV package has a separate verifier. Run `python3 -X utf8 -B PQC/uov-ip-f4/verify/verify_all.py` with Python 3.10+ to check manuscript data, arithmetic and file integrity.

- [Full 64-step RIPEMD-128 with the standard IV (ZIP)](docs/reports/ripemd128-64s-std-iv/RIPEMD128_Full64_StdIV_PublicClaim_20261216.zip) · The package checks the reference implementation and compares six reported estimates with the birthday bound. It contains no standard-IV collision pair.
- [Download the 58-step RIPEMD-160 result package (ZIP)](docs/reports/ripemd160-58s-fs/ripemd160_58step_fs_only_website_package.zip)
- [44-round SHA-256 report (PDF)](docs/reports/sha256-44r-sfs/aimind_44r_sha256_sfs.pdf) · [Result package (ZIP)](docs/reports/sha256-44r-sfs/aimind_44r_sha256_sfs.zip)
- [43-round SHA-256 report (PDF)](docs/reports/sha256-43r-sfs/aimind_43r_sha256_sfs.pdf) · [Result package (ZIP)](docs/reports/sha256-43r-sfs/aimind_43r_sha256_sfs.zip)
- [40-round SHA-512 SFS & strict 512-bit FS collision result package (ZIP)](docs/reports/sha512-40r-sfs/aimind_40r_sha512_sfs.zip)
- [8-round AES-192-DM fixed-IV collision result package (ZIP)](docs/reports/aes-192-dm-8r-fixed-iv/aes_192_dm_practical_collision.zip)
- [First practical 3-round Monolith-64 compression function collision (ZIP)](docs/reports/monolith64-3r-comp/monolith64-3r-comp.zip)
- [First practical 3-round Monolith-64 sponge SFS collision (ZIP)](docs/reports/monolith64-3r-sponge-sfs/monolith64-3r-sponge-sfs.zip)
- [First practical 3-round Tip4 collisions in both fixed- and variable-length modes (ZIP)](docs/reports/tip4-3r-official-modes/tip4-3r-official-modes.zip)

From the repository root, run the hash verifiers and website path checks with Python 3.8+ and the standard library.

```bash
python3 -B verify_all.py
```

To check a single family or result, use the matching command below.

```bash
# SHA-2 (43- and 44-round SHA-256 SFS; 40-round SHA-512 SFS and strict 512-bit FS collisions)
python3 -B HashCollision/sha2/verify_results.py

# AES-192-DM (seven 7-round and 8-round practical fixed-IV collisions)
python3 -B HashCollision/aes-192-dm/verification/verify_collisions.py --markdown HashCollision/aes-192-dm/abstract_7r_8r_aes_192_dm_practical_collision.md

# SHA-3 (4-round SHA3-384; 6-round SHAKE128 theoretical collision attack survivor pair; archived SHA3-224 witness)
python3 -B HashCollision/sha3/verify_results.py

# ASCON (5- and 6-round Ascon-Hash256 SFS)
python3 -B HashCollision/ascon/verify_results.py

# RIPEMD (RIPEMD-128 SFS pairs, standard-IV reference checks and the RIPEMD-160 FS pair)
python3 -B HashCollision/ripemd/verify_results.py

# Monolith-64 & Tip4
python3 -B HashCollision/monolith/monolith64-3r-comp/verification/verify_collisions.py --markdown HashCollision/monolith/monolith64-3r-comp/abstract_3r_monolith64_compression_practical_collision.md
python3 -B HashCollision/monolith/monolith64-3r-sponge-sfs/verification/verify_collisions.py --markdown HashCollision/monolith/monolith64-3r-sponge-sfs/abstract_3r_monolith64_sponge_sfs_practical_collision.md
python3 -B HashCollision/tip4/tip4-3r-official-modes/verification/verify_collisions.py --markdown HashCollision/tip4/tip4-3r-official-modes/abstract_3r_tip4_official_modes_practical_collision.md
```

The full 8-gate suite of the archived SHA3-224 experiment (complexity models, connector and table checks) also needs `numpy`.

```bash
python3 -B HashCollision/sha3/sha3-224-6r/verify/verify_all.py
```
