# 44-round SHA-512 semi-free-start collisions

Two practical collision pairs for the first 44 rounds of the SHA-512 compression function are recorded in [collisions.json](verification/collisions.json). Each pair has a shared 512-bit chaining value and two distinct 1,024-bit message blocks. All 512 output bits agree after the standard SHA-512 feed-forward. The pairs were contributed in [PR #9](https://github.com/SDUciphermind/CiphermindCryptanalysis/pull/9).

The previous practical semi-free-start result on full-output SHA-512 reached [39 rounds](https://doi.org/10.1007/978-3-662-48800-3_25); these pairs extend that round count by five. This is a compression-function semi-free-start result, with a chosen shared chaining value.

Run the standalone verifier with Python 3.8 or later:

```bash
python -B verification/verify_collisions.py
```

The [verifier](verification/verify_collisions.py) checks its 80-round SHA-512 implementation against `hashlib.sha512`, then checks both pairs against the claimed full 512-bit 44-round output. The [website result page](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha512-44r-sfs) displays the same vectors in English and Chinese.
