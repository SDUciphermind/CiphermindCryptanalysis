# SHA-3

Archived practical cryptanalysis results, technical routes, tables, and standalone verification scripts for reduced-round **SHA-3**.

## Archived Cases

| Case | Target | Model | Highlights | Report | Technical Route |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`sha3-384-4r/`](sha3-384-4r/) | 4-round SHA3-384 (rounds 0–3) | Classical fixed-IV, 2 padded blocks, full 384-bit digest | ≈ 2³⁹·⁹ perm. equiv. (1660-bit, 13.50 s); 4× 207-byte pairs in 20.29 s | [Report](sha3-384-4r/abstract_4r_sha3_384_practical_collision.md) | [technical_route.png](sha3-384-4r/figures/technical_route.png) |

## Verify

```bash
python3 -B sha3/verify_results.py
```
