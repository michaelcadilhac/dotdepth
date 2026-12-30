# Proof search and revision record

## What changed before drafting

The starting point was [clean-2](../../clean-2/main.tex) at `e46291c0`. The question for proof search was what remains necessary if the finite structural theorem is dropped. Separate readers examined the finite proof, the dependencies of the word theorem and the algorithm, and what an algebraic automata theory student would need in order to explain the result. The mathematical audit preceded the rewrite. The [brief](../brief.md) and [scientific record](science.md) give the scope and detailed checks.

* **What has to be shared?** In $\mathcal T$ the word of image $s$ has to work for every $m\in F$. One cannot take the union of all sets found at $s$. Example 2 rules that out even at the first level. D1 in the scientific record proves the simultaneous cover criterion. Using just singleton failures suffices to read off ordinary separators, but would lose the distinction made by the example.
* **Which finite information suffices?** Record $\mu$ and finitely many other morphisms together. A list of languages recognized by this morphism approximates the inequality used for insertion. The same intersection $U_e$ supplies the allowed middle images and a language for a long interval of children. No factorization diagram needs to be supplied as input. The factorization through the first projection still holds by construction.
* **What is removed?** The separate characterization of the least stable relational expansion in clean-2, its comparison maps, the auxiliary certificates for stopping and the special enumeration argument for group languages. The paper no longer offers that particular structural description as a theorem. It retains the least relation at words and the exact finite occurrence question, including a regular constraint on the first word.
* **Why do the finite families remain?** The recursive algorithm computes which pairs occur. It does not furnish a language excluding each forbidden image. The forest construction proves completeness at each finite stage, then supplies exactly the languages used in Algorithm 1. In the proof at a node, one interval in the first bounded block and a rightmost disjoint interval with the same idempotent product suffice. If they are adjacent there is no middle language to insert. The rightmost choice bounds the repetitions independently of the number of children.
* **When can we stop?** Project only after generating the pairs. At fixed depth the compact sets of insertion data decrease to the true data. A uniform depth bound then proves eventual equality after projection. The proof makes no assertion that the full support is constant on each preimage at a successful stage. Example 18 shows why this distinction matters. The independent computation of $\mathcal T$ makes the remaining inclusion decidable.
* **Why retain the later generalization?** Reversing an inequality requires a single word with the prescribed image and the entire set already obtained there. Ordinary morphisms no longer encode what is needed. Sections 5–7 establish exactly the extra properties used to recurse on relations. The group extension uses separation of the empty word and a finite comparison on words agreeing with it. Remark 36 concerns automata for the languages. It makes no promise of expressions over an arbitrary base. The logical case retains the sentence construction.

## Manuscript checks

One writer integrated the source. Reviewers worked on fixed copies under the [writing brief](../brief.md). The review relied on local sources. The record certifies neither priority nor independent verification of the external literature.

**A** ([hashes](a.sha256), [changes from clean-2](clean-2-to-a.patch)). The first rewrite replaced the expansion theorem and rebuilt the forest proof, fixed-round convergence, recursive readout, construction and group application around the same question. [James](../reviews/james.md) and [Blondin–Pérez](../reviews/blondin-perez.md) read the full draft independently. See D1–D8 of the [scientific record](science.md) for the mathematical dependencies.

**B** ([hashes](b.sha256), [changes](a-to-b.patch)). The §1.4 heading had promised witnesses. It now asks which sets have a witness. The explanation of the example specifies $\lambda=\mu$, the overview shows why a missing pair yields a cover, and Example 35 explicitly supplies the switched witnesses. Example 18 gives the inequalities used. The group extension is advertised only in the full edition. We kept Lemma 34 in §7, adding its application to prescribed regular languages. Remark 36 explains why a second construction is useful. D9 checks the regular constraint and the edits.

**C** ([hashes](c.sha256), [changes](b-to-c.patch)). The [referee](../reviews/referee.md) pointed out that the algorithm enumerates extra languages in Lemma 14. Only one suitable language per word is required. Section 1.4 now states that quantifier. The representatives used in the insertion sketch recognize the factors as well as the product. Section 8 identifies the inclusion known before testing for equality. D10, both narrative readers and the referee checked the repairs. The [rendered review](../reviews/knuth.md) found no blocking defect. The [student](../reviews/student-c.md) read C independently.

**D** ([hashes](d.sha256), [changes](c-to-d.patch)). The student declined C. We applied the following changes, grouped by the pages of C.

