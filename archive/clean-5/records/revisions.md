# Manuscript revisions

The starting point is [clean-4 J](../../clean-4/main.tex). Its [checksums](../../clean-4/records/current.sha256) were verified before work started. Rebuilding the original source in the new directory produced identical extracted full text. Each patch applies to the preceding source. In a scratch directory containing the starting main.tex, apply patches in order with `patch -p1` and check the source digest in the matching manifest. The two PDF digests identify the actual review copies.

## A · [changes](a.patch) · [manifest](a.sha256)

The [proposal](../../clean-4/records/recognizable-submonoids.md) and [scientific record](science.md) give the arguments. The preliminaries use sequences, finite images and recognizable sets. Membership in such a set eventually agrees with membership of the limit. This handles both the passage to finite factorizations and the return to the required cut after closed generation. The separate stabilization and approximation statements keep the same insertion coordinate, relation and lattice fixed. The second application of refinement handles generators and idempotents together. The forest argument uses bounded products of preimages, including the case where there is no intervening factor. The extension uses the closure of each regular language.

The change to the proof introduces two additional numbered statements, the finite refinement lemma and the approximation lemma, and a numbered display giving the uniform bound on a product. Earlier results are retained. The recursive construction, the logical correspondence and the assumptions on the base are unchanged.

## B · [changes](b.patch) · [manifest](b.sha256)

[James](../reviews/james.md) asked where the forest argument becomes necessary. The overview now obtains the full support at every finite word before asking about limits. It distinguishes the morphism determining the enlarged families from the finer morphism used for idempotents. Section 3.2 instantiates both inclusions in (8) on the first recursive question. Section 4 explains how Theorem 16 supplies one of these inclusions from the generators. The [scientist](science.md) supplied a two-element example in which giving every word all the values occurring at the same finite image destroys stability. Section 4.2 uses it to introduce refinement. The odd-length example explains why the proof keeps products of preimages. The paper now ends by stating exactly which common witnesses are computed. Dropping an inherited forced page break keeps the last example together without stranding the preceding proof.

## C · [changes](c.patch) · [manifest](c.sha256)

[Blondin–Pérez](../reviews/blondin-perez.md) distinguished generating a value after a successful comparison from testing whether a prescribed insertion is the only way the value can arise. The abstract now describes the generating procedure. In the full edition, the result on group bases specifies that the second input can be any regular language. The separator must belong to the base. The statement of Simon's theorem explicitly quantifies over finite sequences. A relation has values in a finite monoid, with profinite words as its first argument.

## D · [changes](d.patch) · [bibliography](bibliography.patch) · [manifest](d.sha256)

The overview now gives the direct reason a single product suffices at the empty word. Each factor contains the unit and its own inserted image. For arbitrary middle values the exact identity in Lemma 15 still uses a sufficiently high power. Section 4 specifies compactness and the unit requirement as soon as it discusses the generators. The [referee](../reviews/referee.md) found a discrepancy with the [local survey](../../../doc/pin-45-years-dotdepth.pdf) in the issue number of Almeida's 1999 paper. Starting with D, the bibliography gives the volume and pages without the disputed issue. No other bibliographic field was changed. James and Blondin–Pérez reviewed the transitions and precision edits on D.

## E · [changes](e.patch) · [manifest](e.sha256)

The referee pointed out that the factorization of a syntactic morphism through a recognizing morphism takes place on the latter's image. A morphism sending a letter to 2 modulo 4 recognizes the even-length unary language. The syntactic map to the group modulo 2 does not extend from the image of this morphism to its entire codomain. The statement now makes the restriction explicit. The only pages affected were 7 and 8 in each edition. The referee reviewed both.

