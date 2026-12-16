# RIPEMD

Practical and theoretical results for **RIPEMD-128** and **RIPEMD-160**, with supporting data and verification scripts.

## Archived Cases

| Case | Target | Model | Highlights | Report | Technical Route |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`ripemd128-64s-std-iv/`](ripemd128-64s-std-iv/) | Full 64-step RIPEMD-128 hash function | Theoretical collision with the standard IV and padding | Estimated 2<sup>61.51</sup> compression evaluations with unrestricted memory, 2.49 bits below the birthday bound | [Summary](ripemd128-64s-std-iv/WEB_CARD_SUMMARY.md) · [Download ZIP](../../docs/reports/ripemd128-64s-std-iv/RIPEMD128_Full64_StdIV_PublicClaim_20261216.zip) | [Overview](ripemd128-64s-std-iv/README.md) |
| [`ripemd128-64s-sfs/`](ripemd128-64s-sfs/) | Full-round (64-step) RIPEMD-128 compression function | Semi-Free-Start (SFS) collision, one 512-bit block, 128-bit output | First practical full-round SFS collision: 2⁴⁹·⁵⁴ compression equivalents (vs. 2⁶¹·⁸⁸ [LP13]), 1 pair in 2.68 h on 8 CPU nodes (438 threads); 60-step pair 2⁴⁵·³³ (vs. 2⁵⁷·⁸⁸ [LP13]) in 43.3 min | [Report](ripemd128-64s-sfs/abstract_64step_ripemd128_sfs_practical_collision.md) | [ripemd128_64step_sfs_geometry.png](ripemd128-64s-sfs/figures/ripemd128_64step_sfs_geometry.png) |
| [`ripemd160-58s-fs/`](ripemd160-58s-fs/) | First 58 steps of RIPEMD-160 | Free-start (FS) collision, one 512-bit block, 160-bit output | Verified collision pair, 16 more steps than the previous 42-step practical semi-free-start result | [Report](ripemd160-58s-fs/abstract_58step_ripemd160_fs_practical_collision.md) · [Download ZIP](../../docs/reports/ripemd160-58s-fs/ripemd160_58step_fs_only_website_package.zip) | [Figure](ripemd160-58s-fs/figures/ripemd160_58step_fs_geometry.png) |

## Verify

```bash
python3 -B HashCollision/ripemd/verify_results.py
```

For the standard-IV result, `ripemd128-64s-std-iv/verify/verify_all.py` checks nine test vectors and confirms that all six reported exponents are below 64. The package does not derive these estimates or supply a standard-IV collision pair.

`verify_collisions.py` checks the 8 official RIPEMD-128 test vectors, the representative 64-step pair parsed from the report, and every pair in `verification/collisions.json`. `verify_dobbertin_1996_ref.c` is an independent C cross-check built on the classic 1996 Dobbertin–Bosselaers–Preneel reference macros.
