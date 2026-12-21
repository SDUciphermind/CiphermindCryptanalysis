# First Practical Fixed-IV Collision on 12-Round Romulus-H

## Abstract

<!-- abstract:start -->
We present the first practical standard fixed-IV collision on 12-round Romulus-H v1.3, using SKINNY-128-384+ in Hirose double-block-length mode with the full 256-bit digest. Under the standard $IV = 0^{256}$, injective padding, and final-block domain separation, the release contains 13 verified 64-byte collision pairs. The 12-round attack has analytic work of $2^{24.45}$–$2^{24.96}$ SKINNY calls in the EA variant or $2^{27.38}$–$2^{27.49}$ in the Full-CF variant, with a 34.4 s end-to-end reproduction. The same standard model also yields 20 verified 11-round pairs, improving the previous practical 10-round collision limit.
<!-- abstract:end -->

## Results overview

Analytic work is measured in $\log_2$ SKINNY-128-384+ encryption calls at the target round count. One Hirose compression-function evaluation equals two cipher calls. Wall-clock measurements are reported separately. Both results use the standard fixed $IV = 0^{256}$.

| Target | Rounds | Analytic work (SKINNY calls) | Memory | Concrete evidence |
| :--- | :---: | :--- | :--- | :--- |
| Standard fixed-IV collision | 11 | $2^{24.1}$–$2^{26.1}$ | $O(1)$, $<1$ MiB | 20 verified pairs, 0.41–6.77 s GPU, 1.61 s median CPU |
| Standard fixed-IV collision | 12 | $2^{24.45}$–$2^{24.96}$ EA / $2^{27.38}$–$2^{27.49}$ Full-CF | $O(1)$ | 13 verified 64-byte pairs, 34.4 s end-to-end reproduction |

## Representative verified collision pairs

Whitespace in the hex blocks separates 8-byte groups. Both pairs use the standard fixed IV and match the full 256-bit digest.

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

## Verification status and scope

| Release package | Verifier result | Fixed-IV collision evidence |
| :--- | :--- | :--- |
| romulus_h_11r_collision_13r_sfs_release | verify_all.py 5/5 PASS | 20/20 verified 11-round pairs, representative hex and complexity audit |
| romulus_h_12r_collision_15r_sfs_release | verify_all.py 6/6 PASS | 13/13 verified 12-round pairs, representative hex and complexity audit |

The standalone verifiers include negative controls. The practical claims here refer to generated and checked full-digest collision pairs. The 13/14-round standard constructions without complete collision pairs are excluded.

## References

- **[GIKMP21]** C. Guo, T. Iwata, M. Khairallah, K. Minematsu, and T. Peyrin. *Romulus v1.3*. NIST LWC Finalist Specification, 2021. [Specification](https://csrc.nist.gov/CSRC/media/Projects/lightweight-cryptography/documents/finalist-round/updated-spec-doc/romulus-spec-final.pdf)
- **[NPE23]** M. Nageler, F. Pallua, and M. Eichlseder. *Finding Collisions for Round-Reduced Romulus-H*. FSE 2023; IACR ToSC 2023(1), 67–88. [DOI](https://doi.org/10.46586/tosc.v2023.i1.67-88) · [ePrint 2022/1630](https://eprint.iacr.org/2022/1630)
