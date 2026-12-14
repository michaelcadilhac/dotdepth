# Revision history

The source starts from [clean-3 K](../../clean-3/main.tex). The [brief](../brief.md) defines the scope. The [scientific record](science.md) gives the arguments and the dependencies checked on each revision. Patches in this directory concern the manuscript source. To reproduce a revision, copy K to a scratch directory as main.tex and apply the lettered patches through that revision in order using `patch -p1` in the scratch directory. The matching manifests give the source digest as well as the digests of the two PDFs at build time. Use the bibliography in clean-3 up to A and the one here from B on. The class and shared macros are unchanged.

## A · [source changes](a.patch) · [manifest](a.sha256)

* The output now consists of all pairs admitting a common first witness. The preimage criterion answers separation directly. For a positive instance we enumerate sentences of the required form, testing each with automata. This trades the explicit simultaneous construction of languages for a simpler existence and decision argument.
* The insertion at a fixed idempotent word produces an idempotent set. Combining several insertions in one round gives the exact set in Lemma 15. This is needed in the power argument to recover a specified element of an ordinary monoid. Taking subsets prematurely would lose exact factorization.
* The proof of Theorem 16 supplies the greatest set for every old value in the sound case. Lemma 17 uses the same integer to control both the number of rounds and the choice of clopen neighborhoods. The proof keeps a single finite morphism for each clopen enlargement. We no longer compute successive finite approximations. The bound can be coarser than the maximum of the weighted depths in K.
* The collection construction specifies both inclusions. The two directions of the reversal in Section 6 use different inclusions. The extension keeps the finite base comparison on an ordinary coordinate from the start and uses the initial projection to recover the required pairs.

## B · [source changes](b.patch) · [manifest](b.sha256)

* [James](../reviews/james.md) distinguished several insertions in one round from a single insertion. The overview now explains multiplication at the same word. Section 4 explains the direction of the inclusion when the clopen enlargement admits extra values. Section 8 gives the reader a reason to keep the forward comparison and explains why a larger value monoid cannot cause nontermination.
* [Blondin–Pérez](../reviews/blondin-perez.md) requested a clearer distinction between the input over nonempty words and the induction over all words. The abstract now gives the classes and the effect of insertion at the same word. Lemma 8 explicitly assumes quotient closure. The discussion preceding Proposition 29 cites the local survey by Pin, Theorem 4.1(3), and proves the correspondence for this paper's conventions. Example 35 starts and ends on the same page in B.
* The scientist's checks E11–E12 led to a positive exponent in Lemma 15 and a projection onto the image of the comparison morphism in Section 8. The proof of sentence enumeration takes complements relative to valid assignments.

## C · [source changes](c.patch) · [manifest](c.sha256)

The abstract now has distinct indices for level and factor. The overview explains why two short blocks matter. The referee pointed out that only the inequality of the level-one occurrence question is automatic. Example 28 supplies the witnesses for the other conditions explicitly.

## D · [source changes](d.patch) · [manifest](d.sha256)

The [first isolated student](../reviews/student-c.md) read all of C, identifying 23 first-reading issues. The student also checked the examples and returned to them when the argument supplied their explanations. The following lists the repairs. A new reader assesses the resulting text independently.

* B1–B5. Both openings now specify the logic and direction of separation. The abstract defines the image and regular-language membership of a limit before giving the separation equivalence. The introduction introduces the morphism and the comparison before relying on them in the explanation of witnesses.
* B6–B7. Before Definition 4 the paper explains why a fixed set can pass to a limit. Section 1.3 now states what a finite morphism has to preserve, how the bounded-height decomposition is used, and where the same idempotent word can be chosen for the entire preimage.
* B8–B10. Proposition 10 recalls the generated family. Section 3 recalls the common witness and explains what closure of a set of generators does in a round.
* B11–B13. Before Theorem 16 the proof explains why a larger set is allowed. The clopen and forest arguments recall the base, generator set, old value, support and two finite monoids where needed.
* B14–B17. The starting morphism before the letter calculation is arbitrary. The proof of Theorem 5 identifies the ordinary case again. Proposition 22 now gives the reason to return to the new coordinate before describing how. The power lemma gives the identity for the middle set before choosing its witnesses.
* B18–B20. Examples 26 and 28 restore the roles of the new morphism and the neutral and absorbing elements. Both proofs in Section 7 recall what is being computed. The proof of Theorem 1 states the singleton criterion directly.
* B21–B23. The group extension introduces group languages at the outset, identifies the prefix used for recursion and restates the input and output of the projection. The example names the two powers before comparing them. The conclusion states the result with the number of quantifier blocks in the input.

The [Knuth review](../reviews/knuth.md) of C prompted changes to Definition 4, the first definition of a relation and the list of recursive calls. The calculation of the example now fits on one page.

## E · [source changes](e.patch) · [manifest](e.sha256)

Both [James](../reviews/james.md) and [Blondin–Pérez](../reviews/blondin-perez.md) asked for the idempotence condition on the prescribed image in the abstract and for the case of adjacent blocks in the overview. The support of the product of adjacent blocks is bounded by $F^2=F$. With intervening factors it is bounded by $FD(h)F$. Section 1.3 now uses the union of these bounds and refers to the product identity that justifies them. This agrees with the proof in Section 4.2. Both readers checked the changes.

