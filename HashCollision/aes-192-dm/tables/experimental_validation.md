# Experimental Validation and Forged Collision Instances

All multi-threaded collision searches were executed on a single server equipped with Dual Intel Xeon Platinum 8558P processors using 64 threads (`C++17`, `AES-NI`/`VAES-512`, measured throughput $9.345\times 10^{9}$ 8-round AES-192 evaluations/s across 64 threads).

## Table A: Local inbound/outbound slice audits vs. model predictions

Before running full collision searches, Python reference slice audits checked inbound key generation, unordered-pair deduplication, and round-3 outbound filtering directly against standard FIPS-197 [[FIPS197]](../abstract_7r_8r_aes_192_dm_practical_collision.md#ref-fips197).

| Stage & target | Outer checks tested | Model yield / check | Observed yield / check (total keys) | FIPS-197 keys audited (mismatches) | Observed duplicate or swapped pairs |
| --- | ---: | ---: | --- | --- | ---: |
| 8-round `D1` (SHA-256 IV) | $400,016$ | $1.0000$ | $0.9907$ ($396,288$ keys) | $16,369$ ($0$) | $0$ |
| 8-round `D2` (SHA-256 IV pair) | $2,000,000$ | $0.03125$ ($2^{-5}$) | $0.03533$ ($70,656$ keys) | $11,188$ ($0$) | $0$ |
| 7-round `D1` (SHA-256 IV) | $100,000$ | $1.0000$ | $0.9011$ ($90,112$ keys) | $5,436$ ($0$) | $0$ |
| 7-round `D2` (SHA-256 IV pair) | $1,000,000$ | $0.00100$ ($2^{-9.97}$) | $0.001008$ ($1,008$ keys from $63$ hits) | $1,008$ ($0$) | $0$ |

*Note:* Fixing the canonical representative of $w_5[1] \in \mathrm{DDT}[b][2b]$ in `D1` (where $H_{\mathrm{in}} = H'_{\mathrm{in}}$) eliminates branch-swapped duplicates $(M, M') \leftrightarrow (M', M)$ unconditionally; in `D2`, $H_1 \ne H'_1$ already fixes branch orientation.

## Table B: Complete forged fixed-IV AES-192-DM collision runs (7 instances)

All 7 complete collisions are stored in [`../verification/collisions.json`](../verification/collisions.json) and verified bit-for-bit by [`../verification/verify_collisions.py`](../verification/verify_collisions.py). Standard zero IV denotes $IV = 0^{128}$; `SHA-256 IV` denotes `6a09e667bb67ae853c6ef372a54ff53a`; `+ ASCII prefix` prepends two identical 24-byte blocks encoding `"CipherMind_2026_AES_DM_Verified!"` padded with 16 ASCII spaces (`0x20`).

| Instance ID | Rounds | Message blocks (bytes) | Fixed IV & prefix setting | Total inner trials | Wall-clock time (64T) | Runtime table memory | Common 128-bit digest |
| --- | ---: | --- | --- | ---: | ---: | --- | --- |
| `8r_aes192_dm_2block_zeroiv` | 8 | $2$ ($48\text{ B}$) | $IV = 0^{128}$ | $519,693,312$ ($2^{28.95}$) | $11.52\text{ s}$ | $0\text{ B}$ | `7fa8050bb6a6ec5010f8c28ac7c2d52b` |
| `8r_aes192_dm_2block_sha256iv` | 8 | $2$ ($48\text{ B}$) | `SHA-256 IV` | $1,004,249,088$ ($2^{29.90}$) | $19.21\text{ s}$ | $0\text{ B}$ | `7130e6aaa8ed7449d18ed0e1111b337d` |
| `8r_aes192_dm_4block_zeroiv_ascii_prefix` | 8 | $4$ ($96\text{ B}$) | $IV = 0^{128}$ + ASCII prefix | $828,320,768$ ($2^{29.63}$) | $20.47\text{ s}$ | $0\text{ B}$ | `6bb64c675f50c24ad2efcef3ca33085a` |
| `8r_aes192_dm_4block_sha256iv_ascii_prefix` | 8 | $4$ ($96\text{ B}$) | `SHA-256 IV` + ASCII prefix | $2,051,351,552$ ($2^{30.93}$) | $50.36\text{ s}$ | $0\text{ B}$ | `6098ddc1b3120c466eb2bc6c4a5b1bd9` |
| `7r_aes192_dm_2block_zeroiv` | 7 | $2$ ($48\text{ B}$) | $IV = 0^{128}$ | $5,806,735,248$ ($2^{32.43}$) | $164.41\text{ s}$ | $4.375\text{ MiB}$ LUTs | `f526aa55755b70d0cc9c4be8e242f0c1` |
| `7r_aes192_dm_2block_sha256iv` | 7 | $2$ ($48\text{ B}$) | `SHA-256 IV` | $2,885,408,688$ ($2^{31.43}$) | $301.12\text{ s}$ | $4.375\text{ MiB}$ LUTs | `79080ff19b1319edff960697d49daa94` |
| `7r_aes192_dm_4block_sha256iv_ascii_prefix` | 7 | $4$ ($96\text{ B}$) | `SHA-256 IV` + ASCII prefix | $1,442,000,848$ ($2^{30.43}$) | $78.65\text{ s}$ | $4.375\text{ MiB}$ LUTs | `d2468a172bbb42c1e3cfc069c69cb3c7` |

*Note:* Individual wall-clock runtimes reflect single-run geometric waiting times around the expected work ($2^{30.64}$ AES-8r and $2^{36.31}$ AES-7r); for 7-round `D2`, each logged outer check evaluates the batched inner `Check-B` expansion across up to $16$ $(r_0, w_2[2])$ key completions.
