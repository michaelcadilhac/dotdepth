# Complete proof v27 · two uses of Example 3.8

[Frozen source](../../versions/v27/complete.tex) · [PDF](../../versions/v27/complete.pdf) · [v26 archive](../../versions/v26/) · [Previous checks](build-v26.md)

## Scientific check

In [Example 3.8, p. 10](../../versions/v27/complete.tex#L956-L973), the singleton test forces \(z=w\) whenever \(w\in A^*\) and \(w\le_1 z\). Lemma 2.3 then makes both entries of a tuple at \(w\) equal to \(\mu(w)\). The entries of \(t\) differ. Its preimage contains \(h=a^\omega\) by the merge but no finite word. A nonempty recognizable set is open and therefore meets dense \(A^*\). Every recognizable answer in Lemma 3.5 must strictly enlarge this preimage. The particular choice in §3.4 contains \(a\), with \(ah\) supplying the required power.

In [§4.3, p. 11](../../versions/v27/complete.tex#L1124-L1139), the leaf gives \(D_S(z)=\{\mu(z)\}\). Consequently \(R(a^{\ell!})=\{\{a\}\}\) for every \(\ell\ge1\), while the comparison \(a^\omega\le_1 a^\omega b a^\omega\) puts \(\{a,b\}\) in \(R(a^\omega)\). This is the limit phenomenon verified in the [v25 scientific record](../../science/complete-v25.md). The text now uses it to motivate working in a finite quotient before (3).

## Scope and result

The continuing scientist verified the deductions before editing and checked the source diff and rendered additions afterwards. The returning student checked the two explanations, their next uses and the reflow under the rule for local changes. Both accepted these additions. No objection remains. No broader review was repeated.

The sole writer changed the example, added its label and revised the motivation in §4.3. The proof order and all 30 theorem, lemma, corollary, proposition and definition blocks are unchanged. The source grew by 80 whitespace-separated fields, 46 in §3 and 34 in §4. The PDF remains 17 pages in the v26 format. The first nine page images match v26. Inspection of pp. 10–17 confirmed the new passages, the split diagram with its equations on p. 11 and the later page breaks.

The latexmk build resolves all 48 labels and 140 cross-reference uses, including the new reference to Example 3.8, and all 12 citations to 11 entries. The PDF syntax and internal link checks passed. The source SHA-256 is 772cf16de25f2b18356e06632035c6c6a32589133fca044af55c045792b50a0f and the PDF SHA-256 is 3d383f3dc756d617221d79b253854436f49ff721e59dfc99df5ee1e14bcf8e12.
