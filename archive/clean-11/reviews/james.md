# James — clean-11 A

**9/10 for the argument as it reads.** I read the complete frozen `build/a/main.tex` in order through the proofs, examples, algorithm, group extension and closing questions. Its SHA-256 starts with `caa8e8bb7112`. Line numbers below refer to that file. I checked passages in the rendered text and consulted the local bibliography and the opening of `src/main.tex`. I then compared the concepts with `clean-7/main.tex`. I used no external sources. This is a narrative assessment, including a check of the reasoning I needed to follow the argument.

## Where I first lose the thread

Lines 110–121 give me a reason to ask the question as soon as the witness in \(a\) survives in \(ab\). The last-letter formula answers it in two blocks. Lines 139–145 then separate what was known for three blocks from the claim for an input \(j\). I can follow the same example into marked products, then the unary failure of finite witnesses, and finally the reason for keeping a whole set in Example 2. In particular, two different words of image \(0\) really do force a choice between \(aba\) and \(bab\).

**Lines 406–419, first at “the tuple still contains the earlier sets.”** I have just seen a set of pairs. Which tuple contains which set, and what is the lower word required to keep? The passage needs one concrete reversal before the question about depth. I would replace the end of the first paragraph and the start of the second with this.

> Write \(s=\hat\mu(h)\). For \(j>1\) we seek a tuple \((m,F)\), where \(F\) is a set of pairs available above a single \(z\) of image \(m\) at level \(j-1\), and \((s,E)\in F\). The new comparison is at level \(j-1\), but obtaining the member \((s,E)\) can still require insertions at level \(j\).

These are the data needed for the test. The algorithm later keeps additional coordinates. One can say “we bound how often we add sets of earlier tuples” here and introduce the power monoid once, at line 1036. At \(j=1\) the comparison imposes no condition on the two witnesses.

**Lines 437–451.** The count explains why \(E\) can still be obtained. The next sentences refer to “the middle” and “the input” before explaining how one gets \(F\) together with \(m\). This is the place to tell the reader the real force of Theorem 20 and link the two halves of the overview.

> Even with these insertions disabled, \((s,E)\) is still available at \(h\). At \(z\) we can keep \(m\) and obtain in one set all pairs available above \(z\) under this restriction, including \((s,E)\). Theorem 20 proves this even when \(m\) is itself a tuple. If the computation misses the output of a strict insertion at every depth, it must also miss this larger tuple at every depth. Section 4.4 shows why we cannot keep repeating this step.

This explanation assumes the reversed test at \(j>1\). The next paragraph about obtaining the whole set would now answer a question just raised.

## Local repairs and proof checks

* **Lines 1242–1255 and 1434–1449.** The last sentence at 1248–49 uses \(z\) for a generic argument, just after it meant the witness for \(m\). In the reversal itself \(t\) remains at \(h\). Use “For the new coordinate we shall allow as middles at each profinite word \(v\) the tuples still obtainable at \(v\) after we disable the chosen input.” The proof at 1434–49 has the right witnesses.
* **Lines 1457–1521.** The row argument works. The example at 1468–70 explains why decreasing the comparison level alone would be insufficient. Write \(U_d\) for a row throughout this subsection to avoid reusing the preorder notation \(R_i\). In the induction at 1500–04 I would replace “This rules out both options” with “Thus an infinite continuation is already possible after removal alone.” This states exactly what the erasure step needs.
* **Lines 1563–71 and 1600–24.** The short statement of Corollary 23 breaks across pages 20–21 just before the stronger assertion about one \(p\) for each \(u\). Keep the two assertions together if space permits. Keep the extra-coordinate argument. Applying Theorem 20 repeatedly without projecting would give a tuple in a larger monoid, leaving the stated depth unproved.
* **Lines 2600–2644 and 2656–58.** The path proof correctly uses one common depth for finitely many transitions. The test for neutrality is on the full path language. Individual factors can fail it. Remove the blank line splitting “for every \(u\), the image …” in the proof on page 33.

I found no broken implication requiring a change of mathematics. In particular, the lower rule can start with an idempotent tuple realized at a general \(h\). Lines 1158–69 supply \(h^\omega\) and the extra factor \(v\) with \(vh=h^\omega\), using \(E^2=E\) to retain the desired images. The deletion lemma preserves the tuple at the same profinite word, and the extension theorem keeps each old tuple with the whole new set. The forest proof uses the coarser image of \(v_x\) correctly at 1986–96. At 2102–10 the uniform bound holds at the limit because the product of preimages is closed. The group proof tests neutral witnesses for insertions and returns all reachable first images. These are distinctions to protect.

## Economy compared with clean-7

