# RIPEMD

Archived practical cryptanalysis results, technical routes, tables, and standalone verification scripts for **RIPEMD-128** and **RIPEMD-160**.

## Archived Cases

| Case | Target | Model | Highlights | Report | Technical Route |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`ripemd128-64s-sfs/`](ripemd128-64s-sfs/) | Full-round (64-step) RIPEMD-128 compression function | Semi-Free-Start (SFS) collision, one 512-bit block, 128-bit output | First practical full-round SFS collision: 2⁴⁹·⁵⁴ compression equivalents (vs. 2⁶¹·⁸⁸ [LP13]), 1 pair in 2.68 h on 8 CPU nodes (438 threads); 60-step pair 2⁴⁵·³³ (vs. 2⁵⁷·⁸⁸ [LP13]) in 43.3 min | [Report](ripemd128-64s-sfs/abstract_64step_ripemd128_sfs_practical_collision.md) | [ripemd128_64step_sfs_geometry.png](ripemd128-64s-sfs/figures/ripemd128_64step_sfs_geometry.png) |
| [`ripemd160-58s-fs/`](ripemd160-58s-fs/) | First 58 steps of RIPEMD-160 | Free-start (FS) collision, one 512-bit block, 160-bit output | Verified collision pair, 16 more steps than the previous 42-step practical semi-free-start result | [Report](ripemd160-58s-fs/abstract_58step_ripemd160_fs_practical_collision.md) · [Download ZIP](../docs/reports/ripemd160-58s-fs/ripemd160_58step_fs_only_website_package.zip) | [Figure](ripemd160-58s-fs/figures/ripemd160_58step_fs_geometry.png) |

## Verify

```bash
python3 -B ripemd/verify_results.py
```

`verify_collisions.py` checks the 8 official RIPEMD-128 test vectors, the representative 64-step pair parsed from the report, and every pair in `verification/collisions.json`. `verify_dobbertin_1996_ref.c` is an independent C cross-check built on the classic 1996 Dobbertin–Bosselaers–Preneel reference macros.
