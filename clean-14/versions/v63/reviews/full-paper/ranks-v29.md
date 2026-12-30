# The quantifier convention in the fixed-tree comparison

The adversarial reading of [v29](../../versions/v29/paper.tex#L616-L643) asked whether the implications tested by Place at rank \(q\) cover the prenex fragment used in the limiting argument, including the empty word.

[Place, LICS 2015, §II, p. 2, “First-Order Logic”](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=2) gives the precise convention. With \(i\) blocks the first is existential. With strictly fewer blocks either initial quantifier is allowed. The latter clause matters for empty words and is more informative than the short description in the opening of the paper. [Section III.A](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=3) uses the rank comparisons and [§IV.B](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=6) uses them on trees.

Thus \(\forall x\, (x\ne x)\) and \(\exists x\, (x=x)\) are both available when \(i\ge2\), forcing agreement on emptiness. The latter remains available for \(i=1\). The only language at the first half-level over the trivial base containing \(\varepsilon\) is \(A^*\). This justifies the exceptional case independently of prenex conversion on nonempty words. No identification of the two syntaxes rank by rank is required. The [earlier checks](sources-v28.md) concern the same word domain, logical signature and fixed-shape implication.
