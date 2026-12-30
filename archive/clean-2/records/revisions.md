# Draft and review record

## Mathematical plan

The [skeleton](../../../proof-search/stability-skeleton.md) was checked before writing began. The [review note](../../../proof-search/stability-skeleton-audit.md) distinguishes the mathematical audits from the fresh reading and records the changes in the second pass. The [scientific record](science.md) supplies detailed arguments.

All agents in this round used GPT‑6.3 Astra. The two explorations of stability and effective construction used Ultra, the forest simplification used Max, and the two independent mathematical audits used Ultra. The skeleton reader used Extra High. The finite comparison check used Ultra. The manuscript writer used Max and the continuing scientist used Ultra.

## First manuscript

The writer read the proof-search guidelines and the audited skeleton before consulting the earlier manuscript. The earlier source remains in [clean-1](../../clean-1/main.tex), SHA-256 `4e6f439d8d3de574c8b344d68e3556e2e2dcc96ba7ffd87889a350ff81897cc9`. The [brief](../brief.md) defines the scope.

The opening example uses the eight-element factor monoid of the two words *aba* and *bab*. A separate check of the finite closure began with the eight singleton seeds, added products, single insertions and one-element deletions in parallel, and stopped at 430 state/support pairs. The two maximal supports at zero are exactly the sets consisting of zero and one target each. The argument in the text is independent of the computation.

## Review 1

