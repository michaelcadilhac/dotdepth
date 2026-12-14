# James review of clean-8

**Accept B.** I grade [A](../records/a.sha256) **A for structure, A for conceptual economy and A− for exposition**. I grade [B](../records/b.sha256) **A in all three categories**. I prefer B to [clean-7 Q](../../clean-7/main.tex). Each edition gains a page. In exchange, the reader can follow the same tuples from the example through the recursive call and see why the proofs in §5 can keep the problems fixed.

## Reading A from the opening through the proofs

* **Pages 3–7.** Line 118 gives the first obstruction. The very positions that work in \(a\) still work in \(ab\). The displayed sentence and the question at lines 125–127 show what a second block buys. Lines 144–150 distinguish Place’s three-block result from a procedure that takes \(j\) as input. Example 2 earns the common first witness in (2). Definition 4 and Theorem 5 give a meaning to the greatest set before §1.3 asks which pairs occur somewhere. Page 7 explains both requirements on the bound throughout a closed set and why the algorithm need never find the auxiliary morphism.
* **Pages 8–15.** The cyclic example explains why querying finite images of a given word cannot suffice. The contents then lead from the apparent circularity of insertion to two actual reversals, the algorithm and termination. The table on page 14 improves on Q’s tree diagram. The reader can check \(g,x^3,y\) against the letter images, recover the two bounds \(16,2^{64}\), and find \(X^-\) in both positions. Safety earns its one use in Lemma 16 because the new factor can be larger than the whole previous monoid.
* **Pages 16–24.** Lemma 18 preserves the input at equality with the new bound. Lemma 19 uses the original families. This distinction makes both applications of Theorem 21 on page 18 easy to recover. The main gain over Q is in §5. Lemma 22 keeps the tuples that split at every cut. Lemma 25 counts right products in the old monoid, explaining why both \(t\) and \(t^\omega\) are available. The cyclic example shows why we need both. Lemma 26 counts in the new set coordinate and fixes one coarse image witnessing failure throughout the refinements. The final proof returns to the old tuple and explains why (12) still holds at the limit.
* **Pages 24–31.** Example 28 answers the question posed by Example 2. The proof of Theorem 1 delivers a sentence and Remark 30 resolves the empty word. The full edition then identifies which comparisons must change. Example 35 closes the argument with the separator distinguishing \(011\) from \(000\).

## Repairs and recheck of B

The first point where I lost the thread in A was §1.3, lines 425–446. “Smaller” suggested fewer monoid elements. I wanted “restricted” and an explicit assignment of \(L,N\) to the lower and upper tuples. B gives both, and states which inputs the new coordinate allows. At A lines 1045–1046 “which insertions gave the values” suggested saving derivations. B says “which insertions are allowed in each problem” and recalls the input tuple before taking powers. At lines 1949–1952 the shorter question “Why take subsets separately?” now fits on page 24. Page 25 opens with the answer.

I read the complete A source in order and the local [bibliography](../bib.bib). I verified the [A](../records/a.sha256) and [B](../records/b.sha256) manifests, checked the extracted text against both PDFs for each revision and inspected all distinct rendered pages. In A, 22 of the 27 shorter pages match the full edition exactly. The [B changes](../records/b.patch) affect only pages 6, 14, 15, 24 and 25 in both editions. Each revised page renders identically across editions. The stray character in the extracted sum on page 15 is gone. No remaining narrative objections.

## Recheck of C and D

**A for structure, conceptual economy and exposition in both revisions.** I verified the [C](../records/c.sha256) and [D](../records/d.sha256) manifests and checked the changed pages in both editions. In [C](../records/c.patch), page 7 now explains exactly which two blocks we retain and why we can use the whole preimage of \(e\) for a nonempty intervening product. The reader can reconstruct the compression in §5.4, including the case of adjacent blocks. The line breaks on pages 1, 14 and 19 preserve the argument.

[D](../records/d.patch) improves the end of the proof on page 24 by removing the isolated final word. One optional edit remains. “This completes the induction” occurs twice on this page, first for the forest height and then for the number of right products. At line 1939 I would end with “This proves the theorem.”

## Verdict on E

**Accept E. A for structure, conceptual economy and exposition.** The [two revised endings](../records/e.patch) identify the inductions separately. The bound on the length closes the induction on height. Passing to the limit with the old tuple fixed proves the step for \(d\). Both fit cleanly before §6. I verified the [E manifest](../records/e.sha256). Page 24 is the only changed page and renders identically in both editions. No further narrative changes recommended.

## Final verdict on F

**Accept F. A for structure, conceptual economy and exposition.** I checked the [two reminders](../records/f.patch) against the [F manifest](../records/f.sha256) and inspected all three changed pages. Page 23 of both editions recalls what \(D_X(u)\) contains and why the proof must obtain the whole set with each old tuple. Page 28 of the full edition identifies \(b_k\) as the insertion bound and \(c(t_k)\) as the number of distinct right products of the input set just before (14). Both reminders fit in place. No further narrative changes recommended.
