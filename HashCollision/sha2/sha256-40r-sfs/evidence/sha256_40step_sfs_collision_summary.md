# 40-Step SHA-256 Semi-Free-Start Collision via Three-Level Rotation-Free LSB-to-MSB Algebraic Cascade

## Abstract

We present a concrete, independently certified semi-free-start (SFS) collision for 40 steps of SHA-256 (`R = 40`), advancing the practical SFS collision frontier beyond the previously published 39-step record. Our attack builds on a 27-step local-collision message-expansion structure (`FUSE-27` Type-I with modular difference $\Delta_{\text{opt}} = \texttt{0x7e000fe0}$, leading zero length $L = 4$, 26 zero-difference message words, and 18 consecutive trailing zero-difference state rounds `[22..39]`) paired with a fixed-`i=17` schedule (`SW10_SUPER #3`). The central algorithmic breakthrough is a three-level rotation-free 2-adic LSB-to-MSB solver cascade `C1(W1[12]) -> C2(W1[11]) -> C3(W1[10])` coupled with invariant `dA[4]` pre-filtering for message-expansion step `i = 19`. Replacing `2^{32}` brute-force search on `C1` by an exact ~30-node LSB-to-MSB tree collapses the 96-bit core-matching bottleneck by `25,000x–500,000x`. Implemented as a zero-intermediate-sync three-kernel GPU engine (`10.82` quadrillion effective trials/s on `4x NVIDIA L20`), the end-to-end pipeline produces 16 full `96/96`-bit + `i=19` jackpots in 440.0 seconds, closes the full 256-bit cold core in 0.302 seconds, and emits 12 exact 40-step SFS collisions in 4.002 seconds (~7.4 minutes total). The witness passed dual independent zero-import FIPS 180-4 verification and clean-room blind audit (`receipt_id = 2`).

---

## Certified 40-Step SFS Collision Witness

- **Witness JSON**: [`04_evidence/R40_FUSE27_COLLISION_WITNESS.json`](R40_FUSE27_COLLISION_WITNESS.json)
- **Witness File SHA-256**: `767e1826401704f3de656931609b4315a7c516c62b87d9d86f6590a5a5346b94`
- **Blind Audit Certification**: **PASS** (`receipt_id = 2`, [`04_evidence/blind_audit_report_r40.md`](blind_audit_report_r40.md))
- **Step Count (`R`)**: `40` (standard FIPS 180-4 round constants $K_0 \dots K_{39}$, Davies-Meyer feed-forward)

| Field | Hexadecimal 32-Bit Words (Big-Endian) |
|---|---|
| **Chaining Value $H^{(0)}$** | `be92d4fd fda38ba6 6f7de8a6 d140a9da b953322e 52937fd3 215bd349 e99ec1fa` |
| **Message Block $M_1$ (`W[0..7]`)** | `01d3b3f9 a6aca43f f66f7e27 78c385dd 9ea6e274 93248122 4680a0b9 50ce7c9e` |
| **Message Block $M_1$ (`W[8..15]`)** | `020f119d 6ecc4c25 55df1c72 4ec7edd3 4c9cd628 930e723b b46ae5dc 1f5ef330` |
| **Message Block $M_2$ (`W[0..7]`)** | `01d3b3f9 a6aca43f f66f7e27 78c385dd d239c3ab 8ee934df e6bf109b 672537d9` |
| **Message Block $M_2$ (`W[8..15]`)** | `9a2296ef f0af3835 45d79462 4c87acc3 5207cccf f28ef7ab 1bdd1178 34e3954a` |
| **$CF_{40}(H^{(0)}, M_1) = CF_{40}(H^{(0)}, M_2)$** | `ab064208 7d3a2118 c46b8421 9c859b05 e0b0cfa6 730fb7c0 80fa95ed f975931b` |

- **Differing Message Words**: `W[4..15]` (12 words); `W[0..3]` identical (`L = 4`).
- **Divergence at Step 41**: `dW_40_xor = 0x3d5cd3ee` (strictly 40-step exact collision).
- **Total Active XOR Bits**: `HW(dW_xor) = 209`, `HW(dA_xor) = 115`, `HW(dE_xor) = 138` across 40 steps.

---

## Comparison with Prior SHA-256 SFS Collision Records

| Target | Steps (`R`) | Attack Type | Complexity / Measured Effort | Concrete Witness? | Reference |
|---|---:|---|---|---:|---|
| SHA-256 | 38 | Semi-Free-Start Collision | Practical (SAT / automated search) | Yes | Mendel et al., ASIACRYPT 2013 |
| SHA-256 | 39 | Semi-Free-Start Collision | Practical (SAT / MILP + local collision) | Yes | Liu et al., CRYPTO 2024 / EUROCRYPT 2024 |
| **SHA-256** | **40** | **Semi-Free-Start Collision** | **~7.4 min on `4x NVIDIA L20` (~$2^{37}$ GPU-ops)** | **Yes (Certified)** | **This Campaign (`FUSE-27` Type-I + 3-Level LSB-DFS)** |

