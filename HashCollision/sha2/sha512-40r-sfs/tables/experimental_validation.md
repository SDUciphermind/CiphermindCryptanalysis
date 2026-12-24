# Table 3. Experimental validation

[Main report](../abstract_40r_sha512_sfs_practical_collision.md) · [Cost breakdown](complexity_breakdown.md) · [Round-by-round trail](trail_comparison.md)

## 1. Live 16-thread CPU search and calibration

Both 40-round collision witnesses were generated locally on a 16-thread Intel Arrow Lake CPU (GCC 15.2.0, `-std=c++17 -O3 -march=native -mbmi2 -mavx2 -fopenmp`, AVX-512 and hardware SHA-512 instructions disabled).

| Component / experiment | Model or target expectation | Observed measurement | Sample / outcome |
| --- | --- | --- | --- |
| 16T 4-way AVX2 $\mathrm{CF}_{40}$ baseline | $2\times$ over 64-bit scalar | $215.02\text{ M }\mathrm{CF}_{40}/\text{s}$ ($106.99\text{ M/s}$ scalar) | Warm 16T benchmark |
| 40-round `SFS-COLL` rear Monte Carlo | $D_{\mathrm{rear}} = 27.985\text{ b}$ (`w17`: $6.00\text{ b}$, `w18`: $8.98\text{ b}$, `w19..25`: $13.00\text{ b}$) | Independent fresh MC $D_{\mathrm{rear}} = 27.9943\text{ b}$ | Uncapped streamer: $195{,}596\text{ leaves/s}$ ($6.01\text{M}$ leaves in $30.74\text{ s}$) |
| **40-round `SFS-COLL` live solve** | $E[W_{17}] = 33.13\text{M}$ ($E[T] = 2^{41.10}\,\mathrm{CF}_{40}$, $512\text{ KiB}$) | **11,477.93 s** ($1.755\text{B}$ leaves @ $152.9\text{k/s}$; $31.09\text{M}$ cum. $W_{17} = 93.85\%$) | **1 complete 40-round SFS pair** (`S20=6504`, `S21=425`, `S23=5`, `S24=2`, `S25=1`, `S26=1`) |
| 40-round strict `FS-COLL` calibration | Rank-6 sign ($6.00\text{ b}$) + out-of-sample $D_{\mathrm{rear}} = 20.0516\text{ b}$ | Live sign $5.9902\text{ b}$; $23{,}282\text{ leaves/s}$ sustained; $247/247$ 8-word DM | $2^{28}$ fresh i.i.d. trials + $20.20\text{M}$ live leaves |
| **40-round strict `FS-COLL` live solve** | $E[\text{leaves}] = 69.55\text{M}$ ($E[T] = 2^{39.22}\,\mathrm{CF}_{40}$, $256\text{ KiB}$) | **31.10 s** ($832{,}980$ leaves @ $26.8\text{k/s}$, $12{,}961$ sign survivors) | **1 complete 40-round strict 512-bit FS pair** |

## 2. Direct checks on the two verified 40-round pairs

### 2.1 Primary pair: 40-round `SFS-COLL` ([evidence/sfs_coll_40_practical.json](../evidence/sfs_coll_40_practical.json))

| Check | Verified result |
| --- | --- |
| Input | Shared 512-bit chaining value $H_1 = H_2$ and two distinct 1,024-bit blocks $M_1 \neq M_2$ |
| Block comparison | All 16 input words $W_0\dots W_{15}$ differ |
| Message schedule | 22 of 40 expanded words agree: all 8 words $W_{17}\dots W_{24}$ and all 14 words $W_{26}\dots W_{39}$; pivots $\Delta_\oplus W_{16} = \Delta_\oplus W_{25} = 2^{63}$ |
| Working state | States differ across rounds 0 to 24 ($S_{16}$ XOR weight 29); all 8 words agree after round 25 ($S_{26}\dots S_{40}$, 15 consecutive states) |
| XOR weights (rounds 0--39) | 396 bits across $W$ (449 modular), 393 across updated $a$, 414 across updated $e$ |
| Feed-forward output | Identical 512-bit $\mathrm{CF}_{40}$ output (`aa17f8f06f96e8dd...9df19fb17100bf75`) |
| FIPS 180-4 padded digest | Identical 40-round padded 512-bit digest from $H$: `903e9436bc2abe8d6c93192bf36d8993c612ceb2f5accc5d1e4ac798538089e0bfcfa7c7f89223763f623682a906dfee1115b3b3d1e9f9695333e959746f3536` |
| 41-round boundary | $W_{40}$ differs by `4080000000000000` under XOR; 41-round outputs diverge (`00769e51...` vs. `bff69e51...`) |

