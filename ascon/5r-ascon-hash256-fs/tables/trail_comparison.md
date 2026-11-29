# 5-round FS characteristics

$X^i$ is the state before the round constant; $Y^i$ is the S-box output. Constants cancel in differences, and $\Delta X^{i+1}=P(\Delta Y^i)$. Tuples list words 0 through 4; bit $c$ has value $2^c$. A five-bit column is $16x_0+8x_1+4x_2+2x_3+x_4$. State words are numerical hexadecimal values; message words use little-endian loading.

The canceling rate word is $\Delta M=\Sigma_0(\Delta Y^r_0)$, after the final diffusion, and $W$ denotes the round-wise product-DDT weight of the characteristic.

| Characteristic | Active S-boxes by round | Weights by round | $W$ | Canceling rate word |
| --- | --- | --- | ---: | --- |
| fs-baseline | 1, 3, 11, 40, 41 | 2, 6, 32, 127, 133 | 300 | `7f804d28077b2ada` |
| fs-w297 | 1, 3, 11, 44, 38 | 2, 6, 32, 137, 120 | 297 | `0e2487773a3efbb5` |
| fs-w299 | 1, 3, 11, 46, 38 | 2, 6, 32, 143, 116 | 299 | `46223bb439f5a108` |

The baseline and original-trail B3PA experiments use the same complete characteristic from [[FLYS25]](../abstract_5r_ascon_hash256_fs_practical_collision.md#ref-flys25). W297 and W299 are distinct characteristics with the same prefix weights $(2,6,32)$. B3PA absorbs 11, 17, and 19 round 3 conditions on these three trails, respectively; the [cost decomposition](complexity_breakdown.md) gives the resulting conditional exponents and nominal work. Every permutation uses the 5-round constants `87 78 69 5a 4b`.

## Complete differences: fs-w299

| Round | Input difference | S-box output difference |
| ---: | --- | --- |
| 1 | `0000000000000000`<br>`0000000000000200`<br>`0000000000000200`<br>`0000000000000000`<br>`0000000000000000` | `0000000000000200`<br>`0000000000000000`<br>`0000000000000000`<br>`0000000000000000`<br>`0000000000000000` |
| 2 | `0040200000000200`<br>`0000000000000000`<br>`0000000000000000`<br>`0000000000000000`<br>`0000000000000000` | `0040200000000200`<br>`0040200000000200`<br>`0000000000000000`<br>`0000000000000000`<br>`0000000000000000` |
| 3 | `0000000800020200`<br>`0241200400009240`<br>`0000000000000000`<br>`0000000000000000`<br>`0000000000000000` | `0000000800020000`<br>`0001000800020000`<br>`0241200400009240`<br>`0241200c00029240`<br>`0240200400009040` |
| 4 | `4020000800030080`<br>`1009044800120200`<br>`0368b4861000d929`<br>`db61b164930492e5`<br>`8044a00c2801b170` | `49211562bb070b55`<br>`4a4424062b0632f4`<br>`d24001e60212482c`<br>`4a44b18e3b15dabc`<br>`8b4d15289307a185` |
| 5 | `183b09120bba0a1e`<br>`143308529ba32d1e`<br>`082901129b13251a`<br>`08080580005c0240`<br>`14120cd200e4084c` | `1c3b0dd29bff2f5e`<br>`0000000000000000`<br>`0000000000000000`<br>`0000000000000000`<br>`0000000000000000` |
