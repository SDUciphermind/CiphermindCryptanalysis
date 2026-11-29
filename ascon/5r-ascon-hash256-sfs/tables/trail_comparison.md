# 5-round characteristics and realizing pairs

The seven **first practical 5-round SFS collision pairs** use new characteristics A, B, and C. The prior weight-310 characteristic comes from Table 26 of Liu et al. [[LLLQS25]](../abstract_5r_ascon_hash256_sfs_practical_collision.md#ref-lllqs25) (FSE 2026), on which the improved static GAD solver reduces candidate evaluations from $2^{85}$ to $2^{69}$.

## 5-round weight and activity profiles

$w_i$ is the negative binary logarithm of the round DDT product, and $s_i$ is the number of active S-box columns. Each cell below is **$w_i$ / $s_i$**. The original paper numbers rounds 1–5; this table and the code use 0–4. These are fixed characteristics, not differential hulls. Their DDT weights are not solver-complexity exponents.

| Round | Prior [[LLLQS25]](../abstract_5r_ascon_hash256_sfs_practical_collision.md#ref-lllqs25), Table 26 | A: `m5r_rank00` | B: `m5v2_rank00` | C: `m5r_rank01` |
| --- | ---: | ---: | ---: | ---: |
| 0 | 6 / 3 | 2 / 1 | 2 / 1 | 2 / 1 |
| 1 | 35 / 11 | 16 / 5 | 16 / 5 | 16 / 5 |
| 2 | 59 / 17 | 57 / 20 | 57 / 20 | 54 / 19 |
| 3 | 100 / 31 | 133 / 41 | 133 / 41 | 129 / 40 |
| 4 | 110 / 34 | 100 / 33 | 100 / 31 | 106 / 33 |
| Total weight | 310 | 308 | 308 | 307 |
| Affine redundancy $r_{\mathrm{red}}$ | 1 | 2 | 2 | 2 |
| Accounting $d_{\mathrm{eff}}=320-w+r_{\mathrm{red}}$ | 11 | 14 | 14 | 15 |
| Complete realizing pairs | — | P1, P2, P4, P6 | P3, P5 | P7 |

The activity pattern of B is $(1,5,20,41,31)$, obtained from its exact differences. Characteristic A appears in the mechanism figure with span weights $w_0+w_1=18$ and $w_2+w_3+w_4=290$. The new characteristics combine higher round-3 activity with lower weights in the first 3 rounds: $W_{012}=w_0+w_1+w_2$ is 75, 75, and 72 for A, B, and C, respectively, versus 100 for Table 26. Their products of local DDT probabilities are $2^{-308},2^{-308},2^{-307}$. The solver's candidate distribution also depends on conditioning and algebraic elimination, so these products are not candidate-success probabilities.

## Rate-only endpoint differences

All four capacity-word differences are zero at these boundaries. Hexadecimal values below are 64-bit **NIST word integers**; bit $b$ is the coefficient of $2^b$. The legacy C-order arrays in the characteristic JSON files reverse all 64 bits of each word. Messages are serialized little-endian.

| Characteristic | $\Delta X_{0,0}$ | $\Delta Y_{4,0}$ before final diffusion | $\delta_1=\Sigma_0(\Delta Y_{4,0})$ after final diffusion |
| --- | --- | --- | --- |
| Table 26 | `0480000000010000` | `52f71ffd43b12d80` | `4c55cda68f3f7a22` |
| A | `8000000000000000` | `888b0073c9b1f7f7` | `2d6a8e1a210f89fd` |
| B | `0000000000000080` | `fd6490817a1c6ad5` | `d1f882723e454d81` |
| C | `4000000000000000` | `0aae9d7c66d3cc4a` | `1e1b18891f959756` |

The second-block difference equals the last column.

Sources: Liu et al. [[LLLQS25]](../abstract_5r_ascon_hash256_sfs_practical_collision.md#ref-lllqs25), Section 4.3.2 and Table 26; [collisions.json](../verification/collisions.json).
