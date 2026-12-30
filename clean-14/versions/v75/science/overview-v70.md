# Scientific recheck of v70

I compared all five changes in the [v70 source](../versions/v70/paper.tex) with [v69](../versions/v69/paper.tex), checked their dependencies and inspected [PDF](../versions/v70/paper.pdf) pp. 4–6, 11–12, 20, 24–25 and 27–28. The [v69 objection](overview-v69.md#scope-of-a-shortcut) is resolved. No further scientific change is required within this scope.

| Frozen file | SHA-256 |
| --- | --- |
| Source | `e894225a69e88d4a0c0a6bc71104bb82a916acb51b1f5bd2195797de2971c2f3` |
| PDF | `216f27a11c42cbd1a7e3180676467d8347ea1b48944c8969da849e559d52322e` |

[Attachment and comparison](../versions/v70/paper.tex#L395-L468) keep \(u\) fixed within an assignment. Ranging over \(u\) gives all pairs. A successful weak comparison retains the premise \(p\) at some idempotent root \(h=v^\omega\), where \(emf\) is an allowed middle by [Lemma 6.5](../versions/v70/paper.tex#L1864-L1949). In the separate argument for appending \(h\), the shared root entry gives \(\delta(v^\omega)=\delta(h)\). Lemma 5.2 thus gives \(\pi(v^\omega)=\pi(h)\), as used in [Lemma 5.9](../versions/v70/paper.tex#L1362-L1379).

[Splitting](../versions/v70/paper.tex#L478-L504) now excludes shortcuts in \(F\) within a pair. A shortcut in \(F\) between steps from different equations extends to one in \(B\) since \(F\subseteq B\) and \(B^2\subseteq B\). Distinct targets bound the number of copies by \(|K_S|\). Merging the two consecutive entries gives \(x(pdq)=(xa)dq=y\) by [Lemmas 7.1–7.2](../versions/v70/paper.tex#L2235-L2339).

The [products](../versions/v70/paper.tex#L506-L514) now have the labels \((\beta(v),t)\) of [Lemma 7.9](../versions/v70/paper.tex#L2702-L2764). Induction includes limits at each height. The [three uses of Lemma 7.4](../versions/v70/paper.tex#L2408-L2455) retain the [v69 justification](overview-v69.md#products-and-finite-quotients). The singleton returns solutions to \(u\). A common idempotent label puts the factors, their nonempty products, limits and idempotent powers in one finer class, providing a common idempotent root for merging. A separate refinement partitions \(L\) and supplies a witness in \(L\) for each piece. Either witness may lie outside its finer class.
