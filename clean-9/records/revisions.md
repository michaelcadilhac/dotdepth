# Revision record

The starting point is [clean-8 I](../../clean-8/main.tex) with its [manifest](../../clean-8/records/current.sha256). Each patch transforms the preceding source. Each manifest records the resulting source, the two renderings and their build inputs. Only the final PDFs are distributed here.

## A · Common witnesses from both sides

[Patch](a.patch) · [Manifest](a.sha256)

Section 3 replaces recursion over earlier insertion choices with one sequence of finite monoids. At a fixed depth the computation simultaneously closes the sets of tuples under multiplication and insertion. It uses no auxiliary data from a previous call. The upper bound uses one compatible preorder per level on a refinement of the input morphism. Agreement of the two finite bounds is the stopping criterion.

Section 4 uses deletion of an insertion input in the proof of eventual completeness. Section 5 uses it a second time to preserve an old tuple at its original witness when adjoining the greatest set. Section 7 addresses the extra comparison and regular path languages needed for group bases. The [scientific record](science.md) details the hypotheses and dependencies.

The mathematical referee, James and Blondin–Pérez reviewed the full proof independently. The referee accepted the proof. The two narrative readings requested local clarifications.

## B · Generation and witnesses

[Patch](b.patch) · [Manifest](b.sha256)

We distinguished the generation of a set by the rules at a profinite word from the semantic inclusion needed for soundness. We explained the return to higher levels after a reversal, the recursive condition on comparisons, and the two different uses of the example with factors of $aba$ and $bab$. The refinement gives $aa$ and $bb$ singleton preimages. Merely distinguishing their images can leave the unwanted pair, as the [precision review](../reviews/blondin-perez.md) shows.

An isolated first-year reader read B from the abstract through the references. The layout review examined both editions.

## C · First uses and reminders

[Patch](c.patch) · [Manifest](c.sha256)

The abstract gives both insertion comparisons explicitly. The introduction distinguishes the inclusion valid for arbitrary sets from the reason for requiring idempotence, and explains why a strict insertion from a set cannot help generate that same set. The proof now recalls the maps and sets where they return after a long absence. We removed an unused aside on syntactic morphisms, retaining the proof about quotients. We kept the first definition of the word rules and the opening comparison of the last example together.

The returning readers identified a new ambiguity about the ambient product monoid. The student also requested shorter distances between some symbols and their explanations.

## D · Ambient monoid and obtainable pairs

[Patch](d.patch) · [Manifest](d.sha256)

The obtainable pairs lie in the product monoid and can form a proper subset. Example 28 explicitly squares the product. The revised text identifies the set of images above the witness at each distant return. Removing the forced break before Section 2 eliminated a nearly empty page.

[James](../reviews/james.md), [Blondin–Pérez](../reviews/blondin-perez.md), the [student](../reviews/student.md), the [mathematical referee](../reviews/referee.md) and the [layout reviewer](../reviews/layout.md) accepted D. The student used the [project scope rule](../harness/STUDENT.md) for the focused checks following the complete reading of B. The scientific check covers the revised argument and local source material. It does not establish priority or independently recheck all imported results.

## E · Final typesetting

[Patch](e.patch) · [Manifest](e.sha256) · [Current files](current.sha256)

A single line break in Lemma 22 keeps the quantifier and the profinite words together. The wording and page boundaries are identical to D. The final editions have 32 and 26 pages. The [example checks](finite-checks.md) cover finite calculations only.
