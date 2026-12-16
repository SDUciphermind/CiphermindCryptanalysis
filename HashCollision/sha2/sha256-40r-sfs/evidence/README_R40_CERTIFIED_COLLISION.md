# Certified 40-Step SHA-256 Semi-Free-Start Collision (`R = 40`)

- **Witness File**: `04_evidence/R40_FUSE27_COLLISION_WITNESS.json`
- **SHA-256 of Witness JSON**: `767e1826401704f3de656931609b4315a7c516c62b87d9d86f6590a5a5346b94`
- **Blind Verification Verdict**: **PASS** (`receipt_id = 2`, see `04_evidence/blind_audit_report_r40.md`)
- **Publication Summary & Complexity Tables**: `04_evidence/sha256_40step_sfs_collision_summary.md`
- **Differential Trail & Timing Visualization**: `04_evidence/r40_differential_trail_viz.png` (and vector `04_evidence/r40_differential_trail_viz.svg`)
- **Independent Prime-Cube-Root Verification**: Run `python 04_evidence/verify_r40_independent.py` (zero imports, derives `K[0..39]` from integer cube roots of the first 40 primes) or `python shared/tools/verify_sfs.py 04_evidence/R40_FUSE27_COLLISION_WITNESS.json`.

## Verified Collision Pair (`R = 40`)
- **`cv_hex`**: `be92d4fd fda38ba6 6f7de8a6 d140a9da b953322e 52937fd3 215bd349 e99ec1fa`
- **`m1_hex`**: `01d3b3f9 a6aca43f f66f7e27 78c385dd 9ea6e274 93248122 4680a0b9 50ce7c9e 020f119d 6ecc4c25 55df1c72 4ec7edd3 4c9cd628 930e723b b46ae5dc 1f5ef330`
- **`m2_hex`**: `01d3b3f9 a6aca43f f66f7e27 78c385dd d239c3ab 8ee934df e6bf109b 672537d9 9a2296ef f0af3835 45d79462 4c87acc3 5207cccf f28ef7ab 1bdd1178 34e3954a`
- **`CF_40(CV, M1) == CF_40(CV, M2)`**: `ab0642087d3a2118c46b84219c859b05e0b0cfa6730fb7c080fa95edf975931b`

## Key Algorithmic Innovations Enabling Practical `~7.5`-Minute `R = 40` Construction (`4x NVIDIA L20`)
1. **`FUSE-27` Type-I `DELTA_OPT = 0x7e000fe0` (`L = 4`) + `SW10_SUPER #3` Schedule** (`v88b_fixed_i17_sw10_super_builder.cpp`, exact `dW[17] == 0`, `26/40` zero-diff message words, `18` trailing zero rounds `[22..39]`).
2. **Three-Level Rotation-Free LSB-to-MSB Cascade (`C1(W1[12]) -> C2(W1[11]) -> C3(W1[10])`)**: Replaced `2^{32}` GPU brute force on `C1` with an exact `~30`-node rotation-free 2-adic LSB-to-MSB solver (`25,000x–500,000x` algebraic collapse of the 96-bit `A[3]=A[2]=A[1]=0` wall!), combined with exact `i = 19` pre-filtering on invariant `dA[4]`.
3. **Zero-Intermediate-Sync Mega-Batch 3-Kernel All-GPU Engine (`v100`)**: Eliminated host-device driver sync stalls via VRAM-resident counters + grid-stride `k2`/`k3`, hitting **`10.82 QUADRILLION eff_tr/s`** and `23,667` live `100%`-`i=19`-solved `C1+C2/min` on `4x L20` (`440s` -> `16` live `96/96b + i=19` jackpots).
4. **6-Stage `d5..d1 + i=19` GPU Closer (`v93`, `302.1 ms`)** + **23-Round GPU Tail Tunnel (`4.002s`, `274.74 Gpairs/s`, `12/12` live collisions)**.
