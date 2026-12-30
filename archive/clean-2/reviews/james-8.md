# James reading of round 8

**Verdict.** The argument holds together from the opening question through the group extension. I found one place where I had to turn back to reconstruct the algorithm’s question. The repair is local. I found no gap in the argument. I read the release source (SHA-256 prefix `42aa97df`), the bibliography and the rendered pages of both versions in order.

**First pause.** On p. 7 L, Example 15, lines 920–923, “Neither can both \(aba\) and \(bab\)” made me reread the negation. “By Example 2, it cannot be a scattered subword of both \(aba\) and \(bab\)” makes the earlier calculation do the work.

**Where I lost the thread.** On p. 18 L, lines 2562–2566, “check whether there exist \(h,z\) satisfying (22)” gives the substitutions for the relations. The comparison itself is on p. 16 R, before the termination proof. At the point of deciding whether to stop, I wanted to see which word must already carry \(F\) and which supplies \(m\). Replace the instruction and its display with

> check (22) at level \(j\) by asking whether there are profinite words \(h,z\) with
> \[
> t=(p(e),F)\in Q_n(h),\qquad \hat\mu(z)=m,\qquad h\leq_{\Pi_{j-1}}z .
> \]

Lines 2548–2550 already identify \(S\). Keep the next sentences distinguishing the image \(p(e)\) from the state \(e\).

**One calculation.** The opening \(a,ab\) test earns the question about the number of blocks (pp. 1–2). Examples 2, 15 and 25 then give a complete path to a separator. At image \(0\), \(aa\) and \(bb\) yield the two maximal sets \(\{0,aba\}\) and \(\{0,bab\}\). Their union has no common source there. Recording scattered subwords of length at most two distinguishes the sources. Even though \(q(aab)\leq q(aba)\), the source of image \(0\) justifying \(aba\) at that state is \(aa\). The two minimal records give \(L_{aa}\cup L_{bb}\), which misses \(ab,ba\). In a sentence, choose two ordered positions carrying the same letter.

**What carries through.** Example 22 returns at lines 1650–1667 and 1857–1862 exactly where the image alone and then limits alone lose information. The reversal in (23) keeps the whole old value together. Proposition 44 handles empty intervals before merging blocks on nonempty inputs, in accord with footnote 1. The extension explains why a single bit for agreement with the identity fails under products (lines 2959–2964). Example 50 closes the argument by showing how reversal alone would force \(000\) at a state of image \(011\), despite the separating upset.

**Local recheck of `68745de0`, p. 18 L, lines 2562–2569.** Resolved. The display specializes (22) correctly and fits on one line below (24). I can now see at once that \(h\) carries the whole pair \((p(e),F)\), that \(z\) supplies \(m\), and that only the image of \(h\) is prescribed. This check covered the revised passage and its rendering.

**Local recheck of `6e63b5bb` (print).** Both edits read clearly on the rendered pages, with Example 15 now citing Example 2 for the absence of a common source (p. 7 L) and the proof naming \(H\) as the value monoid of \(S\) before introducing \(H'\subseteq H\) (p. 14 L).
