# Practical Standard and Semi-Free-Start Collisions on Round-Reduced Romulus-H

## Abstract

<!-- abstract:start -->
We collect the verified practical collision results for round-reduced Romulus-H v1.3 (SKINNY-128-384+ in Hirose double-block-length mode, full 256-bit digest). Under the standard fixed $IV = 0^{256}$, injective padding, and final-block domain separation, the standard collision ladder reaches 11 and 12 rounds with $2^{24.1}$–$2^{26.1}$ and $2^{24.45}$–$2^{27.49}$ SKINNY-128-384+ calls respectively, backed by 20 and 13 complete verified pairs. In the semi-free-start (SFS) model ($\Delta h = 0$, freely chosen chaining value), concrete collisions reach 13, 15, 16, and 17 rounds. The fastest 13-round SFS pair is obtained in 7.39 s on one CPU core, while the 17-round practical ceiling requires 113.5–300.1 s CPU. All representative pairs below are taken from the three released packages whose standalone verifiers passed end to end; standard and SFS results are kept strictly separate.
<!-- abstract:end -->

## Results overview

Analytic work is measured in $\log_2$ SKINNY-128-384+ encryption calls at the target round count; one Hirose compression-function evaluation equals two cipher calls. Wall-clock measurements are reported separately.

| Target / model | Rounds | Analytic work (SKINNY calls) | Memory | Concrete evidence |
| :--- | :---: | :--- | :--- | :--- |
| Standard collision, fixed $IV = 0^{256}$ | 11 | $2^{24.1}$–$2^{26.1}$ | $O(1)$, $<1$ MiB | 20 verified pairs; 0.41–6.77 s GPU, 1.61 s median CPU |
| Standard collision, fixed $IV = 0^{256}$ | 12 | $2^{24.45}$–$2^{24.96}$ EA / $2^{27.38}$–$2^{27.49}$ Full-CF | $O(1)$ | 13 verified 64-byte pairs; 34.4 s end-to-end reproduction |
| SFS collision, $\Delta h = 0$ | 13 | $2^{32.8}$–$2^{52.8}$ | $O(1)$ | 15 verified pairs; fastest 7.39 s asymmetric / 17.26 s strict-equal CPU |
| SFS collision, $\Delta h = 0$ | 15 | Practical SAT / rebound | $O(1)$ | 6 verified pairs; 12–43.5 s CPU |
| SFS collision, $\Delta h = 0$ | 16 | Practical SAT (mid3 / c14) | $O(1)$ | 2 verified pairs; 82.1–237.4 s CPU |
| SFS collision, $\Delta h = 0$ | 17 | Practical SAT (mid4 / mid5) | $O(1)$ | 3 verified pairs; 113.5–300.1 s CPU |
| SFS non-zero-tail variant, $\Delta h = 0$ | 13 | Practical SAT | $O(1)$ | 1 verified pair with $\mathrm{CF}_{12}\neq$; 136 rank-128 $R_1$ vectors |

## Representative verified collision pairs

Whitespace in the hex blocks only separates 8-byte groups. Every pair below matches the full 256-bit digest or compression-function output; the SFS pairs share a freely chosen chaining value $h$ with $\Delta h = 0$ and must not be reported as standard fixed-IV hash collisions.

### 11-round standard collision (63-byte two-block message, final `XOR 2`)

Parameters: $IV = 0^{256}$, $\mathrm{ipad}_{256}$, final-block domain separation $L[0] \oplus 0x02$; common 11-round digest is 32 bytes.

```text
M   = 9645a17ced9d5dc2 971365262dd123ca 779225a7f55c9fd8 f4cfb7e4dc427584
      6e6062c6baa3d7b3 db34652cbed44b6f 2aaaa9fb4eb0f5ef 30a29519dccdef
M'  = 9645a17ced9d5dc2 971365262dd123ca 779225a7f55c9fd8 f4cfb7e4dc427584
      6e7562c6eaf3d7b3 9134652c60d44b6f 2abfa9fb0ff1f5ef bfa2951978cdef
H11 = 737dc8868c2ec54a 5ae8e1f8abd01e63 34dac4750b20dd86 770de9f66aaebaa3
```

### 12-round standard collision (64-byte message, `12r_diamond_25b`)

Parameters: $IV = 0^{256}$, three padded blocks with final padding byte `0x00`, final-block $L[0] \oplus 0x02$; common 12-round digest is 32 bytes.

```text
M1  = f6b9340000000000 e919142620000000 65f6a0d100000000 2a36a34f6bcaeb85
      ffe7bf0b3d13a997 29c5cce225fa6116 35d25547572654f6 d7250fae1558b679
M2  = f6b9340000000000 e919142620000000 65f6a0d100000000 2a36a34f6bcaeb85
      ffe74f4e7813a997 29c5cce225fa618c 35d29617072654f6 d7250fae1558b6a9
H12 = d5e55cca0f66c4cb 8c6b2e208deb16c7 abd602a832673a8b 3b6422cb6b75b7b4
```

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

| Release package | Verifier result | Scope |
| :--- | :--- | :--- |
| `romulus_h_11r_collision_13r_sfs_release` | `verify_all.py`: 5/5 PASS | 20/20 11-round standard, 15/15 13-round SFS, auxiliary witnesses, representative hex, complexity audit |
| `romulus_h_12r_collision_15r_sfs_release` | `verify_all.py`: 6/6 PASS | 13/13 12-round standard, 6/6 15-round SFS, representative hex, complexity audit |
| `romulus_h_max_practical_release` | `verify_all.py`: 8/8 PASS | 2×16-round SFS, 3×17-round SFS, 13-round NZT SFS, 136 rank-128 $R_1$ vectors, complexity audit |

Each verification suite includes negative controls (round $\pm 1$, round 40, and single-bit flips). The practical labels here mean complete colliding pairs were actually generated and checked. The sub-birthday 13/14-round standard and 18/19-round SFS constructions in the same release are explicitly excluded because no complete collision pair was found.

## References

- **[GIKMP21]** C. Guo, T. Iwata, M. Khairallah, K. Minematsu, and T. Peyrin. *Romulus v1.3*. NIST LWC Finalist Specification, 2021. [Specification](https://csrc.nist.gov/CSRC/media/Projects/lightweight-cryptography/documents/finalist-round/updated-spec-doc/romulus-spec-final.pdf)
- **[NPE23]** M. Nageler, F. Pallua, and M. Eichlseder. *Finding Collisions for Round-Reduced Romulus-H*. FSE 2023; IACR ToSC 2023(1), 67–88. [DOI](https://doi.org/10.46586/tosc.v2023.i1.67-88) · [ePrint 2022/1630](https://eprint.iacr.org/2022/1630)
