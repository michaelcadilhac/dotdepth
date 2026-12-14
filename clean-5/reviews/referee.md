# Independent referee report

## Revision B

I read the complete source (SHA-256 prefix fdf8a3de) and inspected all 31 pages of the PDF (8ededeca), including the examples and bibliography, before consulting any revision history.

**Verdict. Request local corrections.** I found no gap in the separation algorithm or its extension to group languages. Three statements need a more precise scope.

1. Page 7, end of §1.3, lines 500–504. “A regular language in the base” may restrict the second input to the base. For a Boolean base this would reduce the test to whether the input contains ε. The oracle in §8.2 takes any regular language B and asks whether a language in the base contains ε and misses B. State this here.
2. Page 8, §2.1, lines 519–529. “Factors through every such μ” requires restricting μ to its image. The preceding optional restriction leaves a literal counterexample. For the language of even lengths over {a}, μ(a) = 2 in ℤ/4 recognizes the language, but every homomorphism ℤ/4 → ℤ/2 kills 2. The syntactic morphism sends a to 1 in ℤ/2. Specify the image or require surjectivity. The later group argument already uses the image.
3. Page 17, §4.3, line 1306. State the forest theorem for a “nonempty finite sequence”. Finiteness of the monoid alone does not bound the length of a sequence. Both applications use finite sequences.

**Proof checks.** In §§2–3 the recognizability of products is used on the free profinite monoid, where compactness and density identify products of closures with closures of regular concatenations. The closed graph convention supplies the compact projections in Lemma 12 and Definition 14. In Lemmas 17–19, strict insertion properly shrinks the principal right ideal and multiplication cannot increase its cardinality. This justifies choosing the refinement separately for each set coordinate. The two closed conditions yield one idempotent witness in the coarser fiber. No effective construction of these refinements is needed.

In Theorem 16, the representative needs only the common coarser image. The proof handles adjacent intervals separately, and choosing the rightmost matching interval removes its short product from the suffix. This gives a uniform bound before passing to limits. Lemma 20 uses recognizable products to lift each cut, including cuts in limits of products. Lemmas 21–23 and Proposition 24 supply the full supports on the compact generators and preserve the soundness needed in Lemma 26. The safety induction in Lemma 29 allows unchanged higher indices inside the second argument. I also checked the empty-word cases in §7 and both directions of the group comparison and automaton invariant in §8.

**Sources and rendering.** The local Pin survey confirms Theorem 4.1(3) cited on page 25. Its reference [4] records Almeida 54, supplement, where this bibliography [1] gives 54.1. Omit the uncertain issue number. Its pagination for Pin–Weil also differs from [7], with no primary local source establishing a correction. I did not consult the web or arXiv, or independently verify every bibliographic locator. I found no broken mathematical display or unresolved cross-reference.

## Local recheck of D and E

I checked the C, D and bibliography patches against D (8de452fb, PDF 23f3ddeb), the affected passages and their rendered pages. D resolves items 1 and 3 on pages 7 and 17 and removes the disputed issue number on page 31. The revised overview correctly distinguishes the single product containing the required images from the higher power used in Lemma 15. The closed relation and compact generator hypotheses now precede their uses. Item 2 was still open in D.

**Approve E following local recheck.** The patch matches the sole source change from D to E (9635dcdf, PDF 30ede69d). I inspected both changed pages, 7–8. Section 2.1 now characterizes syntactic equality in both directions and factors through the morphism restricted to its image, as required in §8.2. This resolves item 2. I have no outstanding mathematical or exposition objection. The external reference checks retain the limits described above.

**Approve the local change in F** (276295fa, PDF 68a13a63). I checked the sole patch and rendered page 13. Definition 14 now explicitly recalls that W is the polynomial closure of a quotienting lattice V. This supplies the hypothesis for Lemma 9 in the soundness argument and leaves the insertion test (10) unchanged.
