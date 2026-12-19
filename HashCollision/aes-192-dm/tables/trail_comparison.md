# Parameterized Multi-Trail Differential Structure for 7-Round and 8-Round AES-192-DM

Both attacks instantiate a parameterized family of related-key differential trails (a multi-trail collection across rounds $0\text{--}2$ converging to a deterministic truncated-to-exact outbound trail across rounds $3\text{--}7$ or $3\text{--}6$). Multiples $2b$ and $3b$ denote multiplication in $\mathrm{GF}(2^8) = \mathbb{F}_2[x]/(x^8+x^4+x^3+x+1)$.

- **8-round parameters**: $(a, b) = (\mathtt{0x02}, \mathtt{0x14})$, $2b = \mathtt{0x28}$, $3b = \mathtt{0x3c}$, $\lvert\mathrm{DDT}[a][b]\rvert = 4$.
- **7-round parameters**: $(a, b) = (\mathtt{0x75}, \mathtt{0xfe})$, $2b = \mathtt{0xe7}$, $3b = \mathtt{0x19}$, $y_6 = 2b \oplus a = \mathtt{0x92}$, $\lvert\mathrm{DDT}[a][b]\rvert = 4$, $\lvert\mathrm{DDT}[a][y_6]\rvert = 2$.

## Table A: Key-schedule word differences $\Delta w_0, \dots, \Delta w_{11}$ (rounds $0\text{--}2$ trunk)

| Key word | 4-byte difference $\Delta w_i$ | Key word | 4-byte difference $\Delta w_i$ | Role / constraint |
| --- | --- | --- | --- | --- |
| $w_0$ | $[2b, b, b, 2b] \oplus \Delta g(w_5)$ | $w_6$ | $[2b, b, b, 2b]$ | $\Delta w_0$ unconstrained ($w_0 = w_6 \oplus g(w_5)$) |
| $w_1$ | $[2b, b, b, 2b]$ | $w_7$ | $[0, 0, 0, 0]$ | Linear propagation; $0$ S-box constraints |
| $w_2$ | $[a, 0, 0, 0]$ | $w_8$ | $[a, 0, 0, 0]$ | Linear propagation; $0$ S-box constraints |
| $w_3$ | $[0, 0, 0, 0]$ | $w_9$ | $[a, 0, 0, 0]$ | Inactive column $w_3$ provides free key bytes |
| $w_4$ | $[2b, b, b, 3b]$ | $w_{10}$ | $[2b \oplus a, b, b, 3b]$ | Linear propagation; $0$ S-box constraints |
| $w_5$ | $[2b, b, b, 3b]$ | $w_{11}$ | $[a, 0, 0, 0]$ | $\Delta g(w_{11}) = [0, 0, 0, b]$ ($2^{-6}$, solved inbound) |

*Note:* Across $w_{12}, \dots, w_{35}$, all remaining nonlinear key-schedule words ($w_{17}, w_{23}, w_{29}$) have zero difference in their active `SubWord` positions (`0` outbound key-schedule active S-boxes in both 7-round and 8-round attacks; $5$ active key-schedule S-boxes total per block: $4$ in $g(w_5)$ absorbed freely into $\Delta w_0$, plus $1$ in $g(w_{11})$ solved during the inbound phase).

## Table B: Round-by-round state active S-boxes and outbound transition probabilities

Probabilities in rounds $3\text{--}7$ (8-round) and rounds $3\text{--}6$ (7-round) are derived from exact AES DDT cell cardinalities under the independent-round transition model and verified on the forged colliding pairs in [`../verification/collisions.json`](../verification/collisions.json).

| Round index | Phase | Active state S-boxes (8-round `D1`/`D2`) | Active state S-boxes (7-round `D1` / `D2`) | State difference & transition condition | Outbound probability (8-round / 7-round) |
| --- | --- | :---: | :---: | --- | :---: |
| $R_0$ (round 1) | Inbound (multi-trail) | $7$ / $7$ | $7$ / $9$ | $\Delta X_0 = \Delta H_{\mathrm{in}} \oplus \Delta K_0$ varies freely with $\Delta g(w_5)$ | Solved in closed form ($O(1)$) |
| $R_1$ (round 2) | Inbound (multi-trail) | $12$ / $12$ | $12$ / $12$ | Coupled via $\mathrm{GF}(2^8)$ column inverses (`Check A`, `Check B`) | Solved in closed form ($O(1)$) |
| $R_2$ (round 3) | Inbound boundary | $4$ / $4$ | $4$ / $4$ | Converges to $\Delta Y_2 = [b, 0, 0, 0]^4 \rightarrow \Delta X_3 = [0^8, a, 0^7]$ | Solved in closed form ($O(1)$) |
| $R_3$ (round 4) | Outbound | $1$ | $1$ | $\Delta X_3[8] = a \rightarrow \Delta Y_3[8] = b$ (4-S-box early filter) | $2^{-6}$ / $2^{-6}$ |
| $R_4$ (round 5) | Outbound | $1$ | $1$ | $\Delta X_4[0] = a \rightarrow \Delta Y_4[0] = b$ | $2^{-6}$ / $2^{-6}$ |
| $R_5$ (round 6) | Outbound | $2$ | $2$ | $\Delta X_5[0,4] = (a, a) \rightarrow \Delta Y_5[0,4] = (b, b)$ | $2^{-12}$ / $2^{-12}$ |
| $R_6$ (round 7) | Outbound (final in 7r) | $1$ | $1$ | $\Delta X_6[8] = a \rightarrow \Delta Y_6[8] = b$ (8r) or $2b \oplus a$ (7r, no `MC`) | $2^{-6}$ / $2^{-7}$ |
| $R_7$ (round 8) | Outbound (final in 8r) | $0$ | — | $\Delta X_7 = 0^{128} \rightarrow \Delta Y_7 = 0^{128}$, $\Delta E = \Delta K_8 = [a,0,0,0]^4$ | $1$ / — |
| **Total** | **Inbound + Outbound** | **$28$ state + $5$ KS** | **$28$ (`D1`) / $30$ (`D2`) state + $5$ KS** | **Block 1 produces $\Delta H_1$; Block 2 cancels $\Delta E(H_1) = \Delta H_1$** | **$2^{-30}$ / $2^{-31}$ per block** |
