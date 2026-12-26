# Table 1. SHA-512 semi-free-start and strict 512-bit free-start collisions

[Main report](../abstract_40r_sha512_sfs_practical_collision.md) · [Cost breakdown](complexity_breakdown.md)

All entries in Section 1 target **untruncated 512-bit SHA-512** ($w = 64$, 512-bit chaining value and output, 1,024-bit message block, standard round constants $K_0, \dots, K_{R-1}$, 8-word Davies--Meyer feed-forward modulo $2^{64}$ [[FIPS180-4]](../abstract_40r_sha512_sfs_practical_collision.md#ref-fips180-4)). Semi-free-start (`SFS-COLL`) collisions fix one chosen 512-bit chaining value $H$ for both distinct message blocks ($M_1 \neq M_2$). Strict 512-bit free-start (`FS-COLL`) collisions allow $H_1 \neq H_2$ while requiring all 512 output bits to match after feed-forward.

## 1. Practical full 512-bit SHA-512 collisions

| Work and attack model | Rounds | Work ($\mathrm{CF}_R$) | Memory | Collision evidence and runtime |
| --- | ---: | ---: | --- | --- |
| Eichlseder, Mendel & Schläffer [[EMS14]](../abstract_40r_sha512_sfs_practical_collision.md#ref-ems14), FSE 2014 (`SFS-COLL`) | 38 | $2^{40.5}$ | Heuristic solver state | 1 pair (Table 2; ePrint 2014/302) |
| Dobraunig, Eichlseder & Mendel [[DEM15]](../abstract_40r_sha512_sfs_practical_collision.md#ref-dem15), ASIACRYPT 2015 (`SFS-COLL`) | 39 | Practical | Heuristic solver state | 1 pair on full 512-bit SHA-512 (Section 5) |
| **This work (`SFS-COLL`, $H_1 = H_2$)** | **40** | **$2^{41.10}$** ($2^{41.60}$ at $\sqrt{2}$) | **$256\text{--}512\text{ KiB}$** | **[1 verified pair](../evidence/sfs_coll_40_practical.json)** in **11,477.93 s** (3.19 h, 16T CPU) |
| **This work (strict 512-bit `FS-COLL`, $H_1 \neq H_2$)** | **40** | **$2^{39.22}$** ($2^{39.72}$ at $\sqrt{2}$) | **$256\text{ KiB}$** | **[1 verified pair](../evidence/fs_coll_40_practical.json)** in **31.10 s** (16T CPU) |

## 2. Context: truncated SHA-512/256 and SHA-512/224

| Primitive and model | Work | Rounds | Scope difference relative to full 512-bit SHA-512 |
| --- | --- | ---: | --- |
| Truncated SHA-512/256 (`FS-COLL`) | Dobraunig, Eichlseder & Mendel [[DEM15]](../abstract_40r_sha512_sfs_practical_collision.md#ref-dem15), ASIACRYPT 2015 | 43 | Truncates 4 of 8 output words (256-bit digest); active differences in discarded words need not cancel at feed-forward. |
| Truncated SHA-512/224 (`FS-COLL`) | Dobraunig, Eichlseder & Mendel [[DEM15]](../abstract_40r_sha512_sfs_practical_collision.md#ref-dem15), ASIACRYPT 2015 | 44 | Truncates 4.5 of 8 output words (224-bit digest); not comparable to full 512-bit feed-forward closure. |

## What changed

1. **+1 round beyond [[DEM15]](../abstract_40r_sha512_sfs_practical_collision.md#ref-dem15) on full 512-bit `SFS-COLL`.** Dobraunig et al. reached 39 rounds on untruncated SHA-512 using branching-heuristic differential search. Here, a pinned-boundary rear core on message-expansion pivots $\{16:2^{63}, 25:2^{63}\}$ merges all 512 state bits after round 25, leaving 14 zero-difference rounds (rounds 26 to 39) to reach 40 rounds (half of the 80-round primitive).
2. **Practical 40-round strict 512-bit `FS-COLL` in 31.10 s.** Shifting the pivots by 1 round to $\{15:2^{63}, 24:2^{63}\}$ and enforcing exact 64-bit `Ch` annihilation ($E_{16} = E_{17}$) merges the state across rounds 25 to 38; the single active final message word $\Delta_+ W_{39} = -(2^{62} + 2^{55}) \pmod{2^{64}}$ cancels $\Delta_+ H_0 = \Delta_+ H_4 = 2^{62} + 2^{55} \pmod{2^{64}}$ across all 8 words of Davies--Meyer feed-forward.
3. **Comparable cost units.** Calibrated $\mathrm{CF}_{40}$ figures convert measured solver leaf rates using the live 16-thread 4-way AVX2 benchmark of $215.02\text{ M }\mathrm{CF}_{40}/\text{s}$ ($106.99\text{ M }\mathrm{CF}_{40}/\text{s}$ scalar). Under a conservative $350\text{ M }\mathrm{CF}_{40}/\text{s}$ reference, expected work is $2^{41.80}\,\mathrm{CF}_{40}$ (`SFS-COLL`) and $2^{39.93}\,\mathrm{CF}_{40}$ (`FS-COLL`).
