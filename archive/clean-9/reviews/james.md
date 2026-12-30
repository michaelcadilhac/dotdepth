# James reading of clean-9 A

**Grade B+ (8/10). Revise locally.** I read the complete source (SHA-256 prefix `818613367264`) and the rendered text of all 32 pages of the full PDF (`f4a263c046dc`) in order, independently. The issues below concern the exposition. I found no argument requiring a new construction.

The question arises naturally at lines 102–115. The same existential witnesses work in \(a\) and \(ab\), whereas naming the last position needs only one more block. Lines 133–139 locate the advance beyond three blocks. Example 2 shows why a common witness matters. Example 11 shows what limits can miss, and the proof on pp. 22–24 explains why the bound must hold throughout a closed set. Lemmas 21 and 25 make distinct uses of deletion. The order-three product example motivates path languages in the extension.

1. **First loss of motivation, 394–404 and 418–426, p. 6.** Why does lowering the level at every reversal fail to settle the depth? Try “Each reversal lowers the level of the new comparison, but the tuple still carries the old sets. Obtaining them can again require insertions at higher levels.” Name the induction measure here, “We count enabled inputs at each level, highest level first.”
2. **407–409 and 924–927, pp. 6 and 12.** Distinguishing \(aa\) from \(bb\) alone can leave the spurious pair. Join \(\mu\) with the last-letter morphism. Then \(\alpha(aa)\,R_1\,\alpha(aab)=\alpha(bb)\) by insertion at the end. Say “Giving \(aa\) and \(bb\) singleton preimages and sending all other nonfactors to a new zero excludes the pair (Example 12).” Justify the product by “If \(xwy\) is a scattered subword of \(aba\) or \(bab\), so is \(w\).”
3. **1002–1014 and 1039–1042, pp. 13–14.** Equation (9) asks for generation in \(P(h)\). Realization gives a weaker fact. Introduce (9) as the comparison in Definition 4. After realization add “At level \(j\), soundness only needs \(E\subseteq D(h)\). Each member must have a witness above the same \(h\).”
4. **1339–1366, p. 17.** Motivate the recursion in (14). “For a level-three insertion we add a level-two set containing the input tuple. Building that set uses tuples from the input family as middles, so we must detect level-one comparisons for that family.”
5. **1915–1947, p. 24.** Unions preserve the singleton tests. Ask “Taking subsets of the union would give the same singleton tests. What would it get wrong about \(\mathcal T\)?” To show the computation directly start with “At depth one, the level-one rule lets us insert \(a\) and \(b\) separately at \(1_{M_1}=(1,\{1\})\).”

On p. 6 the four question headings at 390, 406, 418 and 428 end in “?.” Use `\mypar[]` as at 380.

## Focused recheck of C

**A− (9/10), two wording corrections.** I checked the A–C changes in context in the source (SHA-256 prefix `25eb212ac089`) and the rendered PDF (`b49848483e70`). All five A concerns are addressed. The overview explains why depth can grow despite the decreasing level. Sections 3 and 4 distinguish realization from generation and motivate (14). The extension preserves the distinction between reachability and neutral witnesses.

At 399–402 (p. 6), write “These pairs lie in the monoid \(M\times 2^M\).” Saying they “form” that monoid assigns every pair a witness, contrary to Example 2. At 1950–1954 (p. 25), write “Multiplying the resulting pairs and squaring the product gives first image \(1\) and set …” The first product has only four images. The displayed square and the two sets obtained from it are correct. Neither correction changes the proof.

## Focused recheck of D

**A (9.5/10). Accept.** I checked the C–D changes in the source (SHA-256 prefix `112c907fd7b3`) and rendered PDF (`d3faf62662dc`). Page 6 now identifies \(M\times 2^M\) as the ambient monoid. Example 28 on p. 24 explicitly squares the four-element product to obtain all eight images. Page 8 continues directly from the introduction into the preliminaries. Both C concerns are resolved, and I found no new issue in the changed passages.