The [first manifest](review-1.sha256) identifies the two renderings and their sources. The [scientist](science.md#c11-first-manuscript-check) checked the whole source. The [referee](../reviews/referee-1.md) used Ultra and the [fresh reader](../reviews/student-1.md) used Extra High. The referee supplied an example where the finite rule accepts a support with no common source. Its wording had presupposed such a witness. The student identified a barrier in the abstract. Both found the main proof followable. These were independent agent assessments, without an external bibliographic audit.

## Review 2

The [second manifest](review-2.sha256) identifies the source and both PDFs at this review. The [source patch](review-1-to-2.patch) preserves the differences from review 1. See [source recovery](#reproducing-the-sources) below.

| Issue in first review | Revision and check |
| --- | --- |
| Meaning of insertion, scope of finite exactness, output for separators | The abstract now gives the witness quantifiers, the basic insertion implication, the generating operations and exactness for a prescribed image. |
| Distinct first words in the finite rule | The text states that availability at a state is sufficient and no word supporting the set is required. The global statements specify the prescribed source image. The referee checked these changes against the counterexample. |
| Justification of products and the color of a block | The introduction points to compatibility. The forest assigns the product of a marked interval to its block. |
| Meaning of the first comparison | Only the comparison inequality is automatic at the trivial base. Both occurrences must still exist. |
| Broken sentence in the attachment lemma | Removed the paragraph break and checked the rendering. |

The coordinator rebuilt both documents with latexmk and Biber, verified the source and artifact checksums, inspected page renderings, and checked for missing references, citations and overfull boxes. The [referee's second check](../reviews/referee-1.md#local-recheck-of-revision-2) concerned the patch and affected passages.

The [scientist's final check](science.md#c12-final-check-of-the-repairs) accepted the revisions. A second [fresh student reader](../reviews/student-2.md) at Extra High read the entire revised manuscript and found no unresolved barrier. The reader suggested optionally spelling out the direction of refinement in the overview at lines 376–377. The reviewed text is retained, since the preceding theorem and its explanation specify it. The reviews are internal checks by agents, not external peer review.

## Review 3

[James](../reviews/james-3.md) at Max and [joint Blondin–Pérez](../reviews/blondin-perez-3.md) at Ultra read the entire second manuscript independently. These names refer to the editorial briefs in the [narrative review skill](../../../.agents/skills/tcs-writer/mathematical-exposition/SKILL.md). They reread the entire revision at `3798f9b9`. Both found the argument followable. All readers in this pass used GPT‑6.3 Astra in separate contexts.

The reviewers agreed on the missing step from the automata to individual preimages. The text now gives both directions, then explains the two outside choices in insertion before asking for several upper images together. The [mathematical brief](../../../CHARLES.md) determines the order of the results. We characterize the least relation at words and compare it to the least expansion at finite states before asking how to construct a sufficient refinement.

- James proposed reusing parity to motivate passage to a limit. Blondin–Pérez pointed out that the old singleton in the parity example cannot serve as an idempotent premise. Recording length modulo four serves both purposes. The example distinguishes enlarging one particular set from making the result available for the first time.
- The example with *aba* and *bab* now gives an explicit cover and then a separator. In the state of *aab*, the required source is *aa*. This illustrates exactly which observation the source has to preserve. We kept the covering equivalence for individual preimages and proved it after compactness. The main decision problem remains separation.
- The convergence proof explains why it must preserve the data used by an insertion. The passage to ordered values starts with the information the next comparison needs from the same word. The unary example returns at the limit step.

The scientist at Max checked the changes and [accepted the final wording](science.md#c13-narrative-revision) at `7f98d1fc`. The final prose pass restricted the opening lower bound to existential sentences, clarified the order of refinement, repeated the input hypothesis in the trace theorem, and checked antecedents, cross-references, US spelling and the replacement of the parity example throughout. Attribution and theorem locators were checked against the local sources listed by the reviewers. The external publications were not independently retrieved.

The coordinator compared the labels and counts against review 2. All 9 theorems, 22 lemmas, 4 propositions, 2 corollaries, the algorithm and 36 proof environments remain. The cyclic example replaces parity and there is one additional example. Finite checks covered all 18 reachable states for the subword observation, the depth graph on all 16 subsets of the cyclic monoid, and the six maps of the final example. These calculations check illustrations only.

The [Knuth reviewer](../reviews/knuth-3.md) at Extra High inspected all 23 distinct page images across the two editions. We used nonbreaking spacing for the end of Lemma 32 and grouped the level-zero symbols in the logic proof. These were the only differences between `7f98d1fc` and the final source at `782e476e`. The reviewer checked both changes in both editions. All other pages rendered identically. The full version has 20 pages, the logic-only version 18. Each log shows four underfull boxes. There are no overfull boxes, missing citations or unresolved references.

The [fresh student reader](../reviews/student-3.md) at Extra High accepted the full text at `7f98d1fc` and checked the two typesetting edits locally. The reader received no earlier diagnoses, recorded a verdict before reading CHARLES.md, and then confirmed that the statements at words and at finite states can be understood independently of the algorithm. All assessments in this pass are internal.

## Review 4

The [student brief](../harness/STUDENT.md#check-every-sentence-as-you-reach-it) keeps established ideas and problem definitions in scope. It requires a reminder when a variable returns after a full column away and a reason for each sentence when the reader reaches it. A later sentence can help identify a repair. It cannot justify the earlier sentence on first reading. The project copy uses pinned links to the general writing requirements.

The [first student](../reviews/student-4.md) at Ultra, [James](../reviews/james-4.md) at Max and [joint Blondin–Pérez](../reviews/blondin-perez-4.md) at Ultra independently read the source at `782e476e` with its rendered columns. All three requested changes. Every agent in this round used GPT‑6.3 Astra. The students read in isolated contexts.

| Where the reader got stuck | What changed |
| --- | --- |
| The abstract introduced limits and simultaneous upper images without relating them to the input. | Failure of separation for one pair of preimages motivates limits. The two outside copies in insertion explain why simultaneous choices matter. |
| The overview could be read as fixing the source before the search. | Both words are sought with prescribed images. The enlarged set is available at an idempotent limit of powers of the first word. |
| Several constructions appeared before their purpose. | The desired support bound precedes the forest argument. The need to multiply supports precedes the cut hypothesis. Before the algorithm asks the reader to check round `b−1`, the text explains why monotonicity makes this one check sufficient. |
| The second reversal required both arguments to be relations. | Section VI follows a pair used as a middle value one level down. A further reversal keeps that pair at the lower word. The text specifies when this step arises. |
| The proof of Theorem 1 reused an unbound accepting set. | It now gives the first input as a preimage, reconstructs the candidate language and tests disjointness before calling it a separator. |
| The group extension asked a value to pass an equivalence. | It asks for occurrences at words agreeing with the empty word on the group languages. It distinguishes the two independent occurrences from the single joint occurrence. |

The [second student](../reviews/student-4b.md) at Extra High checked `a44cca1c` after reflow. This reading caught, among other issues, two returning symbols, the input recognizer and the common-source table, and a missing conjunction between two requirements on a single witness. Both editorial readers reread `fc732c45`. The [scientific assessment](science.md#c14-scientific-check-after-the-fourth-student-reading) at Max covers the powers, reversals, letter generators, stopping test and group extension.

The scientist accepted the revised wording at `a0a5f477` under [C10](science.md#c10-scope-and-status). The [layout reviewer](../reviews/knuth-4.md) at Extra High inspected all 24 distinct rendered pages across the editions. Keeping the last question and its equation together moved the paragraph to page 22. This TeX grouping is the only change from `a0a5f477` to `026184b4`. The reviewer checked the two changed pages. All other pages rendered identically.

The [third student](../reviews/student-4c.md) at Extra High read the full paper in order, using the unchanged pages 1–20 from `a0a5f477` and the last two pages from `026184b4`. The student found no unresolved difficulty with sentence motivation, changes of goal or the return of symbols. Both editorial readers checked the final changes locally. James suggested announcing the change of state in Example 25. We kept “For instance” because the preceding claim of correctness gives the computation at \(aab\) an immediate purpose, and the student could follow the change of state.

The full edition runs to 22 pages and the logic edition to 19. The logs report five and three underfull horizontal boxes respectively. Neither has overfull boxes, missing citations or unresolved references. The labels and the sequence of mathematical environments agree with review 3. We reran the finite checks of the examples described there.

## Review 5

The new [student criterion](../harness/STUDENT.md#ask-what-each-new-name-distinguishes) asks what distinction a name expresses. We applied the same question to notation. [James](../reviews/james-5.md) at Max and [joint Blondin–Pérez](../reviews/blondin-perez-5.md) at Ultra read the complete paper independently at `026184b4` and again at `885348c1`. All agents in this round used GPT‑6.3 Astra. We used local sources only.

| Previous wording or notation | Revision and reason |
| --- | --- |
| A word passes a test. | The word belongs to a language. For the preorder, every language in the class containing the first word also contains the second. This distinguishes sentences, languages and the decision to be made. |
| Test the gaps. | In a marked product the intervening words $w_i$ belong to prescribed languages $L_i$, including the cases of the prefix and suffix. Fixing the surrounding words gives a two-sided quotient. |
| Test morphism. | For a finite family $\mathcal L$ closed under quotients, $q(w)=\{L\in\mathcal L\mid w\in L\}$. Inclusion on the image explains the order, and a principal upset pulls back to an intersection. Algorithm 1 returns the family explicitly along with its morphism and the expansion. |
| Upper word, finite observation, block color. | Use the inequality between words, the morphism $\beta$ into a finite monoid and the idempotent product of the interval. Each was already available. |
| $I(w)$ in Example 15. | For a finite word $w$ at the first level, the words having $w$ as a scattered subword form the least language of the level containing $w$. Its image is $D(w)$ by density. The example now proves this before using it. |
| $\operatorname{Occ}(R)$ in Section VIII. | The image $R[K]$ already expresses the full set of values. The domain here includes the profinite words, which matters for insertions at limits. |

We kept **common source** because its existential quantifier precedes the choice of an image in $F$. The **full support** is the entire set available above a word. A proper subset can behave differently in the depth bound. A **round** includes closure after insertions. The proof of termination uses the stronger property of a **safe** round, which allows arbitrary insertions of safe rounds at lower indices. The explanation of (16) gives the inequality $m\leq m_1m_2$ for each $m\in S(uv)$ so that the reader can see exactly how the factorization property differs from closure under products.

The [scientist](science.md#c15-scientific-check-of-the-fifth-revision) at Max checked the revisions under [C10](science.md#c10-scope-and-status). We corrected the finiteness condition in the question about covering and clarified which sequences must exhaust the languages of the class. The running example now explicitly compares $D(aab)=\{0\}$ with the set $\{0,aba\}$ at its finite state. The word $aa$ supplies the common source. We rechecked all 18 states, the cyclic example and the six maps. A separate example in C15 explains why a family sufficient for separation can still fail the common-source condition. It is confined to the research record.

The [layout reviewer](../reviews/knuth-5.md) at Extra High inspected all 24 distinct page images in the two editions at `04fcf123` and rechecked the five pages that changed in `d34edf31`. The full paper has 22 pages and the logic edition 19. Each log has three underfull horizontal boxes. Neither reports an overfull box, missing citation or unresolved reference. The labels, environments and citations remain in the same order as in review 4.

James checked the changes at `04fcf123` and suggested making the direction of the factorization inequality explicit. Joint Blondin–Pérez checked the changes from the first revision to `d34edf31`. We retained the author's style where a proposed wording change concerned only the use of “shall”.

The [first student](../reviews/student-5.md) at Extra High accepted `04fcf123`. A [fresh student](../reviews/student-5-final.md) at the same effort read `d34edf31` in full and flagged two returns of $K$ and the use of “lattice join” for the lattice generated by two classes. We removed the unnecessary first use of $K$, recalled that $K$ consists of the profinite words and used the formulation from Theorem 46. This student rechecked the affected passages of `4758cdd2` locally. The scientist checked the four changes and the layout reviewer inspected the three affected pages. Every other page rendered identically.

The [release reader](../reviews/student-5-release.md) at Extra High read all 22 pages of `4758cdd2` in isolation. The proof of Theorems 46 and 47 returned to the requested level $j$ after a long discussion of the variable level $i$ in recursive calls. We added “For the requested level $j$” there. This is the sole edit in `ab173eb8`. Only pages 21–22 of the full paper changed on rendering. The logic edition is byte-identical.

### Final editorial verdicts

The release student checked the last clarification and reflow on pages 21–22 and found the issue resolved. This was a local check. Both independent editorial readers then confirmed the whole release at TeX `ab173eb8` and PDF `71ca8817` under the [narrative review skill](../../../.agents/skills/tcs-writer/mathematical-exposition/SKILL.md). [James](../reviews/james-5.md) accepted the argument as written, including the motivation for the move from morphisms to relations. [Joint Blondin–Pérez](../reviews/blondin-perez-5.md) accepted the terminology, quantifiers and algorithm output. Neither requested further changes. These assessments are internal.

## Review 6

The [returning student](../reviews/student-6.md), [James](../reviews/james-6.md) and [joint Blondin–Pérez](../reviews/blondin-perez-6.md) read the fifth release for details that draw attention without telling the reader why. We added this [question about emphasis](../harness/STUDENT.md#ask-why-a-detail-is-singled-out) to the project harness. The reports give the original locations and proposed repairs.

| Where | What the revision changes |
| --- | --- |
| Introduction and Section IX-B | The binary example shows what finite unions buy. A single $\Sigma_2[<]$ sentence accepting the empty word must be universal, so accepting $ba$ forces acceptance of $b$. The order of the blocks matters. The proof explains why even a nonempty input can leave an empty interval between marks. |
| Theorems 4 and 6, proof outline | Idempotence of $F$ lets us combine insertions. A second morphism lets us constrain the source by a regular language. The outline gives the reason for replacing $h$ by an idempotent limit before introducing the exponent in Section II. |
| Sections II–V | The density argument for finite morphisms is stated once. The calculation at the unit state ends with the bound needed for the letters. The convergence proof gives separate roles to the morphisms and the languages. Example 22 now follows Theorem 6's proof directly. We kept the change of alphabet as Remark 23, with its extra hypothesis. Example 25 states the separation problem first. |
| Sections VI–VIII | The compact separation argument for forbidden values now appears with the covers. Equality at the empty word moves to the computation of letter supports. Lemma 34 gives the formula with $T(a)$ directly and Lemma 33 supplies the starting letter image. The two coordinates stay distinct even when the rounds use the same inputs. |
| Algorithm 1 and Corollary 43 | Taking $n=\max\{0,b-1\}$ removes both branches for zero depth. No strict insertion can occur at depth bound zero. A successful check gives the enlarged value in $Q_{n+1}$. The corollary explains how access to the common-source table changes the stopping criterion. |
| Section X | Equality on the extra coordinates keeps the actual images on weakening. The preorder compares those images. The final example identifies when reversal alone fails. |

The [scientific check](science.md#c16-scientific-check-of-the-sixth-revision) covers the revisions under [C10](science.md#c10-scope-and-status), including the scope of the claim about a single sentence. We retained the distinctions between a state and a word, between a full support and a subset, and between an actual insertion and its justification at a different source. Each affects a witness used in the proof.

James and joint Blondin–Pérez reread the [first revision](review-6a.sha256) in full. The [isolated student](../reviews/student-6-final.md) found that naming an intermediate subgroup on page 10 and promising an insertion on page 12 did not yet say what made four useful. The revised example now says that an idempotent set with two images can still grow by insertion. The calculation in Section VI exhibits that set. The only other change shortens the level-one observation so that the paragraph no longer ends with a line containing only $A^*$.

James and joint Blondin–Pérez checked the two final edits locally and approved them. The [rendering review](../reviews/knuth-6.md) covered all 24 distinct pages across the two editions, followed by a check of the five pages that changed. The full paper has 22 pages and the shorter edition has 19. Both builds have three underfull horizontal boxes, no overfull boxes and no unresolved references or citations. We compared the labels, citations and environment counts with review 5, reran the calculations for all 18 states, the cyclic depths and the six maps, and verified that the patches reproduce the earlier sources.

The [fresh release student](../reviews/student-6-release.md) read all 44 columns of `d03bbb90` in isolation and audited the return of variables after reflow. The student accepted the exposition for the stated reader. The scientific check and the reader assessments are internal.

## Review 7

The student who read the entire sixth release recommended defining $\Sigma_j[<]$ by a single prenex sentence. The student and the scientist independently proposed the same split for separation of $X$ from $Y$. We kept the quantifier blocks possibly empty and the domain $A^*$ throughout.

| First language | Computation | Separator |
| --- | --- | --- |
| $\varepsilon\notin X$ | Separate $X$ from $Y$ in $\mathcal P_j$. | Intersect the result with $A^+$ and translate it with a leading existential quantifier. |
| $\varepsilon\in X$, $j>1$ | Separate $Y$ from $X$ in $\mathcal P_{j-1}$. | Negate the resulting sentence and take the first block at level $j$ to be empty. |
| $\varepsilon\in X$, $j=1$ | Check whether $Y$ is empty. | Only $A^*$ can work. |

The distinction is necessary even for $X=\{\varepsilon,ba\}$ and $Y=\{b\}$. At two blocks each singleton in $X$ can be separated from $Y$ individually. A single prefix accepting the empty word would have to be universal. Deleting a position from $ba$ then forces acceptance of $b$. The abstract and Theorem 7 therefore place the reduction to preimages and simultaneous separation at the polynomial levels.

The returning student checked the changed passages of `18aec9b9` and recommended specifying that blocks merge by prefix position. The [scientist](science.md#c17-single-prenex-sentences) checked that proof and both subsequent clarifications. Proposition 44 works with the quantifiers on each branch while splitting the word, including empty intervals. It moves them to the front only on nonempty whole words. The proof of Theorem 1 explains how to recover a defining expression from the separator automaton.

[James](../reviews/james-7.md) and [joint Blondin–Pérez](../reviews/blondin-perez-7.md) read all 23 pages of the full edition at `1dd6060a` and approved the change. The shorter edition has 20 pages. In each edition only the bibliography uses the extra page. Both builds retain all 87 labels and the same mathematical statements by count. The citation to Perrin–Pin and Pin–Weil now accompanies the general correspondence in the introduction. Proposition 44 states the precise version proved here. We reran the 18-state, cyclic-depth and six-map checks and verified the reverse patches.

The [fresh student](../reviews/student-7.md) read the complete release and checked the return of variables in the rendered columns. The student found no remaining barrier, including in the translation over empty intervals. The [layout reviewer](../reviews/knuth-7.md) checked all 26 distinct rendered pages across the two editions. Proposition 44 and the proof of Theorem 1 fit on page 19. The typesetting leaves $A^*$ alone on a short line there. The reviewer judged this cosmetic.

## Review 8

The author proposed stating the logical problem for languages of nonempty words. The returning student and the [scientific reviewer](science.md#c18-nonempty-words) agreed that the introduction can give the reduction for arbitrary inputs in a footnote. When the first language contains the empty word, the reduction uses the opposite separation direction at one fewer block for $j>1$. At $j=1$ the sole possible separator in this case is $A^*$.

The algebra still includes the empty word. Adjacent marked letters can leave empty factors, and the recognizing morphism maps the empty word to the identity. Equation (1) uses $\Sigma_i=\operatorname{Pol}(\Pi_{i-1})$ with $\Pi_i=\operatorname{co}\Sigma_i$. Thus $\Pi_0$ supplies the factors at level one. For $i>1$ comparing two words in $\Pi_{i-1}$ reverses the comparison in $\Sigma_{i-1}$. The two reviewers checked the index change through the examples and Algorithm 1. Section X introduces $\mathcal P_i,\mathcal V_i$ for arbitrary bases and explicitly relates them to the earlier construction after Lemma 45.

Proposition 44 first handles formulas on possibly empty intervals, then puts the quantifiers in front on the nonempty whole word. The proof of Theorem 1 uses the same construction for every pair of inputs. After the readers checked draft `a30e10e2`, we specified the domain of the hierarchy in the abstract and the domain of the membership problem in the introduction. We also clarified the last case in the footnote.

The [fresh student](../reviews/student-8.md), [James](../reviews/james-8.md) and [joint Blondin–Pérez](../reviews/blondin-perez-8.md) read `42aa97df` in full. The [last three edits](review-8a-to-8.patch) affect only the following pages.

| Page | Issue and change |
| --- | --- |
| 7 | James found the second negation in Example 15 hard to parse. The text now invokes Example 2 to rule out a common scattered subword of image zero. |
| 14 | The student's column check found that $H$ returned before the reminder of its role. The first sentence mentioning $H$ now identifies it as the monoid of values of $S$. |
| 18 | James needed to look up (22) during the stopping check. The display after (24) now shows the two witnesses and the comparison in $\Pi_{j-1}$ explicitly. |

The student accepted all three passages in a local check of `6e63b5bb`. The full reading concerned the preceding text. The scientist checked the changes under C18. The [layout reviewer](../reviews/knuth-8.md) checked all 25 distinct rendered pages and the three pages that changed. The other page images are byte-identical. The shorter PDF remains an excerpt with the same introduction, including its preview of the group extension in the full paper.

The PDFs have 22 and 20 pages. Both builds report two underfull lines, no overfull boxes and no unresolved citations or references. All 87 labels and 36 proofs remain. The case display in Proposition 44 is gone. The correspondence is cited both in the introduction and at the proposition. We reran the checks of the 18 states, the cyclic depths and the six maps. The [complete patch](review-7-to-8.patch) recovers review 7 when reversed. Reversing just the [last three edits](review-8a-to-8.patch) on the current source instead recovers the student's initial reading copy.

## Review 9

The [student harness](../harness/STUDENT.md#give-a-concrete-example-before-reading-on) now asks for a small input, the result and the words that justify each interpretation before reading on. Each change in the kind of object needs its own explanation. We check the introduction independently of any convention supplied in the abstract.

The [initial student](../reviews/student-9.md) read the abstract and introduction of `6e63b5bb` in isolation. The abstract mentioned intervening words and licensed the student's interpretation of the phrase “empty interval.” The introduction itself did not say how a set of positions gives a word subject to a language requirement. The student also found four issues in the opening. [James](../reviews/james-9.md) and [joint Blondin–Pérez](../reviews/blondin-perez-9.md) returned for independent readings of the complete manuscript.

| Example or question | Change in the paper |
| --- | --- |
| Marking the only position in $a$ or $b$ leaves the same empty prefix and suffix. | The abstract specifies the letters at the marked positions and explains the languages for the other factors. The introduction works through $aba$. Proposition 44 shows how to restrict existential and universal quantifiers to the positions of a factor. |
| Why compute a finite family from a morphism? | The abstract first states the simultaneous separation problem for all the languages recognized by that morphism. |
| Length parity at $\varepsilon$ with middle word $a$ | The new image is odd. Insertion retains even as well. The overview writes the enlarged set explicitly before multiplying several such sets. The [scientific check](science.md#c19-insertion-and-the-finite-calculation) explains the role of idempotence. |
| Where can one put marks on a profinite word? | The overview uses a finite representative and $k+3$ copies for $k$ marks. The proof of Lemma 11 still gives the stronger result for arbitrary profinite words. |
| Enlarging a set, weakening it and repeating | The depth argument explicitly counts paths with products and insertions. Lemma 19 deals with weakening by keeping a larger set. |
| What does computation of a union tell us about one word? | The discussion before Corollary 43 names the union over all profinite words. Before Theorem 31 the length example distinguishes a limit of supports from the support at a limit. |
| Can we tell whether a product is the identity from the two individual answers? | In the group of order three, $g^2$ and $g$ are both nonidentity, yet $gg^2$ and $gg$ give different answers. |

The new wording also identifies which languages are concatenated in the forest argument and which points converge in the compactness proof. The quotient example in Section V explains how much of a scattered subword the two contexts supply.

The scientist checked the changes through `13ad055d` and the four clarifications in `eeabcd7f`. James and joint Blondin–Pérez reread the revised paper and accepted the latter text. The stopping check now concerns insertions that enlarge a set. We kept the equation $F^2=F$ in the main argument, where the reader can see its role in combining several insertions. The [layout reviewer](../reviews/knuth-9.md) checked all 26 distinct pages. Removing “therefore” and “again” at the end of the proof of Theorem 49 kept the reference to (27) with its sentence. Only the last two pages of the full edition changed in that pass, and the reviewer checked them again.

A [second, isolated student](../reviews/student-9-print.md) read all 23 pages of `13ad055d` in sequence, including the examples, proofs and algorithm. The reader reconstructed the product $\{a\}b\{\varepsilon\}a\{\varepsilon\}$ at first use and checked it again in the proof of Proposition 44. The student accepted the exposition and identified Remark 23 as optional. We kept it because it answers whether stability depends on the chosen generators and states precisely when the alphabet may change. The [reverse patch](review-9a-to-9.patch) from the final manuscript recovers this student's reading copy.

We compared the labels, citations and environments with the previous release. All 87 labels and 36 proofs remain. The full paper has 23 pages and the reading copy has 20. Neither build reports missing references or box warnings. We checked the 18 states, cyclic depths and six transformations again. Two further finite checks exercised the revised explanations. For all 1,365 ways of marking binary words of length at most five, the restricted existential and universal letter predicates agreed with the predicates evaluated on the corresponding factors. For 104,625 binary tuples $(v,x,w,y)$ with $|v|\leq4$ and the other lengths at most three, the unmatched part of $v$ was a scattered subword of $w$ exactly when $v$ was a scattered subword of $xwy$.

The same reader separately checked the five edits and their reflow in `ee308226` and found no new barrier. This was a local check. The complete independent reading applies to `13ad055d`.

## Empty-word reduction after review 9

The [local edit](review-9-to-10.patch) replaces the page 1 footnote with a single sentence after Theorem 1. Remark 45, after its proof in Section IX-B, handles arbitrary inputs. For a fresh variable $x$, $\exists x\,\varphi$ rejects the empty word. In the opposite case $\forall x\,\neg\varphi$ accepts it and reverses the separation direction on nonempty words. The remark gives the separate one-block case. This is the [same reduction](science.md#c18-nonempty-words) with explicit sentences.

The reference on page 1 and the complete remark on page 20 were checked in both editions. The shared numbering in Section X advances by one. The full edition has one underfull vertical box on page 22, with legible text and displays. This was a local edit and layout check. The preceding review reports refer to their recorded revisions.

## LIPIcs layout

The [layout change](review-10-to-11.patch) uses the bundled LIPIcs v2021 class. The abstract ends on page 1, the contents occupy page 2 and the introduction starts on page 3. We checked all 45 contents links in the full paper (41 pages) and all 36 in the shorter edition (36 pages) against their printed destinations. Both builds ran without warnings. The abstract is unchanged. From the introduction onward, the only source changes replace `compactitem` with `itemize`.

## Profinite words

The [notation change](review-11-to-12.patch) removes the abbreviation $K$ for $\widehat{A^*}$. The text now names profinite words directly and the formulas show the domain, in particular $R[\widehat{A^*}]$ in Section 8. This local edit preserves all labels, citations, cross-references and 36 proof environments. Both editions compiled without warnings and all contents links were checked.

## Explicit levels and updates

The [notation change](review-12-to-13.patch) writes $R\uparrow_k T$ throughout Proposition 35 and its proof. A single middle value gives the update $t[\downarrow m]$. Section 6 now writes $\mathcal D(H)$ for the downset monoid. The ordinary rounds in Section 7 use $\mathsf I(\mu)$ directly. Both builds ran without warnings. We checked all contents links and compared the lists of environments, labels, citations and references with the previous version.

## Vocabulary of the original draft

The [changes](review-13-to-14.patch) return to the projection $\eta$ and relational morphism $\rho$ of the [original manuscript](../../../src/main-flawed.tex). For a refinement $\lambda$, completeness requires $D(u)\subseteq\rho(\hat\lambda(u))$ at every profinite word. Correctness requires a common first witness for $(\eta(x),\rho(x))$. The first witness may have a different image under $\hat\lambda$. Examples 2, 15 and 25 illustrate the distinction. A $\mathcal V$-pair is relative to a morphism. The paper reserves *state* for automata.

James and the joint Blondin–Pérez reader read the full integrated draft 14c34754 and checked the subsequent changes. The [student log](../reviews/student-14.md) records a complete independent reading of that draft and focused checks of the revisions. All three reported no remaining objection to the changed passages in b7139d4f. Definition 13 applies product closure to the relation on $N\times 2^M$. The proof of Theorem 7 uses $q(w)$ at the representative $w$ of the output refinement. The student also prompted the explicit reduction of (26) to (22) for the trivial base.

Against the preceding version, no individual proof, example or remark grew in TeXcount prose words or occupied lines in the full PDF. The line counts include displays and exclude running heads, scripts and accents.

| Argument | Number | Prose words before | After | Lines before | After |
|---|---:|---:|---:|---:|---:|
| Proof | 36 | 5,735 | 5,416 | 509 | 493 |
| Example and remark | 8 | 1,288 | 1,203 | 129 | 125 |

Both editions built without warnings. The full paper has 40 pages and the shorter edition has 35. All 88 labels and the citation sequence were preserved. We checked all 45 and 36 contents links against the printed page numbers.

### Notation for quantifier alternation

[Review 15](review-15.sha256) uses $\Sigma_i[<]$ for sentences and the languages they define on $A^+$. The same notation on $A^*$ denotes the classes in (1). Proposition 44 states exactly how restriction relates the two domains. Remark 45 treats the separate question of finding a single prenex sentence on inputs that may contain the empty word.

The [patch](review-14-to-15.patch) includes the focused James, Blondin–Pérez and student review changes. The proof of Theorem 1 identifies the expression translated into a sentence and Remark 45 makes the final negation step explicit. Both editions retain their page counts (40 and 35). No proof, example or remark occupies more lines. Labels, references and citations agree with review 14.

### Reproducing the sources

The [current manifest](review-15.sha256) identifies the source and both PDFs. The patches preserve the earlier review texts. The [patch from review 2](review-2-to-3.patch) also records the bibliography changes. From `clean-2/`, recover the sources in a temporary directory as follows. The reverse patches were tested against the frozen sources.

```sh
work=$(mktemp -d)
cp main.tex bib.bib define.orgtex "$work/"
patch -s -R -p1 -d "$work" <records/review-14-to-15.patch  # b7139d4f
patch -s -R -p1 -d "$work" <records/review-13-to-14.patch  # a72f8cea
patch -s -R -p1 -d "$work" <records/review-12-to-13.patch  # 6538a303
patch -s -R -p1 -d "$work" <records/review-11-to-12.patch  # 359cac00
patch -s -R -p1 -d "$work" <records/review-10-to-11.patch  # 304744e4
patch -s -R -p1 -d "$work" <records/review-9-to-10.patch   # ee308226
patch -s -R -p1 -d "$work" <records/review-8-to-9.patch    # 6e63b5bb
patch -s -R -p1 -d "$work" <records/review-7-to-8.patch    # 1dd6060a
patch -s -R -p1 -d "$work" <records/review-7b-to-7.patch   # 7fe55f6b
patch -s -R -p1 -d "$work" <records/review-7a-to-7b.patch  # 18aec9b9
patch -s -R -p1 -d "$work" <records/review-6-to-7a.patch
(cd "$work" && sha256sum main.tex bib.bib)  # Compare with review-6.sha256
patch -s -R -p1 -d "$work" <records/review-6a-to-6.patch
(cd "$work" && sha256sum main.tex bib.bib)  # Compare with review-6a.sha256
patch -s -R -p1 -d "$work" <records/review-5-to-6a.patch
(cd "$work" && sha256sum main.tex bib.bib)  # Compare with review-5.sha256
patch -s -R -p1 -d "$work" <records/review-5d-to-5.patch   # 4758cdd2
patch -s -R -p1 -d "$work" <records/review-5c-to-5d.patch  # d34edf31
patch -s -R -p1 -d "$work" <records/review-5b-to-5c.patch  # 04fcf123
patch -s -R -p1 -d "$work" <records/review-5a-to-5b.patch  # 885348c1
patch -s -R -p1 -d "$work" <records/review-4-to-5a.patch
(cd "$work" && sha256sum main.tex bib.bib)  # Compare with review-4.sha256
patch -s -R -p1 -d "$work" <records/review-4b-to-4.patch   # fc732c45
patch -s -R -p1 -d "$work" <records/review-4a-to-4b.patch  # a44cca1c
patch -s -R -p1 -d "$work" <records/review-3-to-4a.patch
(cd "$work" && sha256sum main.tex bib.bib)  # Compare with review-3.sha256
patch -s -R -p1 -d "$work" <records/review-2-to-3.patch
(cd "$work" && sha256sum main.tex bib.bib)  # Compare with review-2.sha256
patch -s -R -p1 -d "$work" <records/review-1-to-2.patch
(cd "$work" && sha256sum main.tex bib.bib)  # Compare with review-1.sha256
```
