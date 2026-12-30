# James reading of draft a

I read all of `build/a/main.tex` (SHA-256 prefix `2ea50c22`), all 35 pages of the corresponding PDF and the local bibliography. The opening question about the last letter gives the reader a reason to care about the number of blocks. The first real difficulty is in §1.4, when the argument moves to a finite morphism. The suggestions below concern the exposition. I found no failure of the main implications.

## What the computation gives

**Pages 6–7, §1.4, lines 401–449.** “How to compute the common witnesses” promises the words themselves. The procedure computes which pairs \((s,F)\) have witnesses. I would use “Which sets of images occur?” and change the second run-in heading to “Recursion on the rounds.”

The sentence about \(\lambda\) distinguishing \(aa\) and \(bb\) leads straight to a union “at \(0\).” At that point the reader has two distinct images in mind. Use “At each image we keep a family of sets. For \(\lambda=\mu\) in Example 2, taking the union at \(0\) could put \(aba\) and \(bab\) together.” The finite calculation in Example 13 justifies this precise choice.

The overview tells us how a cover gives a bound on \(D(u)\) and promises to use the covers for \(B_m\). The step connecting those two tasks first appears on page 28. Replace the end of the overview with “Once the projected pairs give exactly \(\mathcal T\), we form \(B_m\) by taking the union of the covering languages that miss \(\mu^{-1}(m)\). In §8 we prove (3) and translate the separator into a sentence.” The reason this works is short enough to include if desired. “If \((s,F)\) is absent, every bound obtained over \(s\) must omit some \(m\in F\).”

## Following the examples

**Page 16, Example 18, lines 1193–1195.** “By closedness” leaves the reader to find the approximating inequalities. Use “Only \(A^*\) in \(\Pi_1[<]\) contains \(h\), so \(h\leq_{\Pi_1[<]}a^k\) for \(0\leq k\leq3\).” The example has already identified the other languages as finite initial intervals.

**Pages 28–29, Example 35, lines 2184–2212.** The two choices “made there” appear after Theorem 3, outside Example 2. They return after 23 pages. Also, this is a direct choice of languages satisfying (3). The exhaustive list in Lemma 14 can give larger languages. For instance, a product requiring three \(a\)'s misses \(aba\), but \(aaa\) fails the two-\(b\) test. I would begin “For Example 2 we can choose the languages directly. As in §1.2, let \(B_{aba}\) require at least two \(b\)'s and \(B_{bab}\) at least two \(a\)'s. Take \(B_0=\emptyset\) …”

In the case \(\mu(w)=0\), make the witness switch visible by replacing the lines about which images “can remain” with “If \(aa\) is a scattered subword of \(w\), then \(\{m\mid w\notin B_m\}\subseteq\{0,aba\}\), with common first witness \(aa\). For \(bb\) the bound is \(\{0,bab\}\), with witness \(bb\).” This includes words containing both repetitions. The final separator calculation checks out. Exactly the words with a repeated letter survive the intersection, and \(aa\) and \(bb\) force the two extra words.

## Two transitions to the extension

**Page 27, §7.3, lines 2085–2112.** After the termination proof, the natural next question is how Theorem 29 computes \(\mathcal T\). The intervening lemma about a prescribed regular language is used only to keep \(\delta\) in §9.4. I would move it there, immediately before adjoining the two coordinates. This also keeps the short edition focused.

**Page 29, Remark 36, lines 2223–2236, and page 34, lines 2648–2658.** Give the alternative procedure a reason before asking the reader to follow it. “If we have no enumeration of the factor languages, we can still construct automata for the \(B_m\).” The group extension needs this precise observation. At the last application, restore the bound by writing “Take \(b=b(2^M)\) and the ordinary rounds for \(\mu\) at level \(j\) with the classes \(\mathcal P_j,\mathcal V_j\) of Lemma 39.”

## Rendering

Page 8 opens with “put” alone before \(q(w)\). Shorten the preceding line to “For the resulting family \(\mathcal L\), put” and check the new break. The proof of Proposition 28 and the displayed list of copied rounds in Example 32 read well in the PDF. The late return to a single prenex sentence in Proposition 37 and the reduction in Remark 38 preserve the distinction between \(A^+\) and \(A^*\).

## Targeted check of draft c

I checked the revised source (SHA-256 prefix `4e2886ad`) and PDF pages 5–8, 16, 27–29 and 34 against the issues above. No narrative objection remains. Section 1.4 now states the output accurately and connects the cover to \(B_m\). Examples 18 and 35 supply the missing comparisons and witnesses. The application to first witnesses in a prescribed regular language justifies keeping Lemma 34 in §7.3. Remark 36 now explains the alternative construction, and the group proof recalls the round bound. The page 8 break is fixed. On page 5, “For this pair of images take” leaves “take” alone before the display. “Take” after the preceding sentence would suffice.
