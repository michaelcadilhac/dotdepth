# Revision record

The starting point is [clean-7 Q](../../clean-7/main.tex) and its [manifest](../../clean-7/records/current.sha256). Each lettered patch applies to the preceding source. Each matching manifest records the source, full edition and shorter edition. Renderings and intermediate builds stay local.

## A · Product proof

[Source changes](a.patch) · [Fingerprints](a.sha256)

* Sections 1 and 3 follow two successive reversals by adjoining a power monoid. Definition 15 specifies each factor by its earlier problem, level and bound. The table keeps both appearances of the first restricted problem visible. Safety is local to Lemma 16.
* Section 4 separates the finite computation from the least families at individual words. Lemma 18 preserves the tuple at equality with the raised bound. Only input sets strictly above that bound can be used for insertion.
* Section 5 keeps all problems fixed. Lemma 22 uses minimality. Lemma 25 counts right products in the old monoid. Lemma 26 maximizes the last coordinate's count among pairs surviving every finite approximation outside the given submonoid. Theorem 21 keeps the induction hypothesis available at the leaves of the forest.
* Section 7 keeps the agreement requirement on the first word. It uses the bound in the same place as Section 3, before taking powers, and tests ordinary nonemptiness at the output.

See the [mathematical record](science.md) and [finite checks](finite-checks.md). The claim concerns the products used by the recursion. No bound on practical running time follows.

## B · Reading the reversal

[Source changes](b.patch) · [Fingerprints](b.sha256)

* James asked how the two monoids of Section 1.3 relate to the preceding example and whether the restricted problem was smaller as a monoid. Page 6 now identifies both tuples and specifies the restriction. Blondin–Pérez pointed out that the new coordinate must start with all idempotent inputs available. The same paragraph now states this.
* Both readers noted that remembering which insertions gave a tuple suggested saving derivations. Page 14 says which insertions the algorithm must allow. It identifies the unpowered input at the reversal.
* Ordinary parentheses on page 15 remove the control character in PDF text extraction. The question introducing Example 28 now ends on page 24 instead of carrying a single word to page 25. These five pages are the only changed renderings in either edition.

## C · Two retained blocks

[Source changes](c.patch) · [Fingerprints](c.sha256)

The referee questioned the antecedent of “which we may now replace” in the overview. The student's independent first reading also allowed replacing the whole span. For two outer blocks bounded by $F$, the calculation $FD(h)F$ keeps the two factors $F$. Page 7 now explicitly keeps both blocks and replaces only a nonempty product between them. The proof on page 24 already did so. The other edits concern short final lines on pages 1, 14, 19 and 24. These five pages changed identically in both editions.

## D · End of Theorem 21

[Source changes](d.patch) · [Fingerprints](d.sha256)

The last word of the proof on page 24 remained on a line of its own after C. D shortens the closing sentence. Only page 24 changes visually in each edition.

## E · Two inductions

[Source changes](e.patch) · [Fingerprints](e.sha256)

James and the writer noticed that D closed two different inductions with identical sentences on page 24. The text now names the induction on the height of the forest and then the induction step for the number $d$ of right products. Only page 24 changes in each edition.

## F · Local reminders

[Source changes](f.patch) · [Fingerprints](f.sha256)

The student flagged the return of $b_k$ after twelve pages and $c(t_k)$ after ten. Section 7.3 now recalls the insertion bound and the distinct right products it counts at the proposed input. Section 5.4 also recalls which values make up $D_X(u)$. These changes affect pages 23 and 28 of the full edition and page 23 of the shorter edition. Neither moves a page break.

## Delivery checks for F

The [F manifest](f.sha256) identifies revision F. I replayed all six patches against clean-7 Q and verified the intermediate source hashes. A rebuild in an empty directory with only the supplied inputs produced identical layout-preserving text extractions for both editions. The full edition has 35 numbered statements in 31 pages. The first six sections have 30 statements in 27 pages including their own bibliography. The logs contained no unresolved references, warnings, missing characters or box diagnostics. Both PDFs passed qpdf checks. The finite example script passed and the clean-7 manifest still matched.

