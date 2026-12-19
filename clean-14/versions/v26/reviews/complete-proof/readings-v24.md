# Complete proof v24 · readings of the implementation

[Source](../../versions/v24/complete.tex) · [PDF](../../versions/v24/complete.pdf) · [Checks before editing](before-v24.md) · [Scientific verification](../../science/complete-v24.md)

These readings concern the first complete implementation of the writing notes. The source has SHA-256 prefix `c787c29d87e0` and the 16-page PDF `45e4b2616887`. The intended reader knows the usual algebraic language theory and is new to this proof. The readers received no one else's verdicts before reporting. This record summarizes their findings by assignment. The [publication checks](sources-v24.md) are separate.

## Mathematical assessments

**Scientific author.** The [implementation check](../../science/complete-v24.md) covers the revisions, their dependencies and the rendering. The induction proves the stronger specification for arbitrary independent recursive choices. The two separation procedures, both examples, the multiplicity argument and the transfer and uniformity hypotheses survive. Two clarification requests concern the opening of the covering remark and the roots meant in the last sentence of the power discussion. The standing assumption of finite idempotent index starts on p. 3. State it explicitly on p. 2. On p. 6 identify the roots that generate the premise and the proposed middle after discussing other roots in the appending lemma.

**Independent proof auditor.** The assessor who first worked from the statements checked the actual text at lines 199–229, 634–801 and 811–919, the examples and the product explanation in §4. The star test, empty cases, both level-one oracles and the reversed higher-level comparison are sound. The new upper inclusion holds for each contribution, the product and its closure. Reconstruction fixes the same premise even when the middle changes. The suffix used for rotation and the suffix still awaiting replacement are correctly distinguished. No missing implication in the assigned scope.

**Architect.** The one-edge deduction and the covering remark use the shared witness for distinct purposes. The short credit on p. 2 identifies the inherited idea. The rank comparison and algorithmic scope belong in the future introduction. The presentation on p. 6 distinguishes the power equality needed to obtain a merge output from the finite image needed for multiplication. Pages 8–9 prove the latter directly from traces. Pages 11 and 13 exhibit the need for exclusions throughout a class and the two different uses of induction. No structural objection. On p. 6 name the \((\omega+1)\)-power on returning to Lemma 2.5 because the immediately preceding equality ends with \(s^\omega\).

**Adversarial reviewer.** An independent reading of all 1,665 lines and all 16 pages, including the bibliography, approved the complete proof. The reviewer followed termination, recovery of outputs, preservation of powers under substitution and the attainment induction. The fixed-base and varying-base claims state the requisite effective inputs. No proof gap, overclaim or blocking presentation objection. The review checked uses of cited results assuming their stated forms.

## Independent student

The student began with the frozen source, the entire rendered manuscript and the reading brief, without earlier arguments or assessments. The full reading found no missing mathematical implication. Acceptance was withheld for the two local difficulties below. The student judged that checking the repaired passages and affected page breaks would suffice.

- On p. 5, “For input trees and comparisons at levels \(k>1\)” singles out a level before the reader knows why. The qualification could even appear to limit the input trees. Theorem 3.1 applies for every \(k\ge1\). Leave the additional use to §3.2, which introduces the reversed edge of level \(k-1\).
- At the end of p. 13 the return to \(n=|K|\) comes more than a column after the last use of the bound, with \(K_T\) also in play. Name the extra edge to \(S\), write \(n=|K_S|\) and identify Lemma 4.3 as the bound on \(r\).

The following is a condensed record of the student's sequential checks. The examples were used in the reading, independently of the examples in the manuscript.

