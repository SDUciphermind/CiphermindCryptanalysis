# Realized 6-round differential trails

The round input and S-box output differences are $\alpha_i=\Delta X_i$ and $\beta_i=\Delta S(X_i\oplus C_i)$; linear propagation satisfies $\alpha_{i+1}=P(\beta_i)$. Here $s_i$ is the number of active S-boxes and $w_i$ is the sum of their DDT weights. Bit $j$ of each word forms S-box column $j$, encoded as $(x_0,x_1,x_2,x_3,x_4)$ with $x_0$ the most significant bit of the 5-bit S-box input. Numerical word differences are independent of how message bytes are printed.

All 6 witnesses have active-column profile $(1,5,18,48,34,4)$. The following raw weights are derived from their actual intermediate values. The plane-adjusted values use the adjacent-interface model described in the [complexity table](complexity_breakdown.md).

| Witness | Round weights $w_0,\ldots,w_5$ | Raw $W$ / modeled $W_{\mathrm{eff}}$ |
| --- | --- | --- |
| NIST 1 | 2, 16, 52, 159, 95, 8 | 332 / 330 |
| NIST 2 | 2, 16, 52, 160, 94, 8 | 332 / 330 |
| NIST 3 | 2, 16, 52, 159, 96, 8 | 333 / 332 |
| NIST 4 | 2, 16, 52, 159, 97, 8 | 334 / 333 |
| NIST 5 | 2, 16, 52, 160, 96, 8 | 334 / 332 |
| Prefix 1 | 2, 16, 52, 159, 94, 8 | 331 / 330 |

## Representative NIST Witness 3

This is the full-output pair printed in the [main result](../abstract_6r_ascon_hash256_sfs_practical_collision.md). Its constants are `96 87 78 69 5a 4b`; $W=333$, the adjacent-plane multiplier is 2, and the modeled effective weight is 332.

| Round | Active S-boxes | DDT weight |
| --- | ---: | ---: |
| $R_0$ (`96`) | 1 | 2 |
| $R_1$ (`87`) | 5 | 16 |
| $R_2$ (`78`) | 18 | 52 |
| $R_3$ (`69`) | 48 | 159 |
| $R_4$ (`5a`) | 34 | 96 |
| $R_5$ (`4b`) | 4 | 8 |

Exact 320-bit differences are listed as five numerical words in order $(x_0,x_1,x_2,x_3,x_4)$. Each block uses two lines per state for readability.

**Round 0 (`96`)**

```text
alpha = 0000000000001000 0000000000000000 0000000000000000
        0000000000000000 0000000000000000
beta = 0000000000000000 0000000000001000 0000000000000000
        0000000000000000 0000000000001000
```

**Round 1 (`87`)**

```text
alpha = 0000000000000000 0000002000009000 0000000000000000
        0000000000000000 0000000800001020
beta = 0000000000000000 0000002800008020 0000002000008000
        0000002000008000 0000000800001020
```

**Round 2 (`78`)**

```text
alpha = 0000000000000000 5000006840048120 000000308000c200
        4000002008108020 4400000000001000
beta = 440000400814c220 4400001048101200 50000078c0044320
        54000078c814d300 0000006008101100
```

**Round 3 (`69`)**

```text
alpha = 5d082ac4481cc722 449020b608188202 f9400045430673bc
        fd952a78d61ab23e 3004086848003122
beta = 994902a2951a8108 501900040000d796 ac4000f3410cd38c
        70c90a270d0ab4aa a51520089e16971c
```

**Round 4 (`5a`)**

```text
alpha = 98c0010221def982 d8d1018b2ca65924 c8d100892c8e8904
        0000000101da7082 98100103017830a2
beta = 0000000000000000 d8d1018b2c86e924 0000000001fab082
        0000000000000000 0000000000000000
```

**Round 5 (`4b`)**

```text
alpha = 0000000000000000 0800000001000201 0800000001000201
        0000000000000000 0000000000000000
beta = 0800000001000201 0000000000000000 0000000000000000
        0000000000000000 0000000000000000
```

**Output difference after round 5**

```text
1840011081000221 0000000000000000 0000000000000000
0000000000000000 0000000000000000
```

The first word equals the second message-block difference. The four capacity words are zero, so absorption of the second blocks merges the complete state. Raw DDT weight 333 is a trail metric; it is not the attack-time exponent.

All derived round differences are available in [verification_summary.json](../verification/verification_summary.json). Source: [[ART]](../abstract_6r_ascon_hash256_sfs_practical_collision.md#ref-art), Section 4, and the accompanying state-pair data.