The [scientific check](science.md#e13-integrated-scientific-check-on-revision-e) of E reviewed the integrated changes against the full earlier argument. The [referee](../reviews/referee.md) checked both patches from C and the rendered full edition. Both checks accepted the mathematical content. These readings did not attempt an external priority search.

The writer read the new passages against the existing examples and checked the first uses of the insertion rule, membership at a limit, stability, agreement of the enlarged families, and the two directions of the reversal. The word picked to enable insertion in the forest argument need only have the same enlarged family as the preimage. The proof never requires it to belong to that preimage. The computable relation records simultaneous possibilities at one word and permits taking subsets only when reporting them. The algorithm returns a sentence by enumeration on positive instances. No estimate on its running time is claimed.

## F · [source changes](f.patch) · [manifest](f.sha256)

The [fresh reader of E](../reviews/student-e.md) found two local obstacles. In Proposition 22 the shorthand for insertion pairs had last been defined seven pages earlier, and its letter now denoted the collecting relation. Definition 14 and the proof now say directly which pairs are added to the old relation. In the extension the set in a collected pair contains values of the old relation. One of these values already has a set coordinate of its own. Section 8.4 now uses $(m,K)$ with $t\in K$ when $t=(l,F)$, as in the earlier recursion.

The [scientist](science.md) and [referee](../reviews/referee.md) checked that the operations and hypotheses were unchanged. Comparing rendered pages at the same scale gives changes on pages 13 and 20 of both editions and page 28 of the full edition. Replaying the six patches from clean-3 through F reproduces the F source. Both builds passed reference, bibliography and box checks. The [finite checks](check-examples.py) verified 12,416 instances of simultaneous insertion across three monoids. In the eight-element example the 95 generated pairs give 430 pairs after taking subsets, agreeing with the independent computation by scattered subwords.

## G · [source changes](g.patch) · [manifest](g.sha256)

[James](../reviews/james.md) and [Blondin–Pérez](../reviews/blondin-perez.md) independently pointed out that “new insertion pairs” could mean just those outside $Q$. A difference of compact sets need not be compact. Definition 14 and Proposition 22 now both take **all** pairs supplied by insertion, including those already in $Q$. The inequality in (10) compares the updated value to the value being enlarged. Both narrative readers checked the repair. Only the images of pages 13 and 20 changed in either edition.

The [partial reading of F](../reviews/student-f.md) ended when the two narrative readings led to the clarification above. The question about exactness raised there is answered in Lemma 24. The middle values available after taking the power include $J=F\{m\}F$. Using just these values in Lemma 15 realizes $F[J]=F[\{m\}]$ exactly. Other possible insertions do not have to be performed. The proof of Theorem 3 takes subsets only when giving the output.

## H · [source changes](h.patch) · [manifest](h.sha256)

The [reader of G](../reviews/student-g.md) objected that after the intervening proof of Lemma 17 the symbol $Q$ in Theorem 16 could be confused with a term of the sequence $Q_i$. In Section 4.2 the first sentence about $Q$ now identifies it as the closed stable submonoid of the theorem. At the end we recall that we return to this original submonoid from an arbitrary clopen stable enlargement. A fresh reading of H was stopped after the first two pages when the same reader of G finished checking the remaining distances. It supplied no acceptance verdict.

## I · [source changes](i.patch) · [manifest](i.sha256)

The final audit of G also requested two reminders of language classes. In Section 4.2 we removed the redundant indices on the full support $D(w)$ and named the relation $S$ in the sentence. The class $\mathcal W$ is recalled where the proof uses the comparison. In Section 8.4 the text now contrasts the comparison in the base $\mathcal C$ with the reversed comparison at the preceding level. [James](../reviews/james.md) and [Blondin–Pérez](../reviews/blondin-perez.md) checked the H and I changes in the respective renderings. The edits preserve all statements and the page counts. Across H and I only pages 15–17 in both editions and 27–28 of the full edition changed.

## J · [source changes](j.patch) · [manifest](j.sha256)

The [partial reading of I](../reviews/student-i.md) raised a missing local identification of the morphism $\mu$ when relating common witnesses to covering. Section 1 now names the morphism there. In checking comparable distances in the rendered paper the writer also supplied the role of the full support in the reverse comparison and the role of the insertion round in the group extension. [James](../reviews/james.md), [Blondin–Pérez](../reviews/blondin-perez.md) and a [separate referee](../reviews/check-j.md) checked the exact patch and its context. The only changed pages were 7 and 22 of both editions and 28 of the full edition. The source is reproducible from clean-3 by applying A through J.

The [recognizable submonoid proposal](recognizable-submonoids.md) is a separate investigation based on this version. The edits to the paper through J do not implement that proposal.

The [fresh reading of J](../reviews/student-j.md) covered all 30 pages, including the references. The student accepted the exposition without unresolved barriers. This reading applies to the manuscript, separately from the proposal.
