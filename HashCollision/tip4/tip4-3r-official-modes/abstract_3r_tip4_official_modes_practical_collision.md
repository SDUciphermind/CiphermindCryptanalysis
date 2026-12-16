# First Practical Full 256-Bit Collisions on 3-Round Tip4 in Both Official Modes

<!-- Abstract: 100–200 English words; actual count: 179 (excluding math and citation links). -->

## Abstract

<!-- abstract:start -->
We present the first practical full 256-bit collisions on 3-round Tip4 [[Sal23]](#ref-sal23) in both official sponge modes. In the fixed-length mode with $IV=(1,1,1,1)$ we give two distinct 12-word messages with the same digest. In the variable-length mode ($IV=0^4$, `10*` padding, overwrite absorption) we give two distinct first blocks with the same 256-bit capacity, so every common suffix yields a full collision. The previous best 3-round Tip4 collision attack, by Liu et al. [[LKG+24]](#ref-lkg24) at FSE 2025 (ToSC 2024(4)), costs $2^{66.8}$ field operations; their experiments reached a near collision on 2 of the 4 digest words, and they did not analyse the variable-length mode.

Keeping their two-stage structure, we choose a homogeneous round-1 kernel that makes the Stage-2 system invariant under seventh roots of unity, lowering its ideal degree from $42^4$ to $444{,}528$. Instead of FGLM, we evaluate a nested resultant through small Bézoutian matrices and number-theoretic transforms, interpolate it and find its roots. Both modes cost $2^{51.2}$ field multiplications per Stage-1 seed ($2^{51.9}$ expected), 15.5 bits below [[LKG+24]](#ref-lkg24), with under 1 GiB of memory per node; the two collisions took 10.9 h and 7.1 h on CPU clusters.
<!-- abstract:end -->

## Results overview

Target: Tip4 [[Sal23]](#ref-sal23), a member of the Tip5 family [[SLS+23]](#ref-sls23) over $p=2^{64}-2^{32}+1$ with a 16-word state (rate 12, capacity 4), four split-and-lookup (S&L) S-boxes, twelve $x^7$ boxes and 5 full rounds, reduced to 3 rounds, with a 4-word (256-bit) digest. The fixed-length mode hashes one 12-word message with the capacity set to $IV=(1,1,1,1)$. The variable-length mode starts from $IV=0^4$, pads with a single 1 followed by zeros to a multiple of 12 words, and absorbs each block by overwriting the rate; an inner collision (equal capacity after the first block) extends to every common suffix. Work is counted in $\mathbb{F}_p$ multiplications; one 3-round Tip4 evaluation costs 936 ($2^{9.87}$).

| Result (3-round Tip4, 256 bits) | Mode | Total work ($\mathbb{F}_p$ operations unless noted) | Complete instances / measured time |
| --- | --- | ---: | --- |
| Generic birthday bound / generic inner collision | Both | $2^{128}$ hash or permutation calls | — |
| Bak and Perrin [[BP25]](#ref-bp25) (ToSC 2025(2); FSE 2026), adaptation estimate | Fixed-length | $2^{104}$ | Theoretical estimate |
| Liu et al. [[LKG+24]](#ref-lkg24) (ToSC 2024(4); FSE 2025), Sect. 5.3 | Fixed-length | $2^{66.8}$ | Theoretical; practical 2-of-4-word near collision only |
| Liu et al. [[LKG+24]](#ref-lkg24) | Variable-length | Not analysed | — |
| **This work** | **Fixed-length** | **$2^{51.2}$ per seed** ($2^{51.9}$ expected) | **1 full 256-bit pair**, 10.9 h on 5 CPU nodes, $<1$ GiB per node |
| **This work** | **Variable-length** | **$2^{51.2}$ per seed** ($2^{51.9}$ expected) | **1 inner collision** (every suffix collides), 7.1 h on a CPU cluster, $<1$ GiB per node |

## Representative collision pairs

### Fixed-length mode

The pair below collides under 3-round Tip4 in the fixed-length mode: the state is $M\parallel IV$ with $IV=(1,1,1,1)$, the official round constants of the first 3 rounds are used, and the digest is the first 4 words of the permutation output. Each field element in $[0,p-1]$ is printed as a 16-digit big-endian hexadecimal integer, the same convention as the pairs printed in [[LKG+24]](#ref-lkg24). The message fills the 12-word rate exactly; the fixed-length mode applies no padding.

**Fixed-length IV (4 field elements, official value)**

```text
0000000000000001 0000000000000001 0000000000000001 0000000000000001
```

**Message M (12 field elements, 768 bits)**

```text
3f96dd8d0caa958e 2ce11764b04f5575 69fd1812cd16c4de 43cd97ed3efbeb4e
570b0786dea84f01 3f6a351723509a7b c52e18ac3528af69 bfc1706651a87cb9
d7e3d4b162f13598 0cf1998ee82003c7 6fcc45717f573aad 29fb97914da60911
```

**Message M' (12 field elements, 768 bits)**

```text
39c437aa3ca17adb 8b86f6ed6a2b67cf f02cabd4b6a57fe4 7ea27d187255fc83
6ad5c3ada8b37c00 d67ad8baa92d3cd9 cc270f725255aec6 83411902e3f90a28
d657ea76ad54c87e ab57b547b20f0198 5bc78c46ee155b50 246b9b36f376670a
```

**Common digest (4 field elements, 256 bits)**

```text
26cbf898c527416d 5b94b07d43b6c671 874cfadd33202386 877a613c8055c819
```

### Variable-length mode

The two first blocks below are absorbed into the zero state $0^{12}\parallel IV$ with $IV=0^4$ and permuted with the official round constants of the first 3 rounds. Each field element in $[0,p-1]$ is printed as a 16-digit big-endian hexadecimal integer. After the first permutation the four capacity words agree; the rate words differ but are overwritten by the next block. For any common suffix $X$, the padded messages $B\parallel X\parallel 1\parallel 0^{*}$ and $B'\parallel X\parallel 1\parallel 0^{*}$ therefore have identical 16-word states after the second block and identical digests.

**First block B (12 field elements, 768 bits)**

```text
ad5ccbdb215c00cb 0e1f3e76ac44505d bf7022716ba6039c f98f079e911c3825
ad65f560aece4487 c569aadda9083931 edf2fe51ddc74c77 4d2f5d40a8d85461
72f68d9677f57e19 9f01b4140669adef 906bcd5a4e0a77d1 1520edebf8db033c
```

**First block B' (12 field elements, 768 bits)**

```text
234d859b49b0201b f79b676207908631 0adfbff43c0a34bc eb5f87e4d15fd5dd
a457425683af8260 350b1d9479df1c12 3d32028d0e67f6c4 1d63b9129a5b5607
a601776de622be29 75bc647c5b7527e2 31a0e05b023a4041 455dca380d9a085b
```

**Common capacity after the first block (4 field elements, 256 bits)**

```text
aa813d1881f47259 8f945fc1c263f713 8af895a4d21d37bd d1654a7a6a72d138
```

**Common digest for the empty suffix, $H(B)=H(B')$ (4 field elements, 256 bits)**

```text
e24e236173c0eb7c 37a297e1c02d27b1 4096d6d0630ec195 089e6e23f447b34b
```

Whitespace only separates 64-bit field elements.

[Verification program (Python)](verification/verify_collisions.py) · [Machine-readable pairs and suffix checks](verification/collisions.json)

```bash
python3 verification/verify_collisions.py --markdown abstract_3r_tip4_official_modes_practical_collision.md
```

Requires only the Python 3 standard library. The script re-derives the round constants with BLAKE3, checks the 7 official Tip5 test vectors and the official variable-length aggregate, and reproduces the 3-round pairs printed in [[LKG+24]](#ref-lkg24). It then recomputes both stored instances, including the variable-length suffixes of 0, 1, 12 and 25 words, and parses the blocks in both subsections above to confirm that they equal the stored instances and collide.

## Figures and tables

![Attack geometry of the 3-round fixed-length Tip4 collision](figures/tip4_3r_fixed_iv_geometry.png)

**Figure 1.** Geometry of the 3-round attack on Tip4 with the fixed IV. The Stage-1 connector (green) makes one S&L box ($s_1=1$, through a 1-byte transition of probability $2^{-7}$) and four $x^7$ boxes ($t_1=4$) active in round 2 and sets the offsets of $x^7$ boxes 8–15 to zero; round 2 then leaves all round-3 S&L boxes inactive with probability 1, and Stage 2 (yellow) solves four equations for the 256-bit digest collision. The framework follows [[LKG+24]](#ref-lkg24).

![Attack geometry of the 3-round Tip4 variable-length inner collision](figures/tip4_3r_varlen_inner_geometry.png)

**Figure 2.** Geometry of the 3-round inner collision. Rounds 1 and 2 are those of the fixed-IV attack: the Stage-1 connector (green) activates one S&L box ($s_1=1$, probability $2^{-7}$) and four $x^7$ boxes ($t_1=4$) in round 2, and round 3 has no active S&L box. Stage 2 (yellow) cancels the capacity words 12–15 instead of the digest words; the next block overwrites words 0–11, so the state difference $\Delta S'_0$ is zero for every common suffix. The two-stage framework follows [[LKG+24]](#ref-lkg24).

- [Results comparison](tables/results_comparison.md)
- [Technical improvements, complexity breakdown and experiments](tables/complexity_breakdown.md)
- Editable TikZ sources: [Figure 1](figures/tip4_3r_fixed_iv_geometry.tex), [Figure 2](figures/tip4_3r_varlen_inner_geometry.tex) · Vector PDFs: [Figure 1](figures/tip4_3r_fixed_iv_geometry.pdf), [Figure 2](figures/tip4_3r_varlen_inner_geometry.pdf)

## References

- <a id="ref-sls23"></a>**[SLS+23]** A. Szepieniec, A. Lemmens, J. F. Sauer, B. Threadbare, and Al-Kindi. *The Tip5 Hash Function for Recursive STARKs*. Cryptology ePrint Archive, Paper 2023/107, 2023. [ePrint 2023/107](https://eprint.iacr.org/2023/107).
- <a id="ref-sal23"></a>**[Sal23]** R. Salen. *Two Additional Instantiations from the Tip5 Hash Function Construction*. Technical note, Toposware, 2023. [PDF](https://toposware.com/paper_tip5.pdf).
- <a id="ref-lkg24"></a>**[LKG+24]** F. Liu, K. Koschatko, L. Grassi, H. Yan, S. Chen, S. Banik, and W. Meier. *Opening the Blackbox: Collision Attacks on Round-Reduced Tip5, Tip4, Tip4' and Monolith*. IACR Transactions on Symmetric Cryptology (ToSC), 2024(4), 97–137 (presented at FSE 2025). [Published paper](https://doi.org/10.46586/tosc.v2024.i4.97-137) · [ePrint 2024/1900](https://eprint.iacr.org/2024/1900).
- <a id="ref-bp25"></a>**[BP25]** A. Bak and L. Perrin. *On the Security of Split-and-Lookup-Based ZK-Friendly Primitives*. IACR Transactions on Symmetric Cryptology (ToSC), 2025(2), 87–123 (presented at FSE 2026). [Published paper](https://doi.org/10.46586/tosc.v2025.i2.87-123).
