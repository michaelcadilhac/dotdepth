# Scientific recheck of v50

[Paper](../versions/v50/paper.pdf) · [Source](../versions/v50/paper.tex) · [Questions raised on v49](voice-v49.md) · [Reference map](../reviews/full-paper/references-v50.md)

The scientist checked the full change from v49, the affected dependencies and the corresponding rendered passages. The earlier full scientific reading carries over on unchanged passages. The scientific verdict on the revision is favorable.

## Conventions and dependencies

Section 1.1 points to §2 for the first-order conventions. The [explanation on p. 7](../versions/v50/paper.tex#L584) expressly separates prenex conversion on nonempty words from the argument about membership of the empty word in each of the two classes. The conversion used in the [proof of Lemma 3.7](../versions/v50/paper.tex#L1084) concerns sentences alone and is independent of the correspondence for languages. The forward reference introduces no circularity. In applying [Place’s convention](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=2), a test obtained by moving quantifiers can have higher rank. It is still one fixed test, and the hypothesis supplies an assignment at every rank.

The extended finite morphism is a coordinate projection. Regular tests explicitly use a finite target. In §3.2 both variables in the comparison are quantified. Example 3.3 shows why equal images may fail to give a common witness and now says why its first image is nonidempotent. The opening of §4 points to Corollary 4.13 for the claim about input trees. Theorem 4.12 concerns a single attachment. Section 4.5 specifies deletion of a root edge. In Lemma 5.5 the root recovered from either comparison need only be a profinite word. All six local points and the continuity explanation from v49 are settled.

## What passes from one root to another in the overview

The independent student asked whether the sentence “We chose \(h\) so that this tuple is also generated at \(h\)” in [§1.3](../versions/v50/paper.tex#L521) concerns the old tuple alone. The scientist checked the full condition of [Lemma 6.8](../versions/v50/paper.tex#L2513). It requires \(D_r(w)\subseteq D_r(h)\) for every \(w\in C\) and every \(1\le r\le |K|\). Lemma 6.4 supplies all these inclusions for the same \(h\) in [Lemma 6.9](../versions/v50/paper.tex#L2640). Since \(v\in L\subseteq C\), a joint solution with \(r>n\) transfers as a single tuple \((t,p_1,\ldots,p_r)\). This is exactly what Lemma 6.1 needs to merge the split pairs on the same root. The expanded tuple need not be idempotent. The other case \(r=n\) uses a solution in the same finite quotient class and requires no such transfer. The overview should name the old tuple together with all new entries.
