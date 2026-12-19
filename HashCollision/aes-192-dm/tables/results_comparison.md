# Classical Collision Results Comparison on Reduced-Round AES-192-DM

All fixed-IV entries target the $128$-bit iterated Davies-Meyer hash construction $H_{t+1} = \mathrm{AES}_r(M_t, H_t) \oplus H_t$ instantiated with $r$-round AES-192 ($192$-bit message blocks $M_t$, $128$-bit chaining state $H_t$, column-major $4\times 4$ byte layout, final-round `MixColumns` omitted as in standard FIPS-197 [[FIPS197]](../abstract_7r_8r_aes_192_dm_practical_collision.md#ref-fips197)). Total work is measured in S-box-normalized equivalent $r$-round AES-192 evaluations ($112$, $132$, and $148$ total state plus key-schedule S-boxes for $6$-round, $7$-round, and $8$-round AES-192, respectively).

## Fixed-IV collision attacks

| Result / format | Total work | Memory / storage | Complete instances / measured time |
| --- | ---: | --- | --- |
| Taiyama et al. [[TIM+24]](../abstract_7r_8r_aes_192_dm_practical_collision.md#ref-tim24) (ASIACRYPT 2024), 5-round, 1-block | $2^{61}$ | Not reported | Theoretical estimate only |
| Qin et al. [[QBD25]](../abstract_7r_8r_aes_192_dm_practical_collision.md#ref-qbd25) (CRYPTO 2025), 5-round, 1-block | $2^{21}$ | Negligible ($O(1)$ DDT table) | Practical (1 pair reported) |
| Kölbl [[Kol26]](../abstract_7r_8r_aes_192_dm_practical_collision.md#ref-kol26) (ePrint 2026/3009), 6-round, 1-block ($IV=0^{128}$) | $2^{48.4}$ | $37.2\text{ GB}$ MITM tables ($43.0\text{ GB}$ peak host RAM) | 1 pair (wall-clock time not reported) |
| Liu et al. [[LLH+26]](../abstract_7r_8r_aes_192_dm_practical_collision.md#ref-llh26) (ePrint 2026/2965, `1C-15`/`1C-16`), 6-round, 2-block | Not reported | Not reported | 2 pairs ($25\text{ min}$ local run for `1C-15`) |
| Tang et al. [[TQHD26]](../abstract_7r_8r_aes_192_dm_practical_collision.md#ref-tqhd26) (CRYPTO 2026), 7-round, 3-block | $2^{54}$ | $2^{8}$ entries (DDT root table) | 1 pair; $\approx 1\text{ week}$ (80 A800 + 36 V100 GPUs) |
| This work, 7-round, 2-block (and 4-block ASCII-prefixed) | **$2^{36.31}$** | **$0\text{ B}$ algorithmic table** ($4.375\text{ MiB}$ read-only LUTs) | **3 pairs; $78.65\text{--}301.12\text{ s}$** (64-thread Xeon 8558P) |
| This work, 8-round, 2-block (and 4-block ASCII-prefixed) | **$2^{30.64}$** | **$0\text{ B}$** | **4 pairs; $11.52\text{--}50.36\text{ s}$** (64-thread Xeon 8558P) |

*Notes:*
1. Kölbl [[Kol26]](../abstract_7r_8r_aes_192_dm_practical_collision.md#ref-kol26) additionally reports $\approx 2^{58.3}$ AES-NI equivalents alongside the $2^{48.4}$ S-box-normalized 6-round AES count for single-block zero-IV 6-round AES-192-DM.
2. In our 4-block chosen-ASCII-prefix instances, the first two 24-byte blocks are identical across $M$ and $M'$ (`"CipherMind_2026_AES_DM_Verified!"` padded with 16 ASCII spaces `0x20`), mapping the initial state deterministically to a fixed 128-bit chaining state $H_{\mathrm{pref}}$ before executing the same 2-block collision solver without an adaptive connector block.

## Related non-fixed-IV collision baselines (SFS / Free-Start)

The entries below allow the attacker to choose the incoming chaining state ($H_0 = H'_0$ in semi-free-start, or $H_0 \ne H'_0$ in free-start) and are therefore not directly comparable to fixed-IV hashing.

| Result / model / format | Total work | Memory / storage | Complete instances / status |
| --- | ---: | --- | --- |
| Taiyama et al. [[TIM+24]](../abstract_7r_8r_aes_192_dm_practical_collision.md#ref-tim24) (ASIACRYPT 2024), 7-round, 1-block SFS | $2^{62}$ | Not reported | Theoretical estimate only |
| Liu et al. [[LLH+26]](../abstract_7r_8r_aes_192_dm_practical_collision.md#ref-llh26) (ePrint 2026/2965, `1D-7`), 9-round, 1-block Free-Start | Not reported | Not reported | 1 pair (author-reported local solver run) |