The [scientist](science.md#f8-integrated-check-on-e), [referee](../reviews/referee.md), [James](../reviews/james.md) and [Blondin–Pérez](../reviews/blondin-perez.md) accepted the relevant text in E following their earlier readings. The [layout check](../reviews/knuth.md) covered both PDFs, including all 39 distinct page images. The two optional spacing suggestions were left as printed. The sources were reconstructed in a separate build directory using A through E and the bibliography patch. Both resulting PDFs gave the same extracted text as the review copies. Page images and intermediate TeX files under build/ are local review aids.

The [finite checks](check-examples.py) verified 12,432 instances of simultaneous insertion in four monoids. They also check the failure of stability in the two-element example. In the eight-element example 95 generated pairs give exactly the 430 pairs computed independently using scattered subwords. These checks exercise finite examples. The [proof record](science.md) gives the proofs and the limits of the local reference checks.

## F · [changes](f.patch) · [manifest](f.sha256)

The [fresh reader of E](../reviews/student-e.md) had to look back from (10) to recover the lattice used in the comparison. Definition 14 now recalls $\mathcal W=\operatorname{Pol}(\mathcal V)$ and the hypothesis that $\mathcal V$ is a quotienting lattice. The [scientist](science.md#f9-reminder-in-f), [referee](../reviews/referee.md), [James](../reviews/james.md) and [Blondin–Pérez](../reviews/blondin-perez.md) approved the edit. Only page 13 changed in either rendering. Replaying the patches through F reproduced the source byte for byte and the full extracted text of both PDFs.

The [layout reviewer](../reviews/knuth.md) checked the changed page in both editions. A [new student reader](../reviews/student-f.md) read all 31 pages of the full edition in isolation, checked examples, transitions and returns of notation, and accepted F for the intended audience.

## G · [changes](g.patch) · [manifest](g.sha256)

The [terminology comparison](terminology.md) records the choices and their mathematical consequences. The [student panelist](../reviews/alternatives.md) compared three formulations of the question at a word. The two [proof](elementary.md) [searches](science.md#f10-greatest-sets-marked-cuts-and-unchanged-insertions) independently obtained the marked case of Lemma 8 and the direct calculation at a letter. The change from Definition 13 to Lemma 13 makes the greatest member and its use in the recursion explicit. Equation (11) states the separate bound. It replaces the old comparison at the empty word in the equation count. The later equation numbers remain those of F.

## H · [changes](h.patch) · [manifest](h.sha256)

The [James reading](../reviews/james-terms.md) and [joint Blondin–Pérez reading](../reviews/blondin-perez-terms.md) compared each group of changes to F. Section 1 now gives the purpose of the finite cover before introducing the finer morphism. Section 2 states why a finite image determines membership eventually. Lemma 13 spells out both implications and excludes stray first coordinates. The proof of Lemma 20 explains which factors converge. Proposition 24 explicitly takes the requested level, Lemma 26 recalls closedness, and the automaton in Theorem 36 takes only idempotent old values for insertion. Both graders found no remaining substantive regression. The [scientist](science.md#f12-final-scientific-check-on-h) checked the changes and their dependencies.

## I · [changes](i.patch) · [manifest](i.sha256)

The last line of the paragraph about finite words now fits on page 9. Ordinary brackets in (8) keep the scope of the existential quantifier intact in extracted PDF text. Only pages 9–13 changed in either edition. The scientist and both narrative readers rechecked these edits. Replaying the patches through I reproduced the source byte for byte. A separate build reproduced the extracted text of both editions. The full edition has 31 pages and 37 numbered statements. The shorter edition has 27 pages and 32 numbered statements.

## J · [changes](j.patch) · [manifest](j.sha256)

The [fresh reader of I](../reviews/student-i.md) found five places where the goal or notation was too far from its last use. The [comparative reader](../reviews/alternatives.md) independently identified the second.

| Page in I | Repair |
| --- | --- |
| 17 | On returning to Theorem 16, recall the generators, the closed submonoid they generate and the set sought at the prescribed word. |
| 21 | State the first coordinate and the greatest second coordinate in Lemma 23 before referring back to (8). |
| 23 | In Lemma 26 take a convergent subsequence to exhibit the desired factorization of the idempotent power. This removes the only use of the exponent $\omega-1$. |
| 25 | At output, identify the sets obtained after the stated number of rounds and their greatest member in terms of images above the word. |
| 30 | Express the contradiction directly as the existence of a word above $h$ with image $000$. |

The forest induction now gives the explicit bound on the number of preimages and explains why the bound holds at the limit. Section 6 states the two independent membership questions at level one inline. The [scientific record](science.md), [James](../reviews/james-terms.md) and [Blondin–Pérez](../reviews/blondin-perez-terms.md) cover each repair and the two shorter transitions. Replaying the patches through J reproduced the source and the extracted text of both editions.

The [independent referee](../reviews/referee-terms.md) assessed the complete argument in I before comparing the changes with F, then checked J. The [layout review](../reviews/knuth-terms.md) covered both editions and all changed pages.

## K and L · [K changes](k.patch) · [K manifest](k.sha256) · [L changes](l.patch) · [L manifest](l.sha256)

The [fresh reader of J](../reviews/student-j.md) asked for a reminder of the insertion in (6) when applying (8) and suggested giving the domain of the profinite word explicitly in Lemma 13. K recalls the value to insert, the idempotent set and the idempotent image. L makes the two domains explicit. Both edits fit on page 13. All other pages in both editions rendered identically to J. The [scientist](science.md#f16-page-13-in-k-and-l), referee and both narrative readers checked these two edits and approved them. The source was also reconstructed from the patches through L. A separate build reproduced the extracted text of both editions.

## M · [changes](m.patch) · [manifest](m.sha256)

The [reader of L](../reviews/student-l.md) identified the following places where the meaning of an operation or the scope of a hypothesis could be recovered only by looking back.

* **Page 14.** Define a round using the closed submonoid generated by the previous pairs and all insertions. Stability is exactly equality of the set of generators with the old relation. This does not assume closure under products for an arbitrary input relation.
* **Page 18.** Name the simultaneous insertion of the set of values above the idempotent representative where the proof uses Lemma 15.
* **Page 21.** Recall what the generator pairs generate. In the proof of Theorem 5, identify the greatest member directly by Lemma 23, specializing to the images above the word. It remains to identify the bounded family with the least family.
* **Pages 28–29.** Require the image under $\delta$ in every starting morphism in the given instructions, including those of second arguments. Read that image from the value, outside all sets. In the automaton explicitly identify the new multiplier as the enlarged value.

Only the pages above changed in the full edition. The first three also changed in the shorter edition. See the [scientific verdict](science.md#f17-scientific-verdict-on-m). Applying the last patch to the reconstructed L source and rebuilding gave the same source and extracted text for both final editions.

## N · [changes](n.patch) · [manifest](n.sha256)

The [reader of M](../reviews/student-m.md) found that asking for a finite cover on page 6 had no purpose until the next sentence supplied the uniform bound. The overview now asks for both together. It explains immediately why a set containing infinitely many terms of a sequence tending to the prescribed word will suffice. This motivates the second morphism before introducing it. Only pages 6–7 changed in either edition. The [scientist](science.md#f18-scientific-verdict-on-n), [referee](../reviews/referee-terms.md), [James](../reviews/james-terms.md) and [Blondin–Pérez](../reviews/blondin-perez-terms.md) approved this change. The resulting source and the extracted text of both PDFs were reproduced independently.

## O · [changes](o.patch) · [manifest](o.sha256)

The [reader of M](../reviews/student-m.md) also noted that the hypotheses for the group extension appeared to govern the open question on the final page. The full edition now limits those hypotheses to Section 8 and asks the question for an arbitrary quotienting lattice in Section 9. Only pages 28 and 31 changed. The shorter PDF matches N byte for byte. The [scientist](science.md#f19-scientific-verdict-on-o), both narrative readers and the independent referee confirmed the scope change preserves the argument. Replaying all source patches reproduced the reviewed source and the extracted text of both editions.

The [reading of N](../reviews/student-n.md) ended on page 12 after the scope edit superseded that revision. Its overview question is discussed in [the comparison](terminology.md#how-much-of-the-forest-argument-belongs-in-the-overview). A [fresh reader of O](../reviews/student-o.md) accepted all 31 pages. Two optional reminders were left unchanged. Proposition 10 is checking the rule for idempotent sets from Definition 4, and the inclusion there also holds for arbitrary subsets by the same iteration. The reference to the height bound on page 18 still identifies the forest used on page 17. The [layout verdict](../reviews/knuth-terms.md) covers both editions, with no further changes required.
