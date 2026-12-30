# Independent reading of v38

[Fixed source](../../versions/v38/paper.tex) · [Fixed PDF](../../versions/v38/paper.pdf) · [Contents review](structure-v38.md)

A new student read the single-column paper in order. Only the fixed paper, the student, writer and stage briefs and the intended prerequisites were supplied. The reader assumed first-year doctoral training in theoretical computer science with undergraduate logic, automata and algorithms and no background in topology. These are the coordinator’s summaries of the observations sent during the reading. Questions raised on a first encounter are distinguished from later resolutions.

## Page 1

The reader could test the separation question on words containing an \(a\) against \(b^*\) and see why complementary inputs test definability. The terms *base* and *first half-level* did not yet indicate how the block count was related to the second result. The contents suggested the route from separation to trees and merges, an algorithm, a postponed proof and applications.

## Pages 2–5, introduction

The example works on \(abc\) and fails on \(cab\). Going from \(a\) to \(ab\) preserves existential witnesses and rules out one existential block. The marks \(a,b\) on \(abc\) leave \(\varepsilon,\varepsilon,c\). The introduction supplies the missing \(j-\tfrac12\) connection and explains the iteration. The reader tested the factorial example with length residues, separated the empty word by its singleton, and checked why finite and cofinite tests fail on the parity pair. The examples with \(ab,ba\) and the two orders on the letters distinguished individual comparisons from a shared witness. Inserting \(a\) between two empty child words made the merge intelligible.

Two questions concerned the overview. Why keep an extra copy after the factorial power, which by itself loses the residue of \(a\) modulo two? How can the factors for higher levels be taken from the complements alone when the original definition allows Boolean combinations? The reader understood the unmarked interior copy, for instance with four copies and a single mark.

## Pages 5–8

The reader could enter the body independently, test the bound on a two-element monoid under conjunction, match residues modulo two and three simultaneously, and follow the extraction with the pair \((a^i,a^{i+1})\). This explained the product rule for languages. The proof using Arfi on p. 8 resolved the question about complements. For instance, to require an \(a\) and forbid \(b\), mark an \(a\) between two \(b\)-free factors. A pointer from the overview would distinguish this fact from the original definition.

## Pages 9–15

The reader tested the finite intersections on the tests “contains \(a\)” and “contains \(b\)” and checked that \(ab\) passes the first whenever \(a\) does. The two branches through \(a,b\) to \(ab,ba\) give the stated tuple type and illustrate the common-root requirement in covering. Moving the quantifiers in a disjunction to the front can change its value on the empty word. The two tests at level at least two account for this case.

The reader recovered the types of the merge and checked the coordinate calculation with conjunction. The recording lemma’s converse on p. 13 uses \(E(P)\) four pages after the definition. Say “an idempotent \(e\in P\)”. On p. 15, the cut proof needs \(\theta_\ell\) at its first display. The definition as a product of the first \(\ell\) morphisms is on p. 6 and the reminder at the end of the proof arrives too late.

Also on pp. 14–17, deleting a merged entry by deleting both flanks and retaining it by keeping both explained the projections. The reader split \(abcde\) with \(v=abc\) and mark \(b\), checked the calculation of the power in the appending lemma and distinguished two positions on one edge from two separate edges by the tuple \((0,1,1)\). At Theorem 2.9 name the multiplicity bound when referring to \((*)\). At the first use of the two separation procedures in §3.1 recall that \(\mathcal W_1\) is the polynomial closure of the base. The residue example and Lemma 2.8 give the reason for the extra copy in the overview.

## Pages 18–21

Deleting the new level-one edge after a level-two attachment illustrates descent at a positive count. Level-one increases alone exhaust a finite allowance. The reader used four copies of \(a^{j!}\) and a single mark for the unmarked-copy argument, and checked the order of \(rzh\) on residues modulo two. Changing the middle from \(m\) to \(emf\) leaves the output and the premise unchanged. In Lemma 3.4 name the data on the edge to recall the multiplicity \(n\).

The substitution proof makes clear why agreement under the finite morphism alone would not suffice. With length capped at two and only emptiness recorded by the finite morphism, \(a\) and \(aa^\omega\) give different base images, yet their powers agree. The reader followed the rotation with the original suffix and the successive replacements. In Example 3.5 the extra word \(a\) has the required power because \(ah\) realizes the tuple.

## Pages 22–27

The reader could merge an arbitrary tuple using only its idempotent middle and test the split on the additive group of order two with \(F=\{0\}\). The demand \(0\to1\) splits into \(0\to0\) and \(1\to1\), with no shortcut in \(F\). The finite and cofinite example gives a new entry at the limit. A shortcut at a replacement left factor extends to the whole product in the same quotient class, explaining the exclusion throughout the class.

For three pieces \(U,V,W\), the sequence \(U,V,U,W,V,V\) cuts after the last occurrence of \(U\), then after \(W\), then after the last \(V\). For \(r=n\) goodness suffices. For \(r>n\) the smaller induction parameter gives an exact solution before transfer. In the forest argument equal labels need not identify occurrences. An idempotent power shows the class meets the set of idempotents. The resulting idempotent need only agree on the coarser quotient. The case \(n=1\) gives the promised attachment.

Name the bound at the start of §4, recall the meaning of the two diagonal tuples in Products, and identify the premise and middle roots in the last paragraph of the proof of Generators.

## Pages 27–31 and notation across pages

The reader checked the empty product for \(k=1\) and the emptiness quotient for the two-idempotent example. Length and letter residues on \(ab\) differ, and separating on \(\{\varepsilon\}\) and \(A^+\) explains the use of a finite partition. Quotienting the test for the scattered pattern \(abc\) by \(axb\) leaves a test for \(c\), and \((ab)^\omega\) contains \(ba\) as a scattered pattern. The star of \(a(bb)^*\) gives zero or \((m,2n)\) for \(m\ge1\) and \(n\ge0\) in the commutative image. The reader distinguished Boolean levels from half-levels and varying levels from varying bases in the conclusion. The bibliography was read for orientation. No external sources were supplied to the student.

Measured on the rendered pages, the largest distance between definition and reuse without a reminder was 8.64 columns for \(\theta_\ell\). The reader also asked to recall the role of \(\delta\) in Lemma 2.8 and identify the input morphism \(\mu\) in §5.1.

## Verdict on v38

**Revisions required.** The student completed all 31 pages, including contents and references. The contents give an accurate route through the paper. The introduction stands alone and the body can be read from Preliminaries. The transition in the abstract, the late reminder in the cut proof and the shorter recollections above prevent approval of v38. The student found no further barrier in the main argument or the applications. These are local issues of presentation. The reader did not need a new mathematical result or a different order of the argument.
