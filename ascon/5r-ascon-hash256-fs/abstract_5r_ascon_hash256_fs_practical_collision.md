# The First Practical 5-round Free-Start Collisions for Ascon-Hash256

## Abstract

<!-- abstract:start -->
We present the first practical free-start collisions for 5-round Ascon-Hash256 with a prescribed nonzero input difference and full 256-bit digests, improving upon Fu et al. [[FLYS25]](#ref-flys25) (Cybersecurity 2025) in two steps. On their differential characteristic, backward partial-word partition absorption (B3PA) enforces 11 round 3 conditions during candidate generation, reducing nominal expected work from $2^{41}$ to $2^{30}$. Our new W299 characteristic enables 19 conditions to be absorbed, lowering the nominal cost further to $2^{22}$—a 19-bit improvement overall (approximately $2^{23.67}$ in candidate-equivalent work including elimination overhead). Our W299 implementation generates 20 complete collision pairs from 42,917,866 unique candidates in 0.181 seconds, and four implemented configurations yield 37 distinct full collision pairs. Two chosen initialization states have equal rate words, and message absorption merges the states by canceling the output rate difference. A representative collision pair and standalone verifier accompany these results.
<!-- abstract:end -->

## First practical 5-round FS collisions

Fu et al. [[FLYS25]](#ref-flys25) (Cybersecurity 2025) give practical collision pairs for 3-round and 4-round variants and a 5-round FS attack with nominal work $2^{41}$. We apply B3PA first on their characteristic and then on the new W299 characteristic.

Each configuration uses two chosen initialization states with a prescribed nonzero difference and equal rate words, producing complete 256-bit digests. Nominal work follows the convention of two state computations per unique candidate pair, with absorbed round 3 conditions satisfied during candidate generation.

| 5-round FS construction | Absorbed round 3 conditions | Nominal expected work | Complete collision pairs |
| --- | --- | --- | --- |
| Previous best: FLYS25 | 0 bits | $2^{41}$ | — |
| Step 1: original trail + B3PA | 11 bits | **$2^{30}$** | 5 pairs in 1.520 s |
| Step 2: W299 + B3PA | 19 bits | **$2^{22}$** | **20 pairs in 0.181 s** |

The two steps reduce the nominal cost exponent by 11 and 8 bits, respectively, for a 19-bit improvement overall. See the [results comparison](tables/results_comparison.md) for details.

The W299 batch averages $2^{21.033}$ candidates per complete collision, closely matching the $2^{21}$ expectation. Across four implemented configurations, we obtain 37 distinct collision pairs; detailed counts appear in the [experiment table](tables/experimental_validation.md).

**Implementation overhead.** Including measured elimination overhead gives approximately $2^{23.67}$ in candidate-equivalent work for W299; see the [cost decomposition](tables/complexity_breakdown.md) for the stage breakdown.

## A complete 5-round FS collision

Let $H_I^{[5]}$ start from the five-word state $I$ **before** its initial permutation. Apply `p[5]` once, absorb the padded message into word 0 with `p[5]` after every block, then squeeze four little-endian 64-bit words, applying `p[5]` between output words. Every call uses constants `87 78 69 5a 4b` in that order; encoding and padding follow [[NIST25]](#ref-nist25). This defines the reduced-round FS variant, with the chosen IV replacing the standard fixed initialization state.

The following pair is instance `fs-w299-01`. States are numerical 64-bit hexadecimal words in order $(x_0,x_1,x_2,x_3,x_4)$; messages and the digest are byte strings in transmission order. Display spaces and line breaks are not data. Each 8-byte message occupies one data block; padding adds a second absorbed block, `01 00 00 00 00 00 00 00`.

<!-- collision:fs-w299-01:start -->
**IV $I$ — five 64-bit numerical words**

<!-- collision-field:iv_a -->
```text
8fb0feded5c4bff4 b42bdb7a8d188b7a a72d806bc38bf408 f768016b592b4b7c
1062d9549c308d70
```

**IV $I'$ — five 64-bit numerical words**

<!-- collision-field:iv_b -->
```text
8fb0feded5c4bff4 b42bdb7a8d18897a a72d806bc38bf608 f768016b592b4b7c
1062d9549c308d70
```

**Message $M$ — 8 bytes, before padding**

<!-- collision-field:message_a -->
```text
0100000030112620
```

**Message $M'$ — 8 bytes, before padding**

<!-- collision-field:message_b -->
```text
09a1f539842a0466
```

**Common digest — 32 bytes**

<!-- collision-field:digest -->
```text
0a213e8eff558509 23cb681b269ae4c4 e54cc3e560aaa294 0fb24a3ee53f517f
```
<!-- collision:fs-w299-01:end -->

Thus $M\ne M'$ and $H_I^{[5]}(M)=H_{I'}^{[5]}(M')$. Here

$$
I\oplus I'=(0,2^9,2^9,0,0),\qquad
\Delta M=\mathtt{46223bb439f5a108}
$$

when the message difference is loaded as a little-endian word. The output of the initial permutation differs only in word 0; first-block absorption cancels that difference and merges the entire 320-bit state. Both computations then use identical continuation.

The [standalone Python verifier](verification/verify_collisions.py) checks these five code blocks against the [complete 37-pair data](verification/fs_collisions.json), every prescribed round transition, full-state merging, padding, and all 256 output bits. It requires only Python 3 and its standard library. From this presentation directory, run:

```sh
python3 verification/verify_collisions.py --report verification/verification_report.json
```

Expected result: `verified_fs_pairs: 37`, with `fs-w299-01` as the displayed pair. The [experiment table](tables/experimental_validation.md) records the provenance of the messages and digests.

## 5-round attack mechanism

The FLYS25 2-round connector solves the differential conditions in rounds 4 and 5. The remaining prefix is checked backward, with modeled exponents $(w_1,w_2,w_3)=(2,6,32)$.

B3PA partitions the inverse S-box domain into four affine blocks. Within each selected block, the relevant inverse S-box coordinates are affine, allowing round 3 conditions to join the connector's linear system. Generated candidates therefore satisfy these conditions before filtering. Absorbing 11 conditions on the original trail leaves modeled exponent $2+6+(32-11)=29$; absorbing 19 on W299 leaves $2+6+(32-19)=21$. The corresponding nominal costs are $2\cdot2^{29}=2^{30}$ and $2\cdot2^{21}=2^{22}$. The [cost decomposition](tables/complexity_breakdown.md) includes the work of constructing and solving these systems.

![Construction of the first practical 5-round FS collisions](figures/technical_route.png)

**Figure 1.** W299 construction based on the 2-round connector of [[FLYS25]](#ref-flys25): green marks conditions enforced by the connector, including the absorbed part of $R_3$, while yellow marks residual differential propagation. The probabilities use the conditional sampling model, and band geometry is schematic. After $X^6=P(Y^5)$, message absorption cancels the rate difference and merges the 320-bit states, yielding equal 256-bit digests.

[Editable TikZ](figures/technical_route.tex) · [Vector PDF](figures/technical_route.pdf)

## Supporting tables

- [Comparison with the previous best 5-round FS attack](tables/results_comparison.md)
- [Stage-by-stage complexity](tables/complexity_breakdown.md)
- [Experiments and validation](tables/experimental_validation.md)
- [Round profiles and the complete W299 characteristic](tables/trail_comparison.md)

## References

- <a id="ref-nist25"></a>**[NIST25]** M. Sönmez Turan et al. *Ascon-Based Lightweight Cryptography Standards for Constrained Devices: Authenticated Encryption, Hash, and Extendable Output Functions*. NIST SP 800-232, August 2025. [Official standard](https://doi.org/10.6028/NIST.SP.800-232), §3, Algorithm 5, and Appendix A.
- <a id="ref-flys25"></a>**[FLYS25]** Q. Fu, Y. Luo, Q. Yang, and L. Song. *Preimage and collision attacks on reduced Ascon using algebraic strategies*. Cybersecurity 8, article 34, 2025. [Published paper](https://doi.org/10.1186/s42400-024-00340-7), §4.6 (complexity in §4.6.4), Figure 10, and Appendix D.