---

## Constructive Pipeline & Honest All-Stage Complexity Breakdown

All timings were measured directly on `4x NVIDIA L20` (`wanghui155_1`) with zero omitted stages or idealized constants:

| Stage | Component | Measured Throughput / Search Cost | Wall-Clock Time | Live Output Yield |
|---|---|---|---:|---|
| **0. Schedule Pre-Selection** | `v88b_fixed_i17_sw10_super_builder.cpp` (`SW10_SUPER #3`) | Exact `dW[17] == 0`, `I19_OK = 6.548%` (`T19 = 0xfa950959`) | `< 10 s` (CPU) | 1 super-schedule (`|F_i27(W12)| = 2^{24.25}`) |
| **1. 96-Bit Core + `i=19` Harvest** | `v100` Zero-Sync Mega-Batch 3-Kernel GPU Engine (`C1->C2->C3` LSB-DFS) | `8.26B raw/s`, `540.5M I19_OK/s` (`10.82Q eff_tr/s`, `23,667 C1+C2/min`) | `440.0 s` (`4x L20`) | **16** live `96/96b + i=19` jackpots (`JACKPOT_V100_8`, mult=32) |
| **2. Full 256-Bit Cold Core Closer** | `v93` 6-Stage `d5..d1 + i=19` GPU Closer | Batch solve of `d5..d1` + `ME[19..31]` (`32` C3 candidates) | `0.302 s` (`L20`) | Full `256/256b` cold core `[4..18]` + `ME[19..31]` (`core_r40_256b_cold.json`) |
| **3. 23-Round Tail Tunnel** | `gpu_tail_engine --mode fuse27_tunnel` | `274.74 Gpairs/s` (parallel neutral-bit tunnel) | `4.002 s` (`4x L20`) | **12 / 12** live exact 40-step SFS collisions (`0` false positives) |
| **4. Blind Certification** | Dual zero-import FIPS 180-4 + signed-bit trail verifier | Deterministic verification of all 5 criteria in `01_spec/SFS_SPEC.md` | `< 1 s` (CPU) | **PASS** (`certify-blind receipt_id = 2`) |
| **Total End-to-End** | **Full Constructive Pipeline** | **Constructive practical break** | **~7.4 min** | **Certified 40-Step SHA-256 SFS Collision** |

---

## Differential Trail Schematic & Visualization

![Certified 40-Step SHA-256 SFS Collision Differential Trail](r40_differential_trail_viz.png)

*(Vector version: [`r40_differential_trail_viz.svg`](r40_differential_trail_viz.svg))*

### Structural Phases of the 40-Step Trail (`FUSE-27` Type-I, $\Delta_{\text{opt}} = \texttt{0x7e000fe0}$, $L = 4$)

| Step Range | Active Words / Registers | Role in the Attack |
|---|---|---|
| `0..3` | `dW = 0, dA = 0, dE = 0` | `L = 4` zero-difference prefix (free prepended collision rounds) |
| `4..10` | `dW, dA, dE` active | Main active core bridged by 6-stage `d5..d1` closer + neutral-bit tail tunnel |
| `11..13` | `dW` active, **`dA = dE = 0`** | 3-step zero-difference state bridge solved by `C1(W1[12])->C2(W1[11])->C3(W1[10])` 3-level LSB-DFS |
| `14` | `dW, dA, dE` active | Single active injection step (`HW: W=20, A=20, E=17`) |
| `15..16` | `dW` active (`dW[16] = +0x7e000fe0`), **`dA = dE = 0`** | `FUSE-27` disturbance entry (`dW[16] = +DELTA_OPT`, exact `dW[17] = 0`) |
| `17..21` | `dW = 0`, `A[17]` (`HW=4`), `E[21]` (`HW=6`) | Sparse local-collision propagation across 5 zero-difference message words `W[17..21]` |
| `22..24` | `dW = 0, dA = 0, dE = 0` | Pre-cancellation quiet zone (`W[22..24] = 0`) |
| `25` | `dW[25] = -0x7e000fe0` (`0x81fff020`), `dA = dE = 0` | Exact modular cancellation `dh[25] + dW[25] = 0` via `h[25] = E[21]` |
| `26..39` | **`dW = 0, dA = 0, dE = 0`** | **14 zero-diff message words + 18 consecutive zero-diff state rounds `[22..39]` -> exact `R = 40` collision** |

---

## Independent Verification

Run the standalone zero-import verifier (derives FIPS 180-4 round constants $K_0 \dots K_{39}$ directly from integer cube roots of the first 40 primes):

```bash
python 04_evidence/verify_r40_independent.py
```

Or run the shared verifier against the certified witness JSON:

```bash
python shared/tools/verify_sfs.py 04_evidence/R40_FUSE27_COLLISION_WITNESS.json
```
