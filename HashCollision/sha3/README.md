# SHA-3

Archived practical cryptanalysis results, technical routes, tables, and standalone verification scripts for reduced-round **SHA-3**.

## Current reports

[6-round SHA3-224](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-224-6r) · [6-round SHA3-256](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha3-256-6r)

The SHA3-224 files below preserve an earlier experiment with its own verification scripts.

## Archived Cases

| Case | Target | Model | Highlights | Report | Technical Route |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`sha3-384-4r/`](sha3-384-4r/) | 4-round SHA3-384 (rounds 0–3) | Classical fixed-IV, 2 padded blocks, full 384-bit digest | ≈ 2³⁹·⁹ perm. equiv. (1660-bit, 13.50 s); 4× 207-byte pairs in 20.29 s | [Report](sha3-384-4r/abstract_4r_sha3_384_practical_collision.md) | [technical_route.png](sha3-384-4r/figures/technical_route.png) |
| [`shake128-6r/`](shake128-6r/) | 6-round SHAKE128 theoretical collision attack, full 256-bit digest | Collision attack (cost estimate), one 1338-bit block | 2⁷⁹·⁷⁰ 6r evaluations (vs. 2¹²¹ [TSGWGX26]); 2⁸⁰·⁹² with no early abort; no complete collision, early-abort survivor witness only | [Report](shake128-6r/abstract_6r_shake128_d256_collision_cost.md) | [technical_route.svg](shake128-6r/figures/technical_route.svg) |
| [`sha3-224-6r/`](sha3-224-6r/) | 6-round SHA3-224 theoretical collision attack, full 224-bit digest | Collision attack (cost estimate), one 143-byte block | 2⁸⁶·²³ 6r evaluations at 39.35% success (previous classical full collisions: 5 rounds, practical [GLL+20]); all steps 2⁹⁴·⁰⁹ (Model A [GLST22]), 2⁹⁶·⁵⁷ on one CPU core; no complete collision, verified round-3 witness messages only | [Report](sha3-224-6r/abstract_sha3_224_6r_full_collision.md) | [fig1_sha3_224_6r_attack_overview.png](sha3-224-6r/figures/fig1_sha3_224_6r_attack_overview.png) |

## Verify

```bash
python3 -B HashCollision/sha3/verify_results.py
```

The full 8-gate suite of `sha3-224-6r/` also needs `numpy`:

```bash
python3 -B HashCollision/sha3/sha3-224-6r/verify/verify_all.py
```
