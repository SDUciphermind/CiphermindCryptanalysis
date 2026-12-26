# Table 3. Experimental validation

[Main report](../abstract_44r_sha256_sfs_practical_collision.md) · [Cost breakdown](complexity_breakdown.md) · [Round data](trail_comparison.md)

## Run on a single NVIDIA GeForce RTX 3060 GPU

| Component | Parameter or sample | Observed result |
| --- | --- | --- |
| Schedule | No-interior-zero `QUAD-106`, $p=5, e=29, q=14, k=31$ | $\Delta W_{13}=+8$, $\Delta W_{12}=\texttt{0xeffe0001}$, $\Delta W_{11}=-2^{21}$, $\Delta W_{10}=\texttt{0xeefc2008}$, $\mathrm{SUM}=100.19/128$ |
| Stage 1A (SWAR DP) | Branchless 16-state SWAR + `unfold4_x2` + `W14LOOP` + online parity | `554.6M S_14/s`, `dp13=1.143B`, `t13=19.40B` (`434.8 s`) |
| Stage 1B–1D (`W[12..10]`) | `W[12]` `pin_carry` + exact `W[11]` & `W[10]` parity DP | `t12=995.1M` $\to$ `t11=59.63M` $\to$ `1,080` quadruple closures (`266.5 s`) |
| Stage 2–4B (Cascade & tail) | $\Delta W_9=\texttt{0xcbc36880}$ (`hw=13`), Tier-2 `dim19=22`, `90` `W[19]` survs/leaf | `82` `EQ-A` roots $\to$ `74` Mega-Leaves, $19.49\times 10^{12}$ ($2^{44.15}$) equiv tail trials (`37.5 s`) |
| Live GPU total | `crack_44r_p5_QUAD_rtx3060.py` on 1 RTX 3060 (8 GB VRAM) | Colliding 44-round pair found in **738.811 s** (`12m 19s`, peak VRAM `< 0.6 GiB`) |
| Independent audit | Standalone zero-import FIPS 180-4 Space-3 audit (with 1-bit flip controls) | [Pass](../evidence/blind_audit_report_r44.md) |

## Direct checks on the supplied pair

| Check | Result |
| --- | --- |
| Input | 1 common 256-bit chaining value and 2 distinct 512-bit blocks |
| Block comparison | Words 0 to 4 agree. Words 5 to 15 differ (11 distinct words). |
| Message schedule | 27 of the 44 expanded words agree, including all 14 words in rounds 30 to 43 and all 8 words in rounds 21 to 28. |
| Working state | The two states differ after every round from 5 through 28. All 8 words agree after round 29 and remain equal through round 43. |
| XOR weights | 170 bits across $W$, 197 across the updated $a$ values and 216 across the updated $e$ values (modular $W$ weight: 193) |
| Feed-forward | Both 44-round computations give the [displayed 256-bit output](../abstract_44r_sha256_sfs_practical_collision.md). |
| One extra round | $W_{44}$ differs by `11002000` under XOR (`f1002000` mod $2^{32}$). The two 45-round compression outputs differ. |

**Final working state before feed-forward ($S_{44}$)**

```text
6e854fec ec10cec7 1dba9448 75be8514 fb2b9e68 ff241da1 e26336f7 d00d956c
```

## Reproduce the checks

Extract the package and run these commands from the directory containing `README.md`. Both programs use the Python standard library only (Python 3.8 or later).

```bash
python verification/verify_collisions.py
python -I -B evidence/verify_r44_independent.py
```

The [first program](../verification/verify_collisions.py) uses fixed round constants from [[FIPS]](../abstract_44r_sha256_sfs_practical_collision.md#ref-fips) and checks its full 64-round calculation on three standard-IV inputs against Python's `hashlib`. It then verifies the [JSON file](../evidence/R44_CASCADE_COLLISION_WITNESS.json) SHA-256, each hexadecimal field in the main Markdown, the round-by-round state history, and the 45-round divergence boundary.

The [independent program](../evidence/verify_r44_independent.py) derives all 44 round constants from exact integer cube roots of the first 44 primes with zero external imports. Both programs print the exact same 256-bit common output `7590933fc32a5d6ade348abb09dcf7c3bba4e3dd716d7de1bb63ca6f78e577b7`.
