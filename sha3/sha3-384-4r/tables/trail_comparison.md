# Differential suffixes and exact state data

The baseline is Huang et al. [[HBDM22]](../abstract_4r_sha3_384_practical_collision.md#ref-hbdm22), Table 4, p. 247. The new trail is `SF0#8_dz55`; its two continuations match the collision traces.

## Transition comparison

| Quantity | [[HBDM22]](../abstract_4r_sha3_384_practical_collision.md#ref-hbdm22) characteristic | This work |
| --- | ---: | ---: |
| Active five-bit positions at connector output $\Delta\alpha_1$ | 228 | 251 |
| $\mathrm{wt}(\Delta\alpha_1)$ | 600 | 652 |
| $\mathrm{wt}(\Delta\beta_1)$ | 22 | 20 |
| Active $\chi_1$ positions | 8 | 8 |
| First suffix transition weight | 26 | **24** |
| $\mathrm{wt}(\Delta\beta_2)$ | 8 | 8 |
| Active $\chi_2$ positions | 7 | 7 |
| Second suffix transition weight | 15 | 15 per branch |
| Final digest-class weight | 1 | 1 per branch |
| Single-characteristic weight | 42 | 40 per branch |
| Aggregate weight used here | 42 | **39 across two branches** |

The selected connector target has greater activity but a lower first-transition weight. The two-bit transition improvement and one-bit aggregation gain together reduce the suffix weight by three bits.

## Reading the active-bit figure

A state consists of 25 lanes indexed $i=x+5y$, each containing bits $z=0,\ldots,63$, with $z=0$ the least significant bit. In [Figure 2](../figures/trail_comparison.pdf), rows represent lane indices $i$ and columns represent $z$. Each colored cell is an exact nonzero difference bit. Horizontal guides separate five-lane planes; vertical guides mark eight-bit groups, with labels at $z=0,16,32,48,63$.

The displayed boundaries are $\Delta\beta_i=\lambda(\Delta\alpha_i)$, immediately before $\chi_i$. Each inter-state arrow applies $\chi_i$, the round constant, and the next $\lambda$; equal round constants cancel in the difference. The final arrow evaluates the digest projection after $\chi_3$. The 384-bit digest comprises lanes 0–5.

- [Exact old and new state arrays](trail_states.json)
- [Published Table 4 extraction](../references/hbdm22_table4_states.json)
- [Editable figure](../figures/trail_comparison.tex)

## Witness traces

These weights refer to the second absorption, with rounds 0–3.

| Witness | $\mathrm{wt}(\Delta\alpha_0),\ldots,\mathrm{wt}(\Delta\alpha_4)$ | $\mathrm{wt}(\Delta\beta_0),\ldots,\mathrm{wt}(\Delta\beta_3)$ | Digest difference |
| --- | --- | --- | --- |
| 1660-bit pair | 817, 652, 8, 14, 23 | 675, 20, 8, 14 | 0 |
| 207-byte pair 0 | 767, 652, 8, 12, 27 | 695, 20, 8, 12 | 0 |
| 207-byte pair 1 | 767, 652, 8, 12, 22 | 695, 20, 8, 12 | 0 |
| 207-byte pair 2 | 767, 652, 8, 14, 27 | 695, 20, 8, 14 | 0 |
| 207-byte pair 3 | 767, 652, 8, 14, 29 | 695, 20, 8, 14 | 0 |

The common $\Delta\alpha_1,\Delta\beta_1,\Delta\alpha_2,\Delta\beta_2$ agree across all five witnesses. Branch A has intermediate weight 14; branch B has weight 12. The final internal differences vary while the first six lanes vanish.

The [complexity breakdown](complexity_breakdown.md) gives the model sum and its sampling assumption.