**Final working state $S_{40}$ before feed-forward (identical for $M_1$ and $M_2$)**

```text
22aee02b8a26fdaa 58ddf0c8b8b97cd9 6b1706984a4bf006 5ec320cb2aac16a5
28eabd2ce413330c 517ae2d2f9aff3f1 8225ba1f4e9d216f 63fa9558c810bb2a
```

### 2.2 Companion pair: 40-round strict 512-bit `FS-COLL` ([evidence/fs_coll_40_practical.json](../evidence/fs_coll_40_practical.json))

| Check | Verified result |
| --- | --- |
| Input | Distinct 512-bit chaining values $H_1 \neq H_2$ ($\Delta_+ H_0 = \Delta_+ H_4 = \texttt{4080000000000000} = 2^{62} + 2^{55}$, other 6 words equal) and distinct 1,024-bit blocks $M_1 \neq M_2$ |
| Message schedule | Shifted pivots $\Delta_\oplus W_{15} = \Delta_\oplus W_{24} = 2^{63}$; 8 equal words $W_{16}\dots W_{23}$; 14 equal words $W_{25}\dots W_{38}$; active final word $\Delta_+ W_{39} = \texttt{bf80000000000000} = -(2^{62} + 2^{55}) \pmod{2^{64}}$ |
| Working state & feed-forward | Exact 64-bit $E_{16} = E_{17}$ `Ch` annihilation; full 512-bit internal merge across $S_{25}\dots S_{39}$; round 39 injects $\Delta_+ a = \Delta_+ e = \texttt{bf80000000000000}$, cancelled by $\Delta_+ H_{0,4} = \texttt{4080000000000000}$ modulo $2^{64}$ in 8-word Davies--Meyer feed-forward ($\mathrm{pre\_ff}_1 \neq \mathrm{pre\_ff}_2$, $\mathrm{post\_ff}_1 = \mathrm{post\_ff}_2$) |
| Feed-forward output | Identical 512-bit $\mathrm{CF}_{40}$ output: `1b01d368c5fcf357a214ebbe0001030ee18249d118675f8c273e04293d3440ed03cd349904094348b961490abc299b752103516bcd74957b751b98a17ad20f1a` |
| Round boundary | Strictly collides only at $R = 40$; outputs differ at $R = 38, 39, 41$, and $80$ |

## 3. Reproduce the checks

Run the following commands from the package root (`sha512-40r-sfs/`). Both scripts require only Python 3.8+ and the standard library:

```bash
python3 -B verification/verify_collisions.py --markdown abstract_40r_sha512_sfs_practical_collision.md
python3 -I -B evidence/verify_r40_independent.py
```

The [first verifier](../verification/verify_collisions.py) embeds standard FIPS 180-4 constants, self-tests full 80-round SHA-512 against `hashlib.sha512`, verifies the four Markdown blocks against `evidence/sfs_coll_40_practical.json`, checks both 40-round pairs in `verification/collisions.json`, tests 39/41-round boundaries, and confirms 1-bit tamper rejection. The [second verifier](../evidence/verify_r40_independent.py) independently derives $IV_0$ and $K_0\dots K_{79}$ from integer square and cube roots of the first 80 primes and verifies both raw JSON witnesses from scratch.
