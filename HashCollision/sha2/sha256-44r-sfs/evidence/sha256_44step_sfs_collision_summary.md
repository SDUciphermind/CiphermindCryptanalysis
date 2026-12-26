# 44-Step SHA-256 Semi-Free-Start Collision Run Summary

## Architecture Overview
- **Family:** No-interior-zero quadruple-word backward cascade (`QUAD-106`, `p = 5, t_fix = 20, e = 29, q = 14, L = 10, k = 31`)
- **Concurrent Work Note:** This collision was found independently by our autonomous agent workflow (`AIMind`) and is **not** a first-result claim. Concurrent 44- and 45-round SFS collisions using a distinct double-zero interior schedule (`dW[12]=dW[13]=0`) were published by Prof. Hongbo Yu's team at Tsinghua University (Wishful Cryptanalysis team, `DayanCryptoLab/WishfulCryptanalysis`, Dec 2026).
- **Schedule (`SUPERCHAMP_44r_p5_QUAD106_T2_d22`):**
  - `dW[13] = +8 = 0x00000008`
  - `dW[12] = 0xeffe0001` (`hw_xor = 3`)
  - `dW[11] = -2^21 = 0xffe00000` (`hw_xor = 1`)
  - `dW[10] = 0xeefc2008` (`hw_xor = 9`)
  - `dW[9]  = 0xcbc36880` (`hw_xor = 13`, `EQ-A = 14%`)
  - Combined quadruple-word closure density: `SUM = 100.19 / 128` (`P_closure = 2^-27.81`, collapsing `2^128` to `2^27.81` `S_14` states per closure)
- **Tail (`L = 10, k = 31` MSB):** `dW[18] = 0x19fe0780`, `dW[19] = 0x11002000` (`dim19 = 22`, `90` `ALL-ds1(W[19])` survivors/leaf), `dW[20] = 0x80000000`, `dW[21..28] = 0`, `dW[29] = 0x80000000`, `dW[30..43] = 0`.

## Observed Run Metrics (Single RTX 3060 8 GB)
- **Stage 0 (Reusable GPU schedule hunt, `hunt_44r_HEAVY_C15_rtx3060.py`):** 360.0 s (`387.7M` pairs, dual-parity EVEN-`t10` heavy-hitter `c15`)
- **Stage 1A (Branchless 16-state SWAR + `unfold4_x2` + `W14LOOP` + online parity):** 434.8 s (`554.6M S_14/s`, `dp13 = 1.143B`, `t13 = 19.40B`)
- **Stage 1B (`W[12]` `pin_carry`):** 178.2 s (`t12 = 995.1M`)
- **Stage 1C+1D (Exact `W[11]` & `W[10]` parity DP):** 88.3 s (`t11 = 59.63M` -> `1,080` quadruple closures)
- **Stage 2–4B (Backward cascade, Tier-2 Mega-Leaves & 10-round tail `[20..29]`):** 37.5 s (`82` `EQ-A` roots -> `74` Mega-Leaves -> `19.49e12` (`2^44.15`) equivalent tail trials, hit on Mega-Leaf #74)
- **Live search wall time (`crack_44r_p5_QUAD_rtx3060.py`):** **738.811 s** (`12m 19s`, calibrated `2^38.98 E_64`; `2^39.55 E_64` including 360 s prep), peak VRAM `< 0.6 GiB`.
- **Common digest (`CF44`):** `7590933fc32a5d6ade348abb09dcf7c3bba4e3dd716d7de1bb63ca6f78e577b7`
- **45-round boundary (`W[44]` XOR / mod):** `0x11002000` / `0xf1002000` (outputs diverge cleanly).
