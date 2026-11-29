# ASCON

Archived practical cryptanalysis results, technical routes, tables, and standalone verification scripts for reduced-round **ASCON**.

## Archived Cases

| Case | Target | Model | Highlights | Report | Technical Route |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`6r-ascon-hash256-sfs/`](6r-ascon-hash256-sfs/) | 6-round Ascon-Hash256 | Semi-Free-Start (SFS) collision, 256-bit digest | 6 witnesses (8 message forms incl. 2× 15 B); ≈ 2⁴³·¹⁵ `p[6]`-eq (vs. 2⁴⁵·³⁰ baseline); 3 new pairs in 480.49 s on 2 GPUs | [Report](6r-ascon-hash256-sfs/abstract_6r_ascon_hash256_sfs_practical_collision.md) | [technical_route.png](6r-ascon-hash256-sfs/figures/technical_route.png) |
| [`5r-ascon-hash256-sfs/`](5r-ascon-hash256-sfs/) | 5-round Ascon-Hash256 | Semi-Free-Start (SFS) collision, 256-bit digest | 7 complete pairs (1.2 s first-5 / 14.6 s NIST last-5); GAD 2⁸⁵ → 2⁶⁹ | [Report](5r-ascon-hash256-sfs/abstract_5r_ascon_hash256_sfs_practical_collision.md) | [technical_route.png](5r-ascon-hash256-sfs/figures/technical_route.png) |
| [`5r-ascon-hash256-fs/`](5r-ascon-hash256-fs/) | 5-round Ascon-Hash256 | Free-Start (FS) collision, 256-bit digest | Nominal 2²² (vs. 2⁴¹); 20 pairs in 0.181 s, 37 distinct pairs total | [Report](5r-ascon-hash256-fs/abstract_5r_ascon_hash256_fs_practical_collision.md) | [technical_route.png](5r-ascon-hash256-fs/figures/technical_route.png) |

## Verify

```bash
python3 -B ascon/verify_results.py
```
