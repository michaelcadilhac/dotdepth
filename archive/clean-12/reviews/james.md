# James · clean-12 A

**Verdict — minor revision.** I read the complete frozen manuscript in order, including the proofs, Algorithm 1, examples and references, in `build/a/main.tex` (SHA-256 `b814a235ae1555cbf2c4cc719dace5ccceeb90b276e63dac2f6f2c8402ef218d`) and `build/a/main.txt`. I used the brief, CHARLES.md, the writer and narrative review instructions, the bibliography and the introduction of `src/main.tex`. This is a reading of the argument. I did not consult external sources or other reviews.

## The first place I lost the thread

On p. 3, lines 110–123, the sentence about the same tuple of positions in \(a\) and \(ab\) already tells me why the number of blocks matters. The last-letter formula shows exactly what another block buys. Place's result for three blocks and Theorem 1 then make the question with \(j\) as input natural. The example comes back as a marked product, as in the authors' writing sample. Keep that order.

The first difficulty is on p. 6, §1.3, lines 404–418. After “insert \(m\) into \(E\) obtained at \(h\)” I expect a test involving that \(h\). The proposed test asks only that \((s,E)\in F\) in the tuple \((m,F)\). How do I know that the word above \(z\) is the same \(h\), or even idempotent? The issue is explained correctly in §3.2 and Lemma 16. It matters here because Example 2 has just shown how much can be lost by passing to the image.

Start the paragraph with “Suppose we want the result of inserting \(m\) into an idempotent pair \((s,E)\). In Definition 4 we would seek an idempotent \(h\) of image \(s\) with \(E\in P(h)\) and a \(z\) of image \(m\) with …” Delete the later “Write \(s=\hat\mu(h)\).” After the display and the explanation of \(F\), add “The comparison and the set \(E\) must have the same witness \(h\). This witness need not itself be idempotent in the finite test. Lemma 16 realizes the result at \(h^\omega\).” This is a clarification of the change in witnesses. It requires no change to the algorithm.

## Later dependencies and economy

- **§4.4, p. 19, lines 1418–1425.** “By insertion” asks for more than membership in \(O_d\), even for outputs available by multiplication. The reason emerges in §7.5. Give it at the definition in one sentence. “In §7 a successful insertion gives an \(\varepsilon\)-transition, whereas a product may require reading letters.” This also makes clear why the stronger induction is worth retaining.
- **§4.3, p. 18, lines 1352–1363.** The notation \(E2^H\) changes from multiplying two subsets of \(H\) to multiplying a set by a family. Write “Put \(E2^H=\{EF\mid F\subseteq H\}\) and \(c(E)=|E2^H|\).” The permutation argument is then easy to read. Keep the distinction between coordinatewise inclusion in Theorem 19 and recursive \(\sqsubseteq\) in Corollary 20. The example of an empty set nested in a tuple explains why both are useful.
- **§5, pp. 20–25.** Theorem 18 makes the timing of the long proof work. I know precisely why I need the whole new set while retaining one prescribed old tuple at \(z\) from §4.4. The approximation agrees at \(u_0\), the representative \(v_x\) need only agree on the coarser image, and the bound holds on a product of preimages. The odd-length example is worth its two lines. These distinctions also explain why this proof supplies no effective stopping depth.

The text ends on p. 31, with references through p. 32. I would save space in two places before cutting any proof step or worked calculation.

1. **§1.2, p. 5, lines 327–339.** Keep the failed replacement of \(a\) by \(\varepsilon\). Give only the idea of Lemma 10 here. “An element is idempotent if it equals its square. Suppose \(h\) is idempotent and belongs to a marked product. In a finite monoid recognizing the product, a word representing \(h\) may be repeated arbitrarily often without changing its image. In a sufficiently long power some interior copy carries no mark. Replacing that copy need only preserve membership in a quotient of one factor language, which is where we use \(h\leq_{\mathcal V}z\) (Lemma 10).” Keep the choice of recognizing morphism, the exponent \(k+3\) and the empty copy in the proof on p. 11.
2. **§6.1, pp. 25–26, lines 1972–1979.** The computation of the two sets is useful. The exclusion argument is already in Example 13 and Lemma 14. After computing \(\{0,bab\}\), one can finish with “By Example 13 and Lemma 14 every set occurring with first image \(0\) lies in one of these two sets. Taking their subsets separately therefore gives exactly the required pairs, excluding \((0,\{aba,bab\})\).”

The level-three cyclic calculation on p. 14 earns its space because it shows why depth two can fail. The order-three example on p. 29 explains the need for paths, and Example 42 tests the extra forward comparison. Keep all three. Page 15 has noticeably stretched spacing before Algorithm 1. Check that break again after editing.

## Focused check of clean-12 C

**Verdict — accept the revised passages.** I checked both recorded patches against the frozen C source (SHA-256 `85851e41f7f253748ec5cc6699a74a873a41ab2c916affcaff054d6df653641b`), their surrounding arguments and the affected PDF pages. This check supplements the complete reading of A.

- **§§1–3, pp. 1, 3, 5–7, 11, 13 and 15–16.** The abstract now introduces profinite words by their purpose. The shorter insertion argument keeps the finite representatives. The first difficulty in A is resolved at lines 399–416. The goal in Definition 4 and the evidence provided by \(F\) are both clear. Lemma 16 does indeed realize the output at the limit of the witness's factorial powers. The explanation of a missing output on p. 7 agrees with §4.4. Lemma 14 now specifies the simultaneous choices. The remaining inclusion to prove appears before Algorithm 1.
- **§4, pp. 16–20.** The proof of Theorem 5 restricts the morphism to its image and chooses one level and one coordinate. Theorem 19 and the discussion that follows distinguish multiplication, the unit and continuity. In the new example \(p_2(\varepsilon)_{1,1}=\{(1,\{1\})\}\). The realizable singleton \(\{(1,\emptyset)\}\) fails ordinary inclusion but passes the recursive comparison. This makes Corollary 20 natural. The right products in Lemma 21 now have an explicit domain, and the reason to require an output by insertion appears before the induction. The promised transition is used in §§7.4–7.5.
- **§§5–7, pp. 23, 25–28.** Lemma 31 now identifies exactly which witnesses a finite image may conflate. Example 33 reuses the refined upper bound while keeping the lower calculation. The new wording for the lattice in §7.1 gives both generators needed for Lemma 36 without an extra symbol.

Page 15 now has normal spacing with room left before the intact algorithm on p. 16. Definition 17 breaks after “If any are” on p. 16 and resumes on p. 17. Keeping those two opening lines with the rules would be a minor layout improvement if convenient. No unresolved issue with the argument's exposition remains in this scope.

## Focused check of clean-12 E

**Verdict — acceptance stands.** I checked the D and E patches in the frozen E source (SHA-256 `d01e09eae7877f55a1644fa3c2c1574709857ad69271c0c8fbc663721caeffba`) and inspected the affected PDF pages. Definition 17 now begins and ends on p. 17, after the algorithm and its notation on p. 16. Theorem 18 specifies which old components must be retained. On p. 20 the proof of Corollary 26 puts the greatest tuple \(p_n(u)\) in \(O_n\). The proof of Theorem 3 then uses its depth-one coordinate \(D(u)\) to obtain every requested subset at the same first witness, explaining why the bounds meet. Pages 29–31 preserve this reasoning for group languages and explain why all reachable tuples contribute to the lower bound. No issue remains in the revised passages.

**F (c7952c55) — both page-turn fixes accepted.** Page 28 names the inequality in Lemma 36, and page 29 keeps the insertion test and both cases together.