| Page | Reading and concrete checks |
| --- | --- |
| 1 | The marked product \(A^*aA^*\) separates \(a\) from the empty word. In the other direction \(\varepsilon\le_1 a\) over the trivial base. “The same first profinite word” identifies the type of the common idempotent in the preceding clause. |
| 2 | With \(X=\{ab,ba\}\), \(Y_1=\{acb\}\), \(Y_2=\{bca\}\), the common syntactic recognizer can identify the two words of \(X\) while each works for just one comparison. The separate copies in the diagram, the shared root of the star and the one-edge proof have the right quantifiers. |
| 3 | The parity quotient needs no distinction among idempotents, while the nonemptiness quotient does. The augmented morphism is in place for the tree construction. Its two recursive steps decrease different coordinates. |
| 4 | Dropping the result of merging positions 1 and 2 leaves only position 3 in a list of three. Keeping it requires projecting with both flanks. This yields the absorptions for splitting. |
| 5 | The two cuts \(abc\cdot d=a\cdot b\cdot cd\) leave the intervening \(c\). Appending the idempotent uses a single premise at two roots. The input-tree corollary and the difference between the two trees in Example 3.3 are clear. First objection above. |
| 6 | For nonemptiness, the diagonal at the empty word and the middle at \(a\) have traces \(\{\varepsilon\}\) and \(A^+\) inseparable by the trivial base. At level two, the new edge goes from the middle to the premise at level one. This is the second use of attainment. |
| 7 | In the termination proof erasing level one turns an attachment at level two into descent. Higher attachments survive. The finiteness of branching also covers the additional neighborhood calls. The comparison reverses at the level of outputs. |
| 8 | With one mark, one of the two interior copies among four remains unmarked. With the trivial base and content, \(v=a,z=b\) give \(e=f=\{a\}\) and \(m=\{b\}\). Above \(a^\omega\) the entry \(emf\) works although \(m\) alone cannot. A nonunit tuple may receive the empty word. |
| 9 | With \(w=bac\) the middle step shifts \(ba\) through the idempotent power and uses \(cba\) in the rotation. The right multiplier is still \(v_3\). The example with \(a,ah\) distinguishes equality of powers from equality of base images. |
| 10 | The independent attainment proof permits an arbitrary tuple at an idempotent root. For content, \(F=\{\varnothing\}\), \(B=K\), \(x=\varnothing\), \(y=\{a\}\) use two identity entries and middle \(\{a\}\). |
| 11 | Distinct targets bound the list. The case \(n=1\) gives attainment. In Example 3.8 the passage \(a^{j!}\to a^\omega\) can add the child content \(\{a,b\}\) at the limit. Equation (3) permits transfer to the prescribed root. |
| 12 | In \(ab\le_1 aab\) with \(b\) marked one can take the left factor \(aa\) and empty right factor on the right-hand side. Independent choices in the factor classes combine. Increasing an old multiplicity decreases the induction sum. |
| 13 | The two cases of Lemma 4.8 need different exclusions. Assigned pieces \(A B A C B\) cut into \(ABA\mid C\mid B\). For the forest argument the chosen idempotent center can differ from \(v^\omega\). Second objection above. |
| 14 | The one-equation case completes the deferred direction. Uniform computation takes \(\delta\) as input. With exact count one the trivial quotient suffices, and with the finite/cofinite base nonemptiness gives two idempotents. |
| 15 | Parity separates \(aa\) and \(a\). The extension separates the empty word from \(a\) even over the trivial base. Quotienting the pattern \(aba\) by \(ab\) leaves the test for \(a\). |
| 16 | The commutative calculation and the transfer through the Parikh map are consistent. The star of the union of \((1,0)+\langle(0,1)\rangle\) with \(\{(0,2)\}\) gives all vectors with positive first coordinate and the vectors \((0,2j)\), including zero. |

The student found the diagram and formulas readable, checked the returns of \(\pi,\delta,R_\rho\) and the switch to varying multiplicity on the extra edge, and found the 11 bibliography entries in correspondence with the citations.

## Independent narrative readings

The argument and precision readers received the same source and rendering and separate briefs, with no other reader’s assessment. They examined the path from common witnesses to the comparisons, the role of powers and the proof by substitution, and the exclusions used in attainment.

**Progression.** The argument reader followed the manuscript through §4. Both uses of common witnesses and both uses of attainment check out. The first weak transition was the bare reference to attainment on p. 2. A brief statement of the prescribed-root and union objectives would give it a purpose. The reader also wanted the reason for constructing \(rzh\) before the marked-product argument. The proposed repair moved the flank computation. We chose a short sentence identifying the factors and goal, leaving the computation in its original position. The reader suggested returning to Lemma 2.5 before contrasting groups with aperiodic monoids and announcing the example of strict inclusion at the first change of root. We kept that example beside its construction, where the one-symbol substitution has already been defined.

**Precision.** The reason for using a shared witness is the need to retain the profinite root itself when multiplying. Agreement of finite images would not ensure this. The reader distinguished adding branches on input trees from the lower-level edge on a possibly repeated auxiliary tree. We retained the warning against assuming attainment in the construction. The comparison can admit a middle that is unavailable above the prescribed root. The reader suggested further illustrating this with \(\{b\}\) in Example 3.8 and elaborating the failure of class-wide exclusions after a split. The existing example has the separate purpose of exhibiting strict coverage. Lemma 3.7 already distinguishes output equality from equality of middles, and Lemma 4.8 treats the two scopes separately. We kept both passages focused. These optional suggestions are outside the implemented changes.

**Language editor.** The independent language reading covered pp. 2–3, 6, 8–9 and 11. The editor concurred with the architect about the referent of “this power”. In Example 3.8 “nonwords” risks confusion with nonmembers of a language. Specify profinite words outside \(A^*\). Before Definition 4.5, express the possible gain of solvability at a limiting root directly in terms of \(R\). The credit, covering application, transition to recording, distinction of suffixes and reason for class-wide exclusions were clear.

## Decisions

The scientist confirmed the student's two proposed clarifications and the short motivation of the target comparison in Lemma 3.7. Preserve the explicit proof at its original location. Keep the existing placement of the calculation with the flanks near the definition of a merge, giving its role there. Leave the proof that \(p\) persists at positive powers in the argument using it. Name the exact power and pair of roots on p. 6. The two student issues require a written repair and a focused recheck. This review of v24 alone does not record student acceptance.
