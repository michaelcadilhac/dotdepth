# External inputs and their use in v13

[Audit findings](README.md) · [Frozen manuscript](../../versions/v13/structured.tex)

This is a check of the **statements imported**, including their hypotheses, the representation of their inputs and how they are used. The external papers' own proofs have not been audited. All references to numbered results below use the numbering of the linked versions. No version of the prohibited manuscript was consulted.

## Polynomial closure and the hierarchy

[Lines 43–75](../../versions/v13/structured.tex#L43-L75), [Lemma 3.7](../../versions/v13/structured.tex#L525-L578) and [Lemma 4.6](../../versions/v13/structured.tex#L830-L853) use three facts.

1. A lattice of languages here contains \(\varnothing,A^*\) and is closed under finite unions and finite intersections. This is the convention in [Place and Zeitoun, p. 5](https://www.labri.fr/perso/zeitoun/research/pdf/boolpol-full.pdf#page=5). Quotienting means closure under left and right quotients by words. Its dual obtained by taking complements is again such a lattice, by De Morgan's laws and commutation with quotients.
2. For a quotienting lattice of regular languages, polynomial closure is a quotienting lattice of regular languages closed under marked and unmarked products. This generality matters for the dual class in §3 and for Remark 4.1. See Place and Zeitoun, [Theorem 3.2, p. 8](https://www.labri.fr/perso/zeitoun/research/pdf/boolpol-full.pdf#page=8) and [Theorem 29 and Proposition 32](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=13). Their polynomial closure starts from the class and closes under union and marked products. Distribution and associativity express its elements as finite unions of marked products, with zero marks allowed. Even unmarked products follow by separating out the empty word and the possible first letters of the right factor, then using left quotients.
3. Since \(\mathcal V\) is Boolean, \(\mathcal V\subseteq\operatorname{co}\mathcal W_1\). Monotonicity of both operations gives \(\mathcal W_j\subseteq\mathcal W_{j+1}\). The latter lattice contains \(\mathcal W_j\) and its dual and hence their Boolean closure. Applying polynomial closure again changes nothing. The reverse inclusion uses monotonicity on the dual. This checks the level numbering. Compare [Lemma 33](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=17). In Lemma 3.7 the specific dual presentation is needed. Agreement on the Boolean closure does not follow from a comparison in one direction.

The topology and order arguments needed in addition to these inputs are supplied in the audit records. In particular no assumption that a lattice of regular languages is finite is needed.

## Factorization forests

[Lemma 4.9](../../versions/v13/structured.tex#L928-L949) needs a bound uniform in the number of factors. The DOI in v13 identifies [Simon's 1990 paper](https://www.sciencedirect.com/science/article/pii/030439759090047L). For the exact formulation I checked Place and Zeitoun, [Theorem 56 and the preceding definition, p. 28](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=28). For a morphism from a free monoid on a finite alphabet to a finite monoid, the height is bounded in terms of that monoid. An inner node can concatenate two factors, or any number of factors with a common idempotent image. No numerical estimate is needed here.

Take the finite alphabet of *attained labels* \((\beta(v),t)\) of generators, and map each letter to that element of \(\operatorname{Im}\beta\times K_T\). Every concrete list of generators gives a word over this alphabet. Use its forest to group the **original occurrences in order**. Repeated equal labels need not come from equal generators. Empty leaves allowed in that formulation may be interpreted as the unit pair, which is among the generators and has the identity label. Unary nodes can be contracted. Thus one never needs a forest theorem on an infinite alphabet of profinite words, nor compactness of all possible factorizations of unbounded length.

## Separation at the bases

### Corollary 5.3

The footnote at [lines 1032–1037](../../versions/v13/structured.tex#L1032-L1037) is a pointer to further references. I checked the required conclusion directly in Place and Zeitoun, [*Group separation strikes back*, §2 and Theorems 9, 21 and 25](https://www.labri.fr/perso/tplace/Files/groups.pdf). The group languages are recognized by finite groups, MOD uses length residues and AMT uses the residues of letter counts. Several moduli reduce to one common multiple. The source uses NFAs and decides covering for GR and AMT, with MOD reducible to those problems.

For a Boolean algebra, separation of \(X\) from \(Y\) is equivalent to a finite cover of \(A^*\) by members each missing \(X\) or missing \(Y\). A separator and its complement give a cover. Conversely the union of the members missing \(Y\) contains \(X\) and misses \(Y\). This works for coinciding and empty inputs. For ST one only checks whether \(X\) or \(Y\) is empty. This supplies every first-row oracle without relying on the manuscript's indirect pointer. The extension by \(\varepsilon\) is an internal reduction. If a quotient is taken by a nonempty word it ignores the possible change at \(\varepsilon\), and a quotient by \(\varepsilon\) changes nothing. Thus the extensions are still quotienting. No oracle for their positive levels is assumed.

The identifications of the hierarchies over ST and its extension in [lines 1051–1052](../../versions/v13/structured.tex#L1051-L1052) use the same level-zero classes as [Place and Zeitoun, p. 4](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=4).

### Corollary 5.4

The second algorithmic input here is a hypothesis of the corollary. On an atom of a finite Boolean algebra, all of its generators have constant truth values. A Boolean combination of those generators with group-base predicates therefore reduces to one group-base predicate on that atom. Test the two input intersections with each atom in their original order. If all the tests succeed, the union of the atomwise restricted separators belongs to the join and separates the original inputs. This proves the reduction for a decision oracle even if it does not output the separators.

### Corollary 5.5

For the first application at [lines 1076–1084](../../versions/v13/structured.tex#L1076-L1084), the input is two regular languages. Place, van Rooijen and Zeitoun, [Theorem 1, pp. 6–7](https://www.labri.fr/perso/zeitoun/research/pdf/mfcs13.pdf#page=6), give a decision criterion on two NFAs for separation by a piecewise testable language. One may always reject intersecting inputs first. The base is Boolean by definition. Taking the left quotient of a scattered-subword test by a fixed word amounts to consuming the longest prefix of the pattern matched by that word and testing the remaining suffix. The right quotient is symmetric. For an idempotent, a pattern over its content occurs by using one copy of the idempotent per letter. Conversely an occurrence requires all its letters in that content. This verifies the use of the content map on idempotents.

For the second application at [lines 1086–1097](../../versions/v13/structured.tex#L1086-L1097), I checked the definition of recognizable separation on p. 38:5 and [Corollary 3.4, p. 38:6, of Rojas Collins, Köcher and Zetzsche](https://drops.dagstuhl.de/storage/00lipics/lipics-vol345-mfcs2025/LIPIcs.MFCS.2025.38/LIPIcs.MFCS.2025.38.pdf#page=6). The input there is two semilinear representations. They decide whether a finite monoid recognizes a set containing one and missing the other.

Here are the representation details. A regular language invariant under permuting letters has commuting letter images in its syntactic monoid, by testing all two-sided word contexts. Its morphism therefore factors through the Parikh map to \(\mathbb N^A\). Conversely pulling back any recognizable subset of this free commutative monoid gives a commutative regular language. These classes are Boolean and quotienting because the same finite morphism handles quotients and finite products of such morphisms handle Boolean combinations. A recognizable separator of the two Parikh images gives the required separator by pullback. Every commutative regular separator gives such a set by the factorization just proved.

The two semilinear representations can be constructed from regular expressions. Union and concatenation become union and addition of sets. For a finite union of linear sets \(b_i+\langle P_i\rangle\) with additive submonoids generated by the finite \(P_i\), its star is the union over subsets \(I\) of indices of
\[
 \sum_{i\in I} b_i+\left\langle\{b_i:i\in I\}\cup\bigcup_{i\in I}P_i\right\rangle.
\]
An active index occurs at least once, after which its periods and further copies of its base may be added freely. The empty subset gives zero. This proves effectiveness for these inputs without assuming a complexity bound on conversion. For the empty alphabet one can decide separation directly on \(\{\varepsilon\}\).

## Scope of attribution checks

The use of relational morphisms at [lines 200–207](../../versions/v13/structured.tex#L200-L207) is by explicit definition. The attribution to Tilson is supported by [Pin, *Syntactic semigroups*, p. 28](https://www.liafa.jussieu.fr/~jep/PDF/HandBook.pdf#page=28) and the chapter title by the [contents of Eilenberg, volume B](https://books.google.com/books/about/Automata_Languages_and_Machines.html?id=YkuXEJ34xF0C). I did not inspect the original chapter for the exact unit convention. Likewise I verified the mathematical input for the group bases independently of the indirect footnote, without checking the cited preprint's pagination. Neither issue is used as a mathematical premise.