The [student](../reviews/student.md) read the full paper in isolation, starting with B, and checked the local revisions against the rendered pages. The [scientist](science.md), [referee](../reviews/referee.md), [James](../reviews/james.md), [Blondin–Pérez](../reviews/blondin-perez.md) and [layout reviewer](../reviews/layout.md) document their separate scopes. The revision checks concern this manuscript and the available local sources. They do not establish priority or independently verify every bibliographic entry.

## G · Words and profinite words

[Source changes](g.patch) · [Fingerprints](g.sha256) · [Current build](current.sha256)

The manuscript reserves *word* for an element of $A^*$, typically $w,w'$. A profinite word belongs to $\widehat{A^*}$, which includes the words by the constant-sequence embedding. The input languages are $L,L'$, the separator is $K$, and $X,Y,Z$ denote recursive problems. A common-witness pair is now $(s,E)$. The input set formerly called $F$ is $E$ throughout. The separate image to be inserted remains $m$. Older reviews, proofs and scripts use the notation of their own revisions.

The writer checked the narrative, precision and first-reading criteria directly. The comparison in the cyclic example needs a profinite witness. The representatives in the proof of polynomial insertion are words. In Section 7 the word accepted by the auxiliary automaton need only reproduce the group image of the profinite witness. When distinguishing units in Section 5 the first component lies in $M_Y$ and the members of the second lie in $M_X$. These were single-reader checks. The independent reviews above end at F.

The two builds agreed with the isolated build in layout-preserving text extraction. All 59 labels and the citation sequence were preserved. The rendered editions have 31 and 27 pages and 35 and 30 numbered statements, respectively. The source patches replayed successfully and the LaTeX, Biber and PDF checks passed.

## H · Independent review of the notation in G

[Changes from G](h.patch) · [Fingerprints](h.sha256)

James, joint Blondin–Pérez, the student and the scientific auditor read G independently using GPT-6.3 Astra at Extra High. The student read the entire full manuscript in isolation because G affected nearly every page. The later checks follow [the local scope rule](../harness/STUDENT.md#choose-the-scope-of-the-reading). Earlier verdicts remain attached to the editions they covered.

* The abstract and introduction now explain coordinatewise limits and the embedding of words before the first use of that identification. In Section 1.1 the language of a factor is $R$. Neither input $L,L'$ is assumed to belong to the base lattice.
* The reversal uses $E$ itself at one profinite witness. Subsets enter at the output. The overview gives the types of the two tuples and orders the profinite witnesses that supply them. The cyclic calculation distinguishes the letter images at successive levels.
* Section 5 separates the fixed pair $(u_0,l_0)$ from varying generators, distinguishes the two tuple factors from letters, and specifies the map on pairs in the finite approximation proof. The convergence and group arguments use the extensions on profinite inputs. The automaton compares the image of a path label with the extended image of a witness.
* The compact set of witnesses for $r$ is $C_r$, separate from the set $U_m$ permitting an insertion. Occurrence at the final projection is existential.

## I · Returning notation and final checks

[Changes from H](i.patch) · [Fingerprints](i.sha256)

The recheck restored the meaning of $\mathcal T$ at its distant returns on pages 6, 12, 15 and 30. It also restored $L_1$ in the marked product on page 5, reserved $\mu$ for the fixed input there, and distinguished an obtained pair from an arbitrary element of the ambient monoid on page 6.

The opening of Section 3.3 through Definition 15, the algorithm and all seven theorem statements are identical to G. Both editions retain the original labels and citation sequence. The full manuscript has 31 pages and the logical edition has 27. See the separate records for [James](../reviews/james-g.md), [Blondin–Pérez](../reviews/blondin-perez-g.md), [the student](../reviews/student-g.md) and [the scientific auditor](science-g.md).
