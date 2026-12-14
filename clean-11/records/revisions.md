# From clean-10 upper/lower to clean-11

The starting point is [upper/lower E](../../clean-10/upper-lower.tex), with its eight common inputs expanded and the macros kept separate. [verify.py](verify.py) replays the unified patches in order, checks the complete source against each recorded hash and compares the full Algorithm 1 environment with the starting point. Earlier manuscripts are unchanged. The build directory holds local snapshots and is ignored by Git.

## A · First complete proof

[Source changes](a.patch) · [Hashes](a.sha256)

The change to the mathematical argument begins in §4.3. The classes of comparisons and their lexicographic induction disappear. An assumed failure at the first offending depth yields a strict insertion. Deleting its input preserves the premise at the same profinite word. Reversing the comparison constructs a deeper failure while repairing the earlier depth. Lemma 21 excludes indefinite repetition. Theorem 22 and the proof of Theorem 3 now precede the stronger, independent Corollary 23. The proof for group languages identifies a missing transition and uses the same argument.

The [scientific review](../reviews/science.md) records all dependencies, including the projection that fills several coordinates at one witness. [James](../reviews/james.md) and [Blondin–Pérez](../reviews/blondin-perez.md) read A independently. Both asked to exhibit the first reversed tuple before referring to it.

## B · Comparison with clean-7

[Source changes](b.patch) · [Hashes](b.sha256) · [Terminology decisions](vocabulary.md)

The overview exhibits the pair inside the new set. Definition 16 uses previously generated families in place of arbitrary assignments with closed graph. The choice is made separately for each coordinate and kept fixed when disabling inputs. The restriction still allows independent families in Theorem 20. The row notation no longer conflicts with the upper preorder. The example before Corollary 23 shows that one larger member can serve two smaller ones. The group example fixes its base algebra, and Lemma 38 minimizes over failures of either conclusion.

The [student](../reviews/student.md) received the complete frozen B without project history or diagnoses. The [Track B reader](../reviews/track-b.md) independently evaluated B. The continuing scientific reviewer checked the change in hypotheses against all uses.

## C · Explanation and precision

[Source changes](c.patch) · [Hashes](c.sha256)

The abstract explains what advances in parallel, and §3.4 displays the two inclusions. The overview separates the automatic comparison at level one and makes the implication from a missing output to the next missing tuple explicit. Lemma 19 uses preservation of inequalities under limits. Asserting continuity of a Boolean indicator would be stronger and generally false. Lemma 21 spells out the deletion-only continuation. Section 7 recalls the earlier construction at the point of use. An explicit page break keeps Algorithm 1 on one page without stretching the page before it.

The suggestion to derive arbitrary finite-list covering and extend the historical survey was left aside. The paper states the precise covering instance used to compare the objects and gives its proof after Lemma 7. No new priority claim is made.

## D · Local recheck

[Source changes](d.patch) · [Hashes](d.sha256)

The set of pairs in the overview retains the same meaning across the right-product argument. Section 4.3 ties the choice of a family to each coordinate and explicitly restricts coverage to tuples in the preceding families. The last example keeps the introduction to the six maps with its table. The rendered text changed only on pages 7, 19, 33 and 34 from C. The proof dependencies and reading order are unchanged. The [student scope rule](../harness/STUDENT.md) applies to the local edits after B.

## E · Reminder in the group extension

[Source changes](e.patch) · [Hashes](e.sha256)

On page 33 the reader last saw the downward closure of a set of tuples thirteen pages earlier. The student asked for an explicit reference to the order. Section 7.5 now gives its symbol and points to §4.5. Only page 33 changed in the extracted text from D. The [student report](../reviews/student.md) covers the complete reading of B and the subsequent focused checks. The [scientific record](../reviews/science.md), [James](../reviews/james.md), [Blondin–Pérez](../reviews/blondin-perez.md), [Track B](../reviews/track-b.md) and [break check](../reviews/breaks.md) identify their own scopes.

## F · Distinguishing projection from a set coordinate

[Source changes](f.patch) · [Hashes](f.sha256)

The student found that the shorter reminder in §7.4 removed too much. The opening now gives the type of the letter morphisms and distinguishes projection to an earlier monoid from the set coordinate containing tuples of that monoid. It keeps the one-line reference to the product construction. Page 31 is the only page whose rendered image changed from E. The student accepted F after checking the subsequent uses.

## Verification of the delivered files

The first draft, terminology pass and subsequent local patches all preserve the algorithm environment byte for byte. The example checks give 64 pairs on both sides in each cyclic case, 430 after refining the factor example from an upper bound of 440, and the six-map failure of reversal alone. The depth-two check confirms the simultaneous domination claim in a small instance. The final build has 35 pages, resolved citations and references, no overfull boxes and one underfull vertical box on page 28. The [rendered review](../reviews/breaks.md) covers that page. No external priority search or proof-assistant verification was performed.
