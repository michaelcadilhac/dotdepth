# James • Revision A

I read the complete expanded papers in build/a, including the proofs and examples, reading identical material once. Line numbers below refer to those files. I used src/main.tex for voice and clean-10/bib.bib for local context. These are grades for the argument as presented to a first-year TCS doctoral student. I did no typesetting review.

## What the reader knows early

At lines 106–117 the reader can already answer the opening question. The positions in \(a\) still work in \(ab\), and the last-position test separates the languages with two blocks. The change from three blocks in Place's result to an input number of blocks at 135–141 is now meaningful. Keep the same order. The unary example explains passing to limits and \(aa,bb\) explain keeping the first witness fixed. Neither example can do the other's job.

## Counter • 8.5/10

**First loss of the thread, 423–433.** I expected the counters to count right products. In §3.3 they count distinct sets \(E\) on one coordinate across depths. The first count proves that one such set can be disabled. The second bounds the possible choices when the search returns to this coordinate. I would replace the end of this paragraph after “decreases it” with

> Thus, with the possible middle values fixed, we can obtain the input pair at the same \(h\) without inserting from \(E\). This rules out one input if we have to construct that pair again. Our stopping test counts the distinct input sets for which some insertion is still missing.

**Example 14, 1105–1120.** The conditional about \(N\geq3\) sounds like a continuation of this particular computation. In the cyclic group that continuation is impossible. At depth three, replacing the letter by its powers in Example 12 gives the unit enlarged to \(\{1,m\}\) on \((0,3)\) for every \(m\ne1\). Multiplying an available idempotent tuple by this result changes just \(E\) there to \(E\cup E\{m\}E\), since multiplication is commutative and \(E^2=E\). Thus \(U_1(0,3)\) is empty. Give this endpoint here and show the return to the saved row in Example 22, where it happens. This is a problem with the illustration. The two-step argument for \(N=2\) is sound.

**After 1440.** The proof of Theorem 3 now ends two subsections before the promised proof of Theorem 20. Keep the level-one check and the cost estimate in their current order. A short reminder would help. “We prove Theorem 20 in §5. First we ask how many unnecessary choices the stopping test can make.” The cost estimate correctly concerns explicit tables at a given depth.

## Upper/lower • 9/10

**First loss of the thread, 420–425.** The rule puts one image below another. I still need to know how this eliminates a *pair* with a whole set on the right. After the rule, add “We keep \((s,E)\) if some refined image projecting to \(s\) has above it a representative of every image in \(E\).” This is the order of operations illustrated at 919–937. It also explains why distinguishing \(aa\) from \(bb\) matters before the full calculation.

At 1348–1356 the level-two and level-three instances explain the otherwise surprising quantification over upper families. Keep them. The finite preorder proof and the proof by decreasing numbers of enabled inputs have distinct jobs, and equality of the two finite answers is an intelligible stopping test.

## Both papers

* At 69–70 the abstract can omit “We multiply such tuples and take their limits coordinatewise.” The operation used later in the abstract is multiplication of finite pairs. Keep the eventual-membership sentence, which explains what it means for a profinite word to witness failure.
* At counter 942–944 and upper/lower 1056–1058, call \(m\) the middle of the insertion when writing its output. In §4.2, just before 1297, motivate the extra family with “To justify an insertion we need \(m\) together with a set containing \(t\). If one family gives \(m\) at \(z\) and another gives \(t\) at some \(h\) above \(z\), can we obtain \(m\) together with every such \(t\)?” This identifies the jobs of \(P,S\) before the indices change.
* The limit argument pays off the unary example. A single bound valid throughout a closed product of preimages covers new values at the limit, and the enlargement agrees with the original family at the selected point. I would keep the parity example for why the product of preimages matters. The sentence search closes the original question. In the extension the order-three example explains why neutrality of factors alone cannot replace path labels.

The expanded upper/lower A agrees with clean-9/main.tex apart from dropping two conditional lines around the group announcement. I found no loss there. The counter paper gives up the separate calculation excluding \((0,\{aba,bab\})\) by refinement. Its final calculation with two separate sets still explains the common-witness requirement. The new explanatory burden is the distinction between the two counts and the return to a saved row. I found no gap in the main implication from a missing pair to a sequence of \(N\) choices.

# James • Revision C

I checked both changes from A to frozen build/c in context and followed the affected passages to their next uses. This updates the full A reading. Line numbers below refer to the expanded C sources. Typesetting was outside the scope of this review.

## Counter • 9.5/10 • Accept

The first difficulty is resolved. Lines 429–443 use right products to justify disabling an input, then say which input sets the algorithm counts. The same distinction holds in the definition at 1072–1079, the decrement at 1436–1445 and the conclusion. Example 14 now ends correctly. At depth three, multiplying the enlarged unit on both sides by \(t\) preserves its other coordinates and gives exactly \(E\cup E\{g^r\}E\) on \((0,3)\). Example 22 shows a genuine return to \(S_1\) with \(d\) choices left on that coordinate. The order now explains why checking level one can save so much work. The cost claim concerns a single test on the explicit tables. The reminder at 1475 leads back to Theorem 20 in §5. In §7 the stronger requirement on transitions explains how an insertion can follow any prefix. No outstanding narrative issue.

## Upper/lower • 9.5/10 • Accept

Lines 429–430 give the pair test before asking the reader to follow the calculation at 930–947. The three refined images projecting to the old zero yield three separate sets of upper images after projection. This makes clear why no single one accounts for both \(aba\) and \(bab\). Lines 1011–1013 explain how a single refinement can exclude all false pairs. The lower bound still needs its own proof of eventual coverage, and the text makes that obligation explicit at 1178–1180. Lines 1398–1399 place the choice of \(q\) inside each comparison, as used at 1444–1447 and in the group extension. No outstanding narrative issue.

In both papers §4.2 now asks the question about \(m\) and \(t\) before introducing \(P\) and \(S\). The theorem answers the stronger question about *all* the upper tuples. One optional wording change in both abstracts would reserve \(m\) for the middle of an insertion by writing “for each \(r\in E\), a profinite word of image \(r\)” in the definition of a witness.

**Revision D.** Both abstracts now use \(r\in E\) in the witness definition and \(m\) for the subsequent insertion, resolving the last wording point without changing either verdict.
