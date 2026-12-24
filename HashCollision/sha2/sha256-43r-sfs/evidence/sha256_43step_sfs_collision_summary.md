# 43-Step SHA-256 Semi-Free-Start Collision Run Summary

## Architecture Overview
- **Family:** Shift-invariant backward cascade (`p = 4, t_fix = 19, e = 28, q = 14, L = 10, k = 31`)
- **Schedule (`NUCLEAR_43r_p4_C22`):**
  - `dW[12] = +sigma0^-1(4) = 0x615d13a4` (`hw = 14`, pure `2^18` affine subspace, true `log2 = 17.95`)
  - `dW[11] = -4 = 0xfffffffc` (`dim11 = 29.00`)
  - `dW[10] = 0x77ff0000` (`dim10 = 27.00`)
  - Combined triple-word closure density: `SUM = 73.95 / 96` (`P_closure = 2^-22.05`, a `2^73.95x` collapse from `2^96`)
- **Tail (`L = 10, k = 31` MSB):** `dW[19] = 0x80000000`, `dW[20..27] = 0`, `dW[28] = 0x80000000`, `dW[29..42] = 0`, `dim19 = 26`, `q_tail = 2^-42.63` (including `ds1(W[28]) = 0x00203000`, `P = 1/8`).

## Observed Run Metrics (Single RTX 3060 8 GB)
- **Stage 0 (CPU preprocessing):** 10.3 s
- **Stage 1+2 (160-state register-only carry-DP, 20 B/thread):** `500M–1.01B S_13/s`, 1,960 triple closures
- **Stage 3 (`EQ-A` prefilter + 4-step GPU cascade `j=9..6` + CPU `j=5,4`):** 1,587 `EQ-A` roots, `147.2 B cands/s` (`mode=1`), 96 Mega-Leaves
- **Stage 4A (`ALL-ds1(W[18])` + `Stage-5A` `312x` prefilter at `r=20`):** 158–224 `W[18]` survs/leaf
- **Stage 4B (10-round tail `[19..28]`):** Hit on Mega-Leaf #96 after `6.84e12` equivalent tail trials (vs. `6.87e12` expected), total GPU wall time **294.15 s** (calibrated `2^37.65 E_64` vs. model `2^37.44 E_64`, 0.21-bit agreement), peak VRAM `< 0.6 GiB`.
- **Common digest (`CF43`):** `07c282f73240d54a031830a8a1c8b93f521dce16bafdc598d9aa4ab178a4b891`
- **44-round boundary (`W[43]` XOR):** `0x2f006000` (outputs diverge cleanly).