| Location | Objection | Repair |
| --- | --- | --- |
| Abstract | Recognition, initial words and operands of a limit were implicit. | Explain dependence on the image, include profinite words from the start and take limits of words with a fixed set. |
| pp. 6–7 | A finite image cannot determine the inequality over the entire lattice. After taking powers, the original middle word can fail the inequality. | Restrict the implication to a finite list. Identify the pair $(s,F)$ sought above a word. Explain that Lemma 30 realizes the middle images $J=F\{m\}F$ at a limit and uses $FJF=J$. |
| pp. 13–16 | The list, projection, allowed middle words and projected question had disappeared from view. | Recall the roles of the lattice, input morphism, list, projection, intersection and $\mathcal T$ at their next use. |
| pp. 20–27 | The old image condition and second relation returned after a break. The letter $S$ stood for both a relation and a list. | Name the input image condition and second relation. Give the two lists the names $P,P'$. Recall the ordinary rounds when applying Lemma 34. |
| pp. 28–30 | The procedure and its logical application used the equations by number alone. Remark 38 reused a variable in the reverse direction. | Restate the output of the word rounds, purpose of the finite rounds and avoidance property of each language. Display the actual intersection for the logical application. Use separate letters for the sentences. |
| pp. 31–35 | The relaxed occurrence criterion obscured where idempotence is required. The bound question could mean the size of a particular computed output. | Return explicitly to the insertion rule to derive a necessary condition, restore the roles of the morphism, ordinary rounds, common witnesses and full support, and ask for the worst case over minimum sizes of admissible families. |

