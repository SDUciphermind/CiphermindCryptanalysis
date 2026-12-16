# Literature Comparison for 58-Step RIPEMD-160 Free-Start Collision

All attacks below target the ISO/IEC 10118-3 RIPEMD-160 [[DBP96]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-dbp96) compression function $C_r(CV, M) \in \{0,1\}^{160}$ with full 160-bit feed-forward output. Following Zhang et al. [[ZLW+25]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-zlw25), time complexity $T_{\mathrm{eq}}$ is measured in equivalent $r$-step compressions ($2r$ single-branch step evaluations per compression).

| Attack model and source | Steps ($\%$ of 80) | Total work ($T_{\mathrm{eq}}$) | Memory | Practical instance / status |
| :--- | :---: | :---: | :---: | :--- |
| **Standard-IV collision (from step 1)** | | | | |
| Liu et al. [[LMW17]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-lmw17) (ASIACRYPT 2017) | 30 (37.5%) | $2^{67.0}$ | Negligible | Theoretical |
| Liu et al. [[LDM+19a]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-ldm19a) (CRYPTO 2019) | 31 / 34 | Practical / $2^{74.3}$ | Negligible | Practical (31-step) / Theoretical (34-step) |
| Liu et al. [[LWS+23]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-lws23) (EUROCRYPT 2023) | 36 (45.0%) | $2^{64.5}$ | Negligible | Theoretical |
| Li et al. [[LLW23]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-llw23) (ToSC 2023 / FSE 2024) | 40 (50.0%) | Practical | Negligible | Practical 2-block pair |
| Lu et al. [[LYL+26]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-lyl26) (ePrint 2026/1744) | 42 (52.5%) | $2^{47.4}$ | Negligible | Practical (3 pairs, 560 cores) |
| **Semi-Free-Start (from step 1)** | | | | |
| Mendel et al. [[MPS+13]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-mps13) (ASIACRYPT 2013) | 36 (45.0%) | $2^{70.4}$ | $2^{64}$ | Theoretical |
| Liu et al. [[LMW17]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-lmw17) (ASIACRYPT 2017) | 36 (45.0%) | $2^{55.1}$ | $2^{32}$ | Theoretical |
| Liu et al. [[LDM+19b]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-ldm19b) (ToSC 2019 / FSE 2020) | 37 / 40 | $2^{49.0}$ / $2^{74.6}$ | Negligible | Practical (37-step) / Theoretical (40-step) |
| Li et al. [[LLW23]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-llw23) (ToSC 2023 / FSE 2024) | 41 / 42 / 43 | $2^{59.7}$ / $2^{67.3}$ / $2^{74.8}$ | Negligible | Theoretical |
| Zhang et al. [[ZLW+25]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-zlw25) (ASIACRYPT 2025) | 41 / 42 | $2^{49.8}$ / $2^{53.9}$ | Negligible | Practical (41- and 42-step pairs) |
| Zhang et al. [[ZLW+25]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-zlw25) (ASIACRYPT 2025) | 43 / 44 | $2^{62.3}$ / $2^{76.9}$ | Negligible | Theoretical (previous step-1 record) |
| **Semi-Free-Start (middle-start only)** | | | | |
| Wang et al. [[WSL17]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-wsl17) (ToSC 2017) | 48 (middle) | $2^{77.0\dagger}$ | $2^{64}$ | Theoretical (starts mid-compression) |
| Zhang et al. [[ZLW+25]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-zlw25) (ASIACRYPT 2025) | 48 (middle) | $2^{74.6}$ | $2^{64}$ | Theoretical (starts mid-compression) |
| **True Free-Start (from step 1, This Work)** | | | | |
| **This work** ($\Delta m_{13} = +2^{16}$, 4-pair conv.) | **58 (72.5%)** | **$2^{49.09}$** ($2^{50.02}$ MitM / $2^{51.66}$ no-EA) | **$< 1.1\text{ MiB}$** | **Practical verified pair** |

*Notes*: $\dagger$ Complexity of [[WSL17]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-wsl17) adjusted from $2^{76.4}$ to $2^{77.0}$ per [[ZLW+25]](../abstract_58step_ripemd160_fs_practical_collision.md#ref-zlw25), Table 1. In the True Free-Start model, both the chaining values and message blocks differ ($CV_1 \ne CV_2$ and $M_1 \ne M_2$).
