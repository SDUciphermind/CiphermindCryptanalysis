# Theoretical Mathematics

## Algebraic approximation under tilting

Chi Zhang. [A Topological Obstruction to Algebraic Approximation under Tilting](Hexagon-Tilting-Chi-Zhang.pdf). Hexagon preprint, December 2026.

The draft proposes a counterexample to the global approximation statement in [Conjecture 2.15 of Scholze’s survey](https://arxiv.org/pdf/1303.5948#page=9). The [Lean 4 project](Tilting-Obstruction-Lean.zip) includes the supplied `paths-delta.txt` change record. Its existing formal result is conditional; this archive alone does not establish that the revised paper has been fully formalized.

The draft has not been peer-reviewed.

## Weight-monodromy for Calabi–Yau threefolds

Chi Zhang. [The weight-monodromy conjecture for Calabi–Yau threefolds](CY3-Weight-Monodromy.pdf). Research draft, December 2026. Theorem 1.1 addresses smooth projective threefolds with torsion canonical bundle over finite extensions of Qp for p > 5. Earlier results include [Ito's theorem for certain strictly semistable threefolds](https://doi.org/10.1155/S1073792804130250).

The [Lean 4 formalization material](CY3-Weight-Monodromy-Lean-Materials.zip) contains the supplied `inputs.txt` declaration listing and a scope note. No standalone `.lean` project was supplied, so this package does not verify the paper's main theorem. The draft cites the external inputs [SR26] and [OAI26] for its general conclusion and has not been peer-reviewed.
