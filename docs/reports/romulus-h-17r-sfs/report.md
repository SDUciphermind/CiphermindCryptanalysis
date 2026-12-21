# First Practical Semi-Free-Start Collision on 17-Round Romulus-H

## Abstract

<!-- abstract:start -->
We present practical semi-free-start collisions on 13, 15, 16, and 17-round Romulus-H v1.3, using SKINNY-128-384+ in Hirose double-block-length mode. Every pair shares a freely chosen 256-bit chaining value with $\Delta h = 0$ and matches the full 256-bit compression-function output. The 17-round result extends the previous practical 14-round semi-free-start limit by three rounds, with three verified pairs generated in 113.5–300.1 s CPU. The release also contains 15 verified 13-round pairs, six 15-round pairs, and two 16-round pairs. The fastest 13-round pair was obtained in 7.39 s on one CPU core.
<!-- abstract:end -->

## Results overview

Analytic work is measured in $\log_2$ SKINNY-128-384+ encryption calls where a bound is available. One Hirose compression-function evaluation equals two cipher calls. Wall-clock measurements are reported separately. Every row uses a shared freely chosen chaining value with $\Delta h = 0$.

| Target | Rounds | Analytic work (SKINNY calls) | Memory | Concrete evidence |
| :--- | :---: | :--- | :--- | :--- |
| Semi-free-start collision | 13 | $2^{32.8}$–$2^{52.8}$ | $O(1)$ | 15 verified pairs, fastest 7.39 s asymmetric / 17.26 s strict-equal CPU |
| Semi-free-start collision | 15 | Practical SAT / rebound | $O(1)$ | 6 verified pairs, 12–43.5 s CPU |
| Semi-free-start collision | 16 | Practical SAT (mid3 / c14) | $O(1)$ | 2 verified pairs, 82.1–237.4 s CPU |
| Semi-free-start collision | 17 | Practical SAT (mid4 / mid5) | $O(1)$ | 3 verified pairs, 113.5–300.1 s CPU |
| Non-zero-tail semi-free-start variant | 13 | Practical SAT | $O(1)$ | 1 verified pair with $\mathrm{CF}_{12}\neq$, 136 rank-128 $R_1$ vectors |

## Representative verified collision pairs

Whitespace in the hex blocks separates 8-byte groups. Each pair matches the full 256-bit compression-function output under its shared chosen chaining value $h$.

### 13-round SFS collision (asymmetric $10{+}3$ rounds)

Parameters: shared 256-bit $h$, two distinct 32-byte blocks, zero difference in $h$; common 13-round compression output is 32 bytes.

```text
h    = 0387edc77ebe31db 0af9b2954df23f32 cec2552d13e3ffff ffb854ffff560b62
M1   = 0ffe4d6575ed8f7f 81779933495a205a 20c578ec34224299 adf801cc1ee49cea
M2   = 0ffe4d6575ed8fe5 cd7746334985205a 20c578ec34224203 75f885cc1e609cea
CF13 = 7de2476a0adc7617 78021ae15ff5a97c e62f773168b6a49a b2875bef853d20a2
```

### 15-round SFS collision (single odd lane `[14]`)

Parameters: strict-equal 15-round characteristic, 5 zero-state rounds, deterministic 3-round zero tail; common 15-round compression output is 32 bytes.

```text
h    = e9fcee2bda932b67 0ff4bbd7721e7858 2684351da8d12296 b588d99e229fc75a
M1   = 30ae6229e790a1e5 0615414f3ccfde66 ec830eca08a0adb2 39f0794575812183
M2   = 30ae6229e790a1e5 0615414f3ccf7e66 ec830eca08a0adb2 39f0794575810983
CF15 = b3239b4fc803ecf0 02b40bc7b4328d90 07b54ba8f47eb86c 75bf0d37ff22e165
```

### 16-round SFS collision (even lane `[7]`, `c14`)

Parameters: middle subtweakey basis `mid3`/`c14`, 3-round zero tail; common 16-round compression output is 32 bytes.

```text
h    = a3a420a9843574cd f21a9971e3aae7ed fbc3d4b69bf9c632 da000df585bc5f0b
M1   = 6c35648fc82108e4 766486df00012838 7c6c5c27dd794476 2a2083690bb779a7
M2   = 6c35648fc8210844 766486df00012838 7c6c5c27dd79445 e2a2083690bb779a7
CF16 = b54b2f8587078269 741b7d88ea3e1042 d9bf5f97d516ee90 f0e8c52c7da41fb3
```

### 17-round SFS collision (practical ceiling, odd lane `[11]`)

Parameters: middle subtweakey basis `mid4`, 3-round zero tail; common 17-round compression output is 32 bytes.

```text
h    = adc7dd6b286c6c52 fc89eb6ede3aca3b f43b8725ce9e656f 8dffa7615d8b70a1
M1   = c30db24b70d95958 e836fa99648cb8cb ed8f40eab3d1e03e 62f40e66f7a8a34b
M2   = c30db24b70d95958 e836fac9648cb8cb ed8f40eab3d1e03e 62f40e37f7a8a34b
CF17 = eb4f0937dd0f8d15 c0bf6b6811931735 9e4b4c23b58cb925 7e9d2fb1a69d14f9
```

### Additional 13-round non-zero-tail SFS variant

Parameters: fixed-$L_1^*$ construction with `zero_tail = 0`, so $\mathrm{CF}_{12}\neq$ but $\mathrm{CF}_{13}$ collides; 136 companion $R_1$ vectors have full GF(2) rank 128/128.

```text
h    = 3b139559e4e3d060 5bb9122e446c0bc8 aef1cb7581522ee4 5cced38a7ea52d2e
M1   = 9c13e190f3b4f92b 2066264121aac0c5 cf01363fca3a1b8b 0972eaee204b2d1d
M2   = 9c13e190f3b4f9d8 d066cf412143c0c5 cf01363fca3a1b78 0672dbee207a2d1d
CF13 = 2f1cda5f27e0cd8b 7d0476bdf211b14e d65b4dd0fde95a9c 285bfc46289989de
```

## Verification status and scope

| Release package | Verifier result | Semi-free-start collision evidence |
| :--- | :--- | :--- |
| romulus_h_11r_collision_13r_sfs_release | verify_all.py 5/5 PASS | 15/15 verified 13-round pairs, auxiliary witnesses and complexity audit |
| romulus_h_12r_collision_15r_sfs_release | verify_all.py 6/6 PASS | 6/6 verified 15-round pairs, representative hex and complexity audit |
| romulus_h_max_practical_release | verify_all.py 8/8 PASS | 2 verified 16-round pairs, 3 verified 17-round pairs, a 13-round non-zero-tail pair, and 136 rank-128 $R_1$ vectors |

The standalone verifiers include negative controls. The practical claims here refer to generated and checked full-output collision pairs. The 18/19-round semi-free-start constructions without complete collision pairs are excluded.

## References

- **[GIKMP21]** C. Guo, T. Iwata, M. Khairallah, K. Minematsu, and T. Peyrin. *Romulus v1.3*. NIST LWC Finalist Specification, 2021. [Specification](https://csrc.nist.gov/CSRC/media/Projects/lightweight-cryptography/documents/finalist-round/updated-spec-doc/romulus-spec-final.pdf)
- **[NPE23]** M. Nageler, F. Pallua, and M. Eichlseder. *Finding Collisions for Round-Reduced Romulus-H*. FSE 2023; IACR ToSC 2023(1), 67–88. [DOI](https://doi.org/10.46586/tosc.v2023.i1.67-88) · [ePrint 2022/1630](https://eprint.iacr.org/2022/1630)
