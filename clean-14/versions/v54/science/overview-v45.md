# The two explanations in the proof overview

[Starting point](../versions/v44/paper.tex) · [Fresh student reading](../reviews/full-paper/independent-v44.md) · [Earlier mathematical checks](check-v43.md)

The scientist checked these dependencies before editing. Both corrections explain why the proof needs an intermediate condition. They require no change to the formal statements.

## Level one

A genuine merge on an edge of level one uses roots \(h\le_1 z\). The base is Boolean and is contained in the first half-level, so the roots agree on all base languages. A test of inseparability on the two regular languages produces witnesses agreeing on the base under either supplied procedure. Lemma 5.2 lets us recover genuine roots of the premise and of the proposed middle separately, preserving the same \((\omega+1)\)-power of the base image. This is the equality consumed in Lemma 5.5. It yields the output from the same premise, possibly with a different middle. Agreement between the two separation procedures on individual candidate middles is unnecessary.

The particular exponent also describes the operation used to recover a merge factor in the construction of the tests. If an actual merge at \(h\) has premise \(p\), and \(p\) is generated at \(v\), Lemma 4.11 gives the same output at \(vh\). With the finite images augmented as in §4.3 the common root entry gives \(\mu(v^\omega)=\mu(h)\). Both words are idempotent, so Lemma 4.2 gives \(\pi(v^\omega)=\pi(h)\). Hence the tests passed by \(vh\) in the base are exactly the eventual base answers for \(v^{n!+1}\). The starting power equality alone does not assert equality of the original roots.

## Attachment

After a prefix with child product \(x\), a new entry \(p\) need only satisfy \(xp=y\). Different entries may have the same effect. The original task is recovered by setting \(x=1\) and \(y=m\). For the prescribed parent \(u\), Lemma 6.4 applied to \(\{u\}\) gives finite tests such that every jointly generated tuple at a matching root is also generated at \(u\). A child that first becomes permitted at a limit need not be permitted at the approximating roots. The proof permits another root in the class and uses the inclusion towards \(u\) at the end of Proposition 6.3.

In the long blocks of Lemma 6.8, the two ends belong to the same piece. Their permitted tuples lie in a common set \(F=R(v)\) contained in \(B=R(h)\) for an idempotent root \(h\). The intervening nonempty product has permitted tuples in \(B\). Lemma 6.6 thus gives the inclusion in \(FBF\). If \(y=xadb\) with \(a,b\in F,\ d\in B\), a split is needed only when \(y\notin xF\). In the case of an actual split the smaller induction parameter gives simultaneous solutions at \(v\), which transfer to \(h\). Lemma 6.1 merges the consecutive entries around \(d\). With no split, a joint solution in the common finite class suffices. Neither the choice of finite tests for attainment nor that of these auxiliary roots is an extra algorithmic input.

## Attribution

The [statement of Theorem 13 in Place and Zeitoun, p. 6](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=6) credits Perrin and Pin and gives the correspondence with the order and letter predicates. Its item 2 with \(n=j-1\) gives level \(j-\tfrac12\). The separate pinpoint to §7.1 in the preliminaries concerns the logical conventions. See the [earlier source check](../reviews/full-paper/sources-v28.md).

## Scientific recheck of the typeset text

The scientist approved the [v45 overview](../versions/v45/paper.pdf#page=5) after checking the source changes, the statements and proofs they describe, and the rendered passages. The quotient by the prefix is legitimate even for a profinite prefix. One word matching that prefix on the automaton for the chosen test gives the same quotient. The enlargement of the finite images is necessary to justify the step about factorial powers. The account gives both directions of the level-one test and keeps the premise fixed.

The scientist suggested stating individual solvability for the block immediately before the split. Lemma 6.8 uses it to obtain each factorization from the inclusion in \(FBF\). This was a suggestion for the overview. The proof of the lemma already has the hypothesis.
