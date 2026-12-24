# Table 3. Experimental validation

[Main report](../abstract_43r_sha256_sfs_practical_collision.md) · [Cost breakdown](complexity_breakdown.md) · [Round data](trail_comparison.md)

## Run on a single NVIDIA GeForce RTX 3060 GPU

| Component | Parameter or sample | Observed result |
| --- | --- | --- |
| Schedule | Shift-invariant $p=4, e=28, q=14, k=31$, `NUCLEAR_43r_p4_C22` | $\Delta W_{12}=\texttt{0x615d13a4}$, $\Delta W_{11}=-4$, $\Delta W_{10}=\texttt{0x77ff0000}$, $\mathrm{SUM}=73.95/96$ |
| Register Carry-DP | 160-state exact bit-DP (20 B/thread), free $(E_{16}+c)$ rotations | $500\text{M}\text{--}1.01\text{B}\,S_{13}/\text{s}$, 1,960 closures, 1,587 `EQ-A` roots |
| Backward cascade | 4 acyclic GPU steps $j=9..6$ + CPU $j=5,4$ multi-sols | $147.2\text{ B cands/s}$ (`mode=1`), $119.1\text{ B/s}$ (`mode=0`), 96 Mega-Leaves |
| Mega-Leaf & Stage-5A | `ALL-Δσ₁(W_18)` $2^{26}$ scanner + $r=20$ algebraic prefilter | 158–224 $W_{18}$ survs/leaf, $312\times$ Stage-5A filter |
| Tail search | 10-round $[19..28] \to S_{29}=S'_{29}$, $q_{\mathrm{tail}}=2^{-42.63}$ | Colliding pair found at Mega-Leaf #96 ($6.84\times 10^{12}$ equiv trials, 294.15 s) |
| Independent audit | Standalone zero-import FIPS 180-4 audit (with 1-bit flip controls) | [Pass](../evidence/blind_audit_report_r43.md) |

## Direct checks on the supplied pair

| Check | Result |
| --- | --- |
| Input | 1 common 256-bit chaining value and 2 distinct 512-bit blocks |
| Block comparison | Words 0 to 3 agree. Words 4 to 15 differ. |
| Message schedule | 26 of the 43 expanded words agree, including all 14 words in rounds 29 to 42 and all 8 words in rounds 20 to 27. |
| Working state | The two states differ after every round from 4 through 27. All 8 words agree after round 28 and remain equal through round 42. |
| XOR weights | 206 bits across $W$, 176 across the updated $a$ values and 215 across the updated $e$ values (modular $W$ weight: 244) |
| Feed-forward | Both 43-round computations give the [displayed 256-bit output](../abstract_43r_sha256_sfs_practical_collision.md). |
| One extra round | $W_{43}$ differs by `2f006000` under XOR. The two 44-round compression outputs differ. |

**Final working state before feed-forward ($S_{43}$)**

```text
d57f877a 2717a06b 69058f54 51bd32d0 a4b9ba3e c03b7d0f 08adf2de d9a74626
```

## Reproduce the checks

Extract the package and run these commands from the directory containing `README.md`. Both programs use the Python standard library only (Python 3.8 or later).

```bash
python verification/verify_collisions.py
python -I -B evidence/verify_r43_independent.py
```

The [first program](../verification/verify_collisions.py) uses fixed round constants from [[FIPS]](../abstract_43r_sha256_sfs_practical_collision.md#ref-fips) and checks its full 64-round calculation on three standard-IV inputs against Python's `hashlib`. It then verifies the [JSON file](../evidence/R43_CASCADE_COLLISION_WITNESS.json) SHA-256, each hexadecimal field in the main Markdown, the round-by-round state history, and the 44-round divergence boundary.

The [independent program](../evidence/verify_r43_independent.py) derives all 43 round constants from exact integer cube roots of the first 43 primes with zero external imports. Both programs print the exact same 256-bit common output `07c282f73240d54a031830a8a1c8b93f521dce16bafdc598d9aa4ab178a4b891`.
