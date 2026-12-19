# Technical Improvements and Stage-by-Stage Complexity Breakdown

## Key structural improvements over prior fixed-IV rebound attacks

1. **Inverse key-schedule release of $\Delta w_0$ (`Original single-trail bottleneck` $\rightarrow$ `Closed-form multi-trail aggregation`)**:
   - *Prior bottleneck*: In standard single-characteristic rebound attacks on fixed-IV AES-192-DM (such as the 3-block 7-round framework of Tang et al. [[TQHD26]](../abstract_7r_8r_aes_192_dm_practical_collision.md#ref-tqhd26)), fixing the key-schedule characteristic fixes $\Delta K_0 = (\Delta w_0, \Delta w_1, \Delta w_2, \Delta w_3)$, which locks $\Delta X_0 = \Delta K_0$ at a fixed $H_0 = IV$ and forces an extra prefix connector block $M_0$ to randomize the chaining state.
   - *New mechanism*: Using the inverse AES-192 key-schedule identity $w_0 = w_6 \oplus g(w_5)$, we treat $\Delta w_0 = \Delta w_6 \oplus \Delta g(w_5)$ as an unconstrained dependent output of $w_5$. This removes all $g(w_5)$ differential constraints while keeping $\Delta w_6, \dots, \Delta w_{35}$ and the round-2 inbound interface $\Delta Y_2 = [b, 0, 0, 0]^4$ invariant, expanding the inbound capacity to $192 - 6 - 128 = 58$ bits per fixed incoming chaining state and eliminating Block 0 completely.
2. **Closed-form $\mathrm{GF}(2^8)$ column inversion and 4-S-box early outbound rejection**:
   - Pre-inverting the column-level `MixColumns` coupling matrices over $\mathrm{GF}(2^8)$ resolves each inbound check in $O(1)$ arithmetic operations with $0\text{ B}$ of dynamic candidate storage, while evaluating $X_3[8] \in \mathrm{DDT}[a][b]$ filters the first $6$-bit round-3 outbound condition at an amortized cost of $5.2\text{--}6.15$ S-boxes per candidate in Block 2.

---

## Stage-by-stage complexity: 8-round AES-192-DM (2-block fixed-IV, $148$ S-boxes per block)

Parameters: $(a, b) = (\mathtt{0x02}, \mathtt{0x14})$ with $\lvert\mathrm{DDT}[\mathtt{0x02}][\mathtt{0x14}]\rvert = 4$; outbound probability across rounds 3 to 7 is $p_{\mathrm{out}} = 2^{-(6+6+12+6+0)} = 2^{-30}$ in both blocks, yielding intermediate chaining difference $\Delta H_1 = [\mathtt{02}, 0, 0, 0]^4$ and final digest difference $\Delta H_2 = 0^{128}$.

| Stage / ID | Calls or candidates | Cost per call | Time contribution | Live memory | Conditions / source |
| --- | --- | --- | --- | --- | --- |
| `D1` (Block 1 multi-trail solver) | $2^{30.0135}$ inbound-outbound trials ($1,024$ keys per Check-B hit) | $56.2$ S-boxes ($0.3797$ AES-8r) | $2^{35.8260}$ S-boxes ($2^{28.6165}$ AES-8r) | $0\text{ B}$ | Canonical $w_5[1]$ excludes branch swaps; produces valid $(H_1, H'_1)$ with $\Delta H_1 = [\mathtt{02},0,0,0]^4$ |
| `D2` (Block 2 multi-trail solver) | $2^{34.8230}$ Col-3 checks ($2^{-4.8230}$ keys/check $\rightarrow 2^{30}$ keys) | $6.15$ S-boxes ($0.0416$ AES-8r) | $2^{37.4436}$ S-boxes ($2^{30.2341}$ AES-8r) | $0\text{ B}$ | Takes $(H_1, H'_1)$ from `D1`; 4-S-box $X_3[8]$ filter + rounds 4–7 check for $\Delta H_2 = 0^{128}$ |
| Final verification | $1$ colliding 2-block pair | $4$ AES-8r calls | $2^{2.0}$ AES-8r | $0\text{ B}$ | Direct full 8-round Davies-Meyer recomputation |

### Total 8-round expected work and memory

One full 8-round AES-192 evaluation computes $16 \times 8 + 5 \times 4 = 148$ S-boxes. Under the independent-round outbound differential transition and multi-trail disjointness model (with single-trial outbound success probability $q = 2^{-30}$ per block once valid inbound keys are enumerated), the expected total work to obtain one complete 2-block collision is

$$
T_{8\mathrm{r}} = T_{D_1} + T_{D_2} + T_{\mathrm{verify}} = \frac{2^{30.0135}\times 56.2 + 2^{34.8230}\times 6.15}{148} + 4 \approx 2^{28.6165} + 2^{30.2341} \approx 2^{30.6411}\text{ AES-8r evaluations}
$$

and the algorithmic peak live table memory is

$$
M_{\mathrm{peak},8\mathrm{r}} = 0\text{ B}.
$$

---

## Stage-by-stage complexity: 7-round AES-192-DM (2-block fixed-IV, $132$ S-boxes per block)

Parameters: $(a, b) = (\mathtt{0x75}, \mathtt{0xfe})$ with $\lvert\mathrm{DDT}[\mathtt{0x75}][\mathtt{0xfe}]\rvert = 4$ and $y_6 = 2b \oplus a = \mathtt{0x92}$ ($\lvert\mathrm{DDT}[\mathtt{0x75}][\mathtt{0x92}]\rvert = 2$); outbound probability across rounds 3 to 6 is $p_{\mathrm{out}} = 2^{-(6+6+12+7)} = 2^{-31}$ in both blocks, with intermediate chaining difference $\Delta H_1 = [\mathtt{00}]^8 \parallel [\mathtt{75}, \mathtt{fe}, \mathtt{fe}, \mathtt{19}] \parallel [\mathtt{00}]^4$.

| Stage / ID | Calls or candidates | Cost per call | Time contribution | Live memory | Conditions / source |
| --- | --- | --- | --- | --- | --- |
| `D1` (Block 1 multi-trail solver) | $2^{31.1502}$ inbound-outbound trials ($1,024$ keys per Check-B hit) | $56.0$ S-boxes ($0.4242$ AES-7r) | $2^{36.9576}$ S-boxes ($2^{29.9132}$ AES-7r) | $0\text{ B}$ | Canonical $w_5[1]$ excludes branch swaps; produces $(H_1, H'_1)$ matching $\Delta H_1$ |
| `D2` (Block 2 multi-trail solver) | $2^{40.9543}$ Col-3 checks ($2^{-9.9543}$ keys/check $\rightarrow 2^{31}$ keys) | $5.2$ S-boxes ($0.0394$ AES-7r) | $2^{43.3328}$ S-boxes ($2^{36.2884}$ AES-7r) | $0\text{ B}$ algorithmic ($4.375\text{ MiB}$ read-only LUTs) | 7 inactive $X_0$ bytes ($w_3 = 0$); expands $16$ keys per Check-B hit to reach $\Delta H_2 = 0^{128}$ |
| Final verification | $1$ colliding 2-block pair | $4$ AES-7r calls | $2^{2.0}$ AES-7r | $0\text{ B}$ | Direct full 7-round Davies-Meyer recomputation |

### Total 7-round expected work and memory

One full 7-round AES-192 evaluation computes $16 \times 7 + 5 \times 4 = 132$ S-boxes. Under the same independent-round differential transition and multi-trail disjointness model ($q = 2^{-31}$ outbound pass probability per valid inbound key), the expected total work is

$$
T_{7\mathrm{r}} = T_{D_1} + T_{D_2} + T_{\mathrm{verify}} = \frac{2^{31.1502}\times 56.0 + 2^{40.9543}\times 5.2}{132} + 4 \approx 2^{29.9132} + 2^{36.2884} \approx 2^{36.3057}\text{ AES-7r evaluations}.
$$

No candidate-addressed dynamic hash table is stored ($M_{\mathrm{peak},7\mathrm{r}}^{\mathrm{alg}} = 0\text{ B}$); our multi-threaded C++17 implementation precomputes $4,587,520\text{ B}$ ($4.375\text{ MiB}$) of static read-only S-box/DDT helper lookup tables shared in L3 cache across all 64 worker threads.
