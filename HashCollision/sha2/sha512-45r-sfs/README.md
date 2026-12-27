# 45-round SHA-512 semi-free-start collision

This result gives one practical semi-free-start collision for the first 45 rounds of the SHA-512 compression function. Two distinct 1,024-bit message blocks share one chosen 512-bit chaining value and produce the same full 512-bit output after the standard feed-forward. The pair was submitted in [PR #11](https://github.com/SDUciphermind/CiphermindCryptanalysis/pull/11).

Relative to the previous [39-round practical semi-free-start collision](https://doi.org/10.1007/978-3-662-48800-3_25) baseline, this pair adds six rounds. It is a round-reduced compression-function result with a chosen common chaining value.

The [collision data](verification/collisions.json) and [standalone verifier](verification/verify_collisions.py) can be checked with Python 3.8 or later:

```bash
python -B verification/verify_collisions.py
```

The verifier checks its standard 80-round SHA-512 implementation against `hashlib.sha512` and then checks the distinct message blocks, shared chaining value, and claimed full 512-bit 45-round output. The [website report](https://sduciphermind.github.io/CiphermindCryptanalysis/report.html?id=sha512-45r-sfs) displays this one pair separately from the 44-round result.