**E** ([hashes](e.sha256), [changes](d-to-e.patch)). The closing example and conclusion now fit with the bibliography. The [scientist](science.md#d11-scientific-check-on-e) and [referee](../reviews/referee.md) accepted the changes from C to E. The referee still found a single word stranded above the display on p. 14. The [opening check](../reviews/student-e.md) stopped after p. 5 when the author requested that a new full student reading follow the narrative reviews. It gives no verdict on the full paper.

## Second narrative pass

**F** ([hashes](f.sha256), [changes](e-to-f.patch)). The [James](../reviews/james-e.md) and [joint Blondin–Pérez](../reviews/blondin-perez-e.md) readers independently reviewed E in full. Each received the [mathematical guidelines](../../../CHARLES.md). Both then rechecked F. The [scientific review](science.md#d12-scientific-check-on-f) records the new implications.

* **What one word tells us.** The proof of Algorithm 1 and the calculation in the eight-element example were proving the same condition separately. Equation (5) now states that condition once, without introducing another symbol. For $aaa$ the images that remain are $0,aba$. They occur together above $aa$, whose image is the same as that of $aaa$. This identifies exactly where a different first word is allowed.
* **Why the operation on sets matters.** With the same monoid, the example in Section 5.2 shows why one must include smaller values after multiplying two sets that already contain all smaller values. The definition follows this failure. Section 4.1 gives the explicit bound $b<2^{|M|}$, with $b<|\mathcal D(H)|$ in the ordered case.
* **What is least.** Theorem 24 now identifies the least relation before giving the bound. It uses the ordinary start for the minimality argument. The more flexible start is a separate assertion about the answer and the bound. The transition into Proposition 28 identifies the possible growth of full supports at limits. This is why we return to the new coordinate after copying a round on an old one.
* **What the recursion needs.** The first account of the power argument keeps the middle products, leaving their calculation to Lemma 30. Lemma 31 now carries the hypothesis of soundness from Section 6. Example 32 ends with the length and indices of the recursive call. Its former second hypothetical collection has gone. The cyclic example distinguishes two particular words, without claiming a counterexample to every possible shortcut.
* **What remains true of a representative.** In the group argument the regular language and the set of actual witnesses meet precisely the same equivalence classes after extension to profinite words. Compact separation establishes both inclusions. The proof then uses the class of the empty word.
* **Reading and layout.** F identifies limits by their tuples of eventual images, describes the parallel insertions and closure in a round, and recalls the quotienting hypothesis at insertion. The graph display keeps its introduction. Algorithm 1 precedes its proof. The references start on a separate page in each edition.

The [referee](../reviews/referee.md) accepted the changes to the statements and proofs after examining all 36 pages of F. The [layout review](../reviews/knuth.md) checked the full paper and the distinct pages of the short edition. The writer checked the wording of the quantifiers against the construction, the limits in the two insertion arguments, the hypotheses at the recursive calls and the references to earlier examples.

For the worked example run the [check](check-family.py) with Python 3. It explores all 14 reachable states of a deterministic automaton tracking the monoid image, the ability to embed the word in each nonzero target, and the counts of the two letters capped at two. Among 2,048 possible pairs, 430 admit a common first witness. The cover and pointwise criteria agree with these answers. All 65,536 ordered pairs of recognized languages pass the separator check. This is a check of the example alone.

## Reading after the narrative pass

A [new student](../reviews/student-f.md) read F from scratch after both narrative readers had checked it. The two blocking issues were the return of the common-witness relation on p. 7 and the return of the unindexed relations on p. 14. The student could follow the passage to the idempotent power and the group extension.

**G** ([hashes](g.sha256), [changes](f-to-g.patch)). Page 7 now explains which pairs are being projected and recalls their common first witness. Lemma 16 on p. 14 identifies the two least relations attained at the maximum depth. On p. 25 the ordinary instance of the comparison again names both coordinates. On pp. 5 and 17 we kept the final factor with its conjunction and clarified that the two sets are subsets of the example monoid. The [scientist](science.md#d13-targeted-check-on-g) checked these changes. Comparing rasterized pages between F and G showed changes only on pp. 5, 7, 8, 14, 17 and 25 of both editions.

The [James](../reviews/james-e.md), [Blondin–Pérez](../reviews/blondin-perez-e.md) and [referee](../reviews/referee.md) checks confirmed that the changes preserve the argument. The [layout reviewer](../reviews/knuth.md) confirmed the six changed pages in both versions. A short final line of a paragraph opens p. 8 of the full edition.

**H** ([hashes](h.sha256), [changes](g-to-h.patch)). The [independent reading of G](../reviews/student-g.md) raised four objections. The finite simultaneous insertion argument now follows the definition of the finite middle values in the proof of Theorem 24. The paragraph before Proposition 28 specifies whose rounds to copy, which coordinate to enlarge and what stays fixed. The proof of Theorem 1 recalls the number of blocks and the exclusion property of each language. The final question asks about one recognizing morphism for a whole family, without using the earlier variables out of context. A small change to the first paragraph of the preliminaries removed the short line on p. 8.

Both narrative readers checked these repairs against the student’s objections. The [scientific record](science.md#d14-targeted-check-on-h) and [referee](../reviews/referee.md) confirm that the moved finite rule applies at the specified idempotent and the reordering preserves the two identities of Proposition 28. The [layout reviewer](../reviews/knuth.md) found no blocker in the changed pages of either edition.

**I** ([hashes](i.sha256), [changes](h-to-i.patch)). The [reading of H](../reviews/student-h.md) identified four issues. Page 7 now explains that the middle words inserted at the limit use the original middle word between two words with chosen images. Their construction is proved in Lemma 30. Section 7.3 opens with the question about restricting the first witness to a regular language. The proof of Theorem 1 states the role of the number of blocks before using it. Example 43 introduces the morphism before referring to its preimages. James and Blondin–Pérez checked these changes in the manuscript and the rendered paper.

The [student who raised these issues](../reviews/student-h.md) verified the four repairs locally. The [scientist](science.md#d15-targeted-check-on-i) and [referee](../reviews/referee.md) checked the revised arguments. The [rendered review](../reviews/knuth.md) found no layout blocker on the 11 distinct changed page images.

**J** ([hashes](j.sha256), [changes](i-to-j.patch)). The [fresh student](../reviews/student-i.md) read all of I after the narrative pass. The last changes are local reminders. Pages 15 and 20 identify the middle word at its return. The finite projection on p. 21 uses pairs in a finite monoid without reviving the old letter for its first component. The proof of Theorem 3 on p. 29 names the logical class explicitly.

**K** ([hashes](k.sha256), [changes](j-to-k.patch)). The student’s local check of J confirmed that the three blocking returns were fixed. Replacing the first occurrence of the class symbol on p. 29 had left a later occurrence unexplained. K gives the class together with its symbol and identifies the finite monoid together with the type of its pairs. The [student](../reviews/student-i.md) checked the four revised passages in K and confirmed all concerns from I were resolved. The complete fresh reading was of I. The checks on J and K were local. Pixel comparisons from I to K found changes only on pp. 15, 20, 21 and 29, in both editions. The [scientist](science.md#d17-targeted-notation-check-on-k) and [referee](../reviews/referee.md) checked these final changes. [James](../reviews/james-e.md) and [Blondin–Pérez](../reviews/blondin-perez-e.md) confirmed the wording in both the source and the PDF. The [layout reviewer](../reviews/knuth.md) found no blocker on the four changed pages.

## Reproducing the checks

The working snapshots in the local build directory are disposable. To reconstruct the successive sources, run the commands below from the manuscript directory. The hashes identify the PDFs actually read. Compiling again may change PDF metadata. The [build changes](build.patch) apply to the two-edition driver.

```sh
work=$(mktemp -d)
cp ../clean-2/main.tex ../clean-2/build.sh "$work/"
patch -s -p1 -d "$work" < records/build.patch
cmp "$work/build.sh" build.sh
prev=clean-2
for current in a b c d e f g h i j k
do
    patch -s -p1 -d "$work" < "records/$prev-to-$current.patch"
    head -1 "records/$current.sha256" | (cd "$work" && sha256sum -c -)
    prev=$current
done
cmp "$work/main.tex" main.tex
sha256sum -c records/current.sha256
python3 records/check-family.py
```