* **Retain the two finite bounds.** The upper preorder, refinement and projection in A 911–1016 do new work. They let the procedure recognize completion without a depth bound. The second use of \(aa,bb\) shows precisely what is lost by projecting the first image too early. Keep it.
* **Retain level, depth and the depth limit.** The example at 1101–1138 shows which set is unavailable at depth two. The old trees, safe edges and recursive calls in clean-7 1031–1169 can stay out. The rows of A 1457–1478 only count remaining choices in the proof. They need no name beyond “row.” The valuable idea in clean-7 433–448 is that a second reversal has to keep a whole earlier pair. The proposed sentence about Theorem 20 restores that idea.
* **Separate realization from generation.** In clean-7 1174–81 the algorithm seeks exact occurrences in the generated family. In A 1051–64, 1275–84 and 1557–71, realization passes down a preorder. Generation has a stronger requirement on the set itself. Keep “realized,” “obtained,” and the distinction between \(O_n^{(N)}\) and its union \(O_n\). Where “the corresponding tables” first appears at 1453, “the corresponding \(O_d\)” is sufficient.
* **Keep the simpler insertion at an idempotent profinite word.** Compared with clean-7 1565–1615 this makes repeating an old insertion at 1802–28 transparent. Reusing the count of right products for finite approximation at 1895–1947 also removes a second induction from clean-7 1659–1717. These are gains in the proof itself.
* **Keep “neutral” local to Section 7.** It abbreviates agreement with \(\varepsilon\) on \(\mathcal G\) and distinguishes \(Z_n\) from \(O_n\). The path-language invariant at 2550–56 suffices here. The syntactic morphisms and separate theorem on all group images in clean-7 2158–72 and 2260–2295 need not return. At 2477–84 one can shorten the repeated construction to “Start (10) with \(\beta_0=\theta\), and use \(\mathcal P_i\) in the definition of realization. Write \(\delta_t\) for the \(\delta\)-component of \(\pi_0(t)\).” Use the source reference to the tower equation.

I would recheck the overview and the edited local passages in context. The proposed repairs leave the proof order and Algorithm 1 intact.

## Scoped recheck of frozen C

**9.5/10 for the narrative.** I checked the two successive patches against the revised passages of C, SHA-256 prefix `6ca1915458d7`, and followed the changed definitions through their uses. This supplements the complete reading of A. I inspected the rendered pages 1, 6–7, 15–21, 23 and 31–34. The source of Algorithm 1 has the same hash in A and C.

* C 404–426 and 444–458 resolve my first loss of thread. The display tells me what \(z\) supplies, which member of \(F\) matters and why I can still need level \(j\). The paragraph on deletion now leads directly to Theorem 20. The abstract and the inclusion at 1183–1191 make clear how the two increasing parameters lead to the stopping test.
* C 1256–1296, 1341–1395 and 1417–1465 narrow the choices of tuples to those actually needed. The proof can still keep the supplier fixed while disabling the input. The transfer to \(P_n^-\) preserves \(t\) at \(h\), and the new tuple supplying both pieces is at \(z\). This is also what the old insertion at 1828–1841 and the neutral case at 2641–2658 require.
* C 1469–1545 now identifies the allowed intervening rows and gives the implication needed for erasure. The revised example at 1563–1567 shows that two requests can be met by one member. The full statement of Corollary 23 fits on page 20. Its proof on page 21 returns from \(M_{n+1}\) to \(M_n\) at each step, preserving the other coordinates.
* The shorter reminder at 2491–2495 supplies enough notation for the group case. The example of \(a,a^2\) at 2510–2518 explains why the automaton keeps labels for a whole product. The missing transition at 2613–2619 now has the required fixed state and output over all \(N\). The proof on page 33 reads continuously.

Two small wording changes remain advisable. In C 447 write “right products \(EX\) as \(X\) ranges over the subsets of \(M\).” The surrounding \(F\) at 412–415 and 453–457 is a set of pairs. In C 1417–1419 say “In Definition 16 we could choose a separate family for each coordinate.” This keeps the choice fixed across all insertions on that coordinate. On pages 33–34 “All six” begins a sentence split across the break, an optional opportunity to move that sentence with the table. I found no proof issue in the rechecked material.

## Final scoped verification of frozen E

**All C points resolved.** I checked the D and E patches against the frozen source (SHA-256 prefix `99d7229`), compared the extracted text with C and inspected the four changed pages. Page 7 uses \(EX\) with \(X\subseteq M\), leaving \(F\) for the set of pairs. Page 19 fixes the family per coordinate and states what holds at each earlier depth. Page 33 correctly points to the tuple preorder in Section 4.5. “All six maps occur” now sits with its table on page 34. No further narrative changes requested.
