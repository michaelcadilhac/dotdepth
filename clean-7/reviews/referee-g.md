# Independent ICALP Track B referee report on clean-7 G

**Verdict — approve the frozen full edition.** I found no blocking error in the argument or its presentation. The main result gives one algorithm with the block count as input. Its unusual step is the proof that an entire set of upper values can be obtained while retaining each prescribed lower value. This is exactly what the second reversal needs. The paper supplies a proof of this stronger assertion and uses it in the decision procedure.

I read the entire source in `build/g/main.tex`, the 30 pages of `build/g/main.pdf`, the corresponding `main.txt`, all 30 main-edition renders, and `bib.bib`. The SHA-256 digests of the source and PDF were unchanged on recheck.

| File | SHA-256 |
| --- | --- |
| Source | `03761c6df563f892e50faf2d6e14246cb597f3702d392c78c4a5b3e97908a721` |
| PDF | `87b35673408c228d4e34772944c85c4e431e4d07e7d1e4c7cba87d698b27e176` |

This assessment concerns G alone. I used the two role standards and the project brief, with no prior reports or private proof explanations. I did not consult the web, arXiv or the cited papers. I checked the citations against the bibliography and the uses of the results as stated. I make no independent claim about historical priority or the accuracy of external theorem numbering. The substantial external mathematical input is the stated factorization forest theorem. Its height bound and branching condition suffice in both applications.

## Scientific assessment

**Witnesses and inequalities, pp. 3–11.** A separator for the two automata can be assembled in the stated order of intersections and unions. Failure is therefore detected on one pair of preimages. Lemma 7 applies to their closures, and the covering argument keeps one first witness for the entire finite set. In Example 2, every possible upper witness with image `aba` or `bab` is the indicated finite word. The lower witness is finite by the length test. The two exceptional scattered subwords `aa` and `bb` cannot serve together. Example 28 recovers the two maximal sets independently.

The marked and unmarked cuts in Lemma 8 both use closure properties proved in Lemma 6. In Lemma 9 the power leaves an unmarked interior copy, and the recognizing morphism records the very quotient needed at the cut. Proposition 10 explicitly handles a possibly nonidempotent input word. Factoring its idempotent power through a limit of the powers with exponent one less allows the comparison with the substituted word. Example 11 checks both a strict increase at a limit and the failure of a procedure that can only query finite images of its input word.

**Deletion, termination and the computation, pp. 12–17.** In Lemma 12 the equality of the right ideals would make left multiplication by $G$ a permutation on a finite set. Inclusion preservation makes return to the proper subset $F$ impossible. In Lemma 18 the enlargement by smaller counts works even with arbitrary additional tuple coordinates. An insertion elsewhere takes a positive power on the distinguished coordinate. The enlarged family is closed under limits because the additional tuples are constant across words. This proves deletion at *each word*, so a recursive call can still use the original witness in the reversed comparison. The round bound in Remark 20 follows from the count on newly obtained pairs and plays no role in termination.

I checked the two cyclic calculations in Examples 13 and 14, including the word comparison at the end of Example 14. The last tree retains the original restriction on both copies of the level-three edge. In Lemma 16 controlling only root counts is legitimate because safety quantifies over the lower-level additions to the child. Deletion decreases the count at the pertinent level even after those additions. The final height induction establishes safety for all edges without assuming termination on arbitrary enlarged trees.

The finite algorithm tests strict generators and closes under products. Lemma 19 justifies exactly this order. In the higher-level test, Theorem 21 supplies the entire required set at the same lower word that supplies the old tuple. Taking subsets only after the last call avoids treating arbitrary subsets as available insertion premises.

**Theorem 21, pp. 18–23.** I checked three places where equality or uniformity could fail.

1. In Lemma 22, both prescribed factorizations can be approximated along one subsequence because products of recognizable preimages are recognizable. At an insertion the intact copy carries its output, while the other copy can be split by induction after deletion. Equation (10) recovers the required tuple. This proves the reverse product inclusion used in Lemma 23.
2. In Lemma 25 the old insertion alone can yield too small a new set. The induction hypothesis on the smaller tree is applied at both the premise word and its idempotent power. The displayed factorization of the latter proves that left multiplication by the powered set fixes the full upper set. In Lemma 26 deleting the particular premise set works for any initial submonoid. The induction then gives agreement in every prescribed finite image of the limiting premise. Taking joins and using closedness yields an actual premise of the original submonoid. The argument never requires the algorithm to find a sufficiently fine morphism.
3. Lemma 27 guarantees a representative with a common *coarse* image. The forest proof uses that image for availability in the enlargement and uses the closed conditions for generator membership, idempotence and inclusion of the upper sets. It never assumes that the representative lies in the finer preimage. At high branching the common idempotent pair controls every nonempty interval. The matching products of bounds permit insertion around the gap, and the adjacent case needs only the product of the two bounds. The suffix loses one possible short idempotent product per step. The resulting uniform bound on length leaves finitely many closed products of preimages. Equation (12) holds on the whole product, including the limit, and equality at the selected word follows from (11).

**Logic and group bases, pp. 24–30.** Proposition 29 deals with empty components even when a bound variable is absent locally. The local truth constants in the two dual normal forms matter here. The prenex conversion uses nonemptiness, and Remark 30 treats the empty first block separately. Enumeration of sentences is justified by a positive separation decision and effective checks of each candidate.

For the extension, Lemma 31 retains the forward comparison at level two. The six maps in Example 35 give the asserted separating preimage. Restricting insertion to first words agreeing with the empty word on the group languages preserves the proof of Theorem 21. The new insertions required for completeness have idempotent first words, and the old insertions are repeated where already allowed. Theorem 34 needs only the group images of the regular languages it constructs. Equation (16) legitimately passes from separate syntactic images to one common witness through compact separation. At the final projection the test is ordinary nonemptiness, as required for unrestricted first witnesses.

## Presentation

**Precision.** I found no undefined construction or unused mathematical machinery that impedes the argument. The distinction between the least family and its greatest member survives the successive changes of types. The two finite outputs, occurrences and their final downward closure, are distinguished where it matters.

**Mathematical structure.** The examples motivate both reversals before the general recursion. The order of the proofs makes it possible to check termination independently, identify what the algorithm still needs, and then concentrate on Theorem 21. The proofs of Theorems 1 and 3 explicitly close the route back to the input problems.

**Economy.** The recurring cyclic example serves different purposes at each appearance. The word rules, tuple rules and final regular languages each address a separate need. I found no detour into arbitrary prescribed rounds.

**Two nonblocking observations.** On p. 7, lines 461–465, the overview moves from bounded height directly to matching idempotent products of bounds. It would help a newcomer to mention that at a node with at least three children their words also share one idempotent image under a suitable finite morphism. Every nonempty intervening block then has that image as well. The detailed proof supplies this on pp. 22–23.

The rendered pages have legible formulas, tree labels, tables, references and running heads. I saw no clipping or broken statements. The extracted text repeats parts of underlined run-in headings, for example on pp. 3, 6 and 23. They appear once in the visible PDF. This is a minor copy-and-paste issue.

## Reassessment of clean-7 J

**Verdict — approve J, full edition.** No blocking issue remains. This assessment builds on the complete G reading. I verified that the recorded H, I and J patches exactly match the changes between the successive frozen sources. I checked the changes in J with their surrounding arguments and inspected all 30 main-edition page renders. The PDF text extraction matches the archived `main.txt`. The bibliography is unchanged. The limits on external verification described above still apply.

| File | SHA-256 |
| --- | --- |
| `build/j/main.tex` | `4713cca2014bf284e6e056b8d6426f8e13458fb780ed2239fa527f824288c20b` |
| `build/j/main.pdf` | `93717744128935dd39b55f348f46768f8d9ef02f23acd65380d9e79544d47116` |

**Overview and covering, p. 7.** The new explanation resolves my earlier comment. It distinguishes the common idempotent image of all nonempty intervals from the idempotent product of bounds on the two selected intervals. The representative word need only share the enlarged family and dominate the upper images on the preimage. Lemma 27 supplies precisely these properties, without requiring that the representative itself have the finer image. Inserting at this idempotent word and multiplying the results gives the claimed bound, including the adjacent case. The covering formulation now specifies a quotienting lattice, so taking the finite union in the one-language case is justified. The negative membership test for a successful cover agrees with the proof on p. 10.

**Proofs, pp. 12–24.** The orbit argument in Lemma 12 still proves strict decrease. Definition 17 keeps the idempotence requirement on the selected coordinate and takes powers on the others. The proof of Theorem 5 now identifies the word family explicitly. The revised proof of Theorem 21 keeps the old tuple fixed through the limit argument, applies (12) on the whole closed product, then invokes agreement of the enlargement with the original family at the chosen word. It uses (11) only after returning to that family. I found no change of quantifier or unjustified equality.

**Logic and extension, pp. 24–30.** Example 28 uses the same monoid as Example 2. The proof of Proposition 29, the sentence search and the empty-word cases remain intact. The extension now identifies the modified tuple families before (14). In Theorem 34 the two level-one uses of (16) supply independent witnesses agreeing with the empty word. At higher levels the new edge allows all idempotent sets while retaining the condition on the first word. This preserves the restriction on the copied tree and still tests both the base comparison and the reversed inequality. The final projection continues to require mere occurrence.

**Reflow.** The contents agree with the new section starts. The diagram, definitions, displayed calculations and end of Lemma 25 are legible. The line “This completes the induction” falls at the top of p. 24, just before the limit argument. The two inductions remain distinguishable. The minor duplication in text extracted from underlined headings persists, with no visible duplication in the PDF.

## Abstract recheck for clean-7 K

**Verdict — approve K, full edition.** This was a focused recheck against approved J. I verified that `records/k.patch` accounts for the entire source change and that the extracted text and page renders for pp. 2–30 match J. The revised first page is legible.

The question on p. 1, lines 91–92, explains why one should count right products. Lemmas 12 and 18 justify deleting strict insertions from the sought set while retaining every word at which it occurs. An insertion leaving the set unchanged is already simulated by products and limits, as explained in Sections 3.1 and 4.1. The answer therefore applies to the full question as phrased. No new issue arose.

| File | SHA-256 |
| --- | --- |
| `build/k/main.tex` | `264cce96f03d1e10ccefbca805a035efb14163e3e3647b8641bc694af8bf512b` |
| `build/k/main.pdf` | `44e8497a0cf7962ba72bd645415a6d6f3f3e78cebf3ae07928a1c65f098869fd` |

## Overview recheck for clean-7 L

**Verdict — approve L, full edition.** I checked the complete source change against `records/l.patch`, read the revised overview against Sections 3–5 and inspected both revised pages. The renders and extracted text on pp. 1–5 and 8–30 match approved K.

On p. 6 the inserted pair $(s',F')$ belongs to the earlier problem. The pair $(m',K)$ records the premise of the insertion at level $j-1$. After forbidding insertion from $K$, the second reversal puts the former at the lower word and seeks the latter above it in $\Sigma_{j-2}[<]$. Keeping $F'$ at that very word is precisely the simultaneous requirement of Theorem 21. The condition $j>2$ puts this reversal in the intended case.

On p. 7 the enlargement preserves products because Lemma 26 supplies a submonoid. Multiplying the bounds along either block therefore makes $F$ available at the block word. The common enlarged family transfers it to the idempotent representative, where stability permits the insertions. This agrees with (12) and the proof of Theorem 21. Both pages remain legible, with no new issue.

| File | SHA-256 |
| --- | --- |
| `build/l/main.tex` | `aefed82a6445033b40448bb4c9e6c2a6592d6eb71280071f65deac7e0c3291db` |
| `build/l/main.pdf` | `e96917e3ade00923ecab8fae21fd5d711f77502e6bc1cba83a5b32615fe1e3d1` |

## Final recheck for clean-7 M

**Verdict — approve M, full edition.** I verified the source change against `records/m.patch` and inspected both revised pages in context. The other 28 pages match L in both rendering and extracted text.

On p. 21 the added edge is correctly associated with $\mathcal W=\mathrm{Pol}(\mathcal V)$. The condition defining $U_m$ uses the underlying lattice $\mathcal V$, exactly as required by the insertion rule. The enlargement remains a submonoid. On p. 28 the proposed insertion fixes the input tuple $t$ and middle value $m$ before (14) asks for witnesses $h,z$. Deletion affects the input set on the specified edge, and the group condition still applies throughout the tuple families. These roles agree with the two tests in the proof of Theorem 34. Both pages are legible. I found no new issue.

| File | SHA-256 |
| --- | --- |
| `build/m/main.tex` | `ca13f9b5f766b185b133e536291efae01d0177f39c0bf0f22901ca7fc9fba831` |
| `build/m/main.pdf` | `3bd7de24ba8a74e2d2f2df71dbb85322e6a1b51d641ff8f3fce47cf434211f2c` |

## Referee recheck for clean-7 N

**Verdict — approve N, full edition.** I verified that `records/n.patch` accounts for all changes since M. I read the four reminders in context, checked them against Definition 15 and Theorems 21 and 34, and inspected the four revised pages. The renders and extracted text of the other 26 pages match M.

On p. 19, Lemma 23 quantifies over the full tuple monoid $M_X$, including values that never occur. Their corresponding sets of words are empty and hence closed. The product $M_Z=M_Y\times 2^{M_X}$ on p. 20 retains exactly the old coordinates and adds one set coordinate. On p. 22, $M_Y$ indexes the generator conditions and $M_X$ indexes the upper values in the same application of Lemma 27. On p. 28, Theorem 34 correctly uses the monoid built from the joint morphism $\theta$, consistent with the automaton and the final projection on p. 29. The four changes preserve the argument and all revised pages are legible. I found no new issue.

| File | SHA-256 |
| --- | --- |
| `build/n/main.tex` | `187ece5595af30a632310d10769031f60a0342e6bc90ab3be1d12a4bea55ae36` |
| `build/n/main.pdf` | `c9a49527a5c522af5976a8f91c5f87ec1b0882332c15b80e5586337a157aa7b6` |

## Referee recheck for clean-7 O

**Verdict — approve O, full edition.** I verified that `records/o.patch` accounts for the sole source change. The lead-in to (11) on p. 19 now recalls that $Z$ adds an edge from the root of $Y$ to $X$. This agrees with Theorem 21 and the proof of (11). The old tuple must belong to $P_Y(u)$, and the new set must be contained in $D_X(u)$. The display and surrounding proof are legible. The other 29 pages match N in both rendering and extracted text. I found no new issue.

| File | SHA-256 |
| --- | --- |
| `build/o/main.tex` | `8b6791d73dd570ec0f70e66e74cef17d5854fad181ab3606ed88f0cc3f10a176` |
| `build/o/main.pdf` | `543672e820c86c00b9fdfd97945f2e6cc45b67c588a500296b645c43897fe9af` |

## Referee recheck for clean-7 P

**Verdict — approve P, full edition.** I verified that `records/p.patch` accounts for the entire source change and inspected pp. 1, 2, 5 and 12. The other 26 pages match O in both rendering and extracted text.

The abstract and Section 3.1 now ask the same question. At (4), $F$ is the idempotent input set and $m$ is the inserted image. The resulting set can fail to be idempotent, as the cyclic calculation in Example 11 illustrates. The abstract can say “all insertions with input set $F$” for the word rules. Products and limits supply the output when the set is unchanged, and Lemmas 12 and 18 justify deleting the strict insertions while preserving occurrences of $F$ at every word. The heading matches the contents and the revised pages are legible. I found no new issue.

| File | SHA-256 |
| --- | --- |
| `build/p/main.tex` | `e5c2fc6538ccaf557d6d92014440c8c6de45d195bb7384adf701e8b0261ef71a` |
| `build/p/main.pdf` | `4d5a15414227acf3838fa04011f4100d8210773439d8c878cf3d30f17d0025f8` |

## Referee recheck for clean-7 Q

**Verdict — approve Q, full edition.** I verified the source change against `records/q.patch` and inspected pp. 12, 16, 17 and 20. The other 26 pages match P in both rendering and extracted text.

Lemma 12 now explicitly places $m$ in $H$, so $\{m\}$ belongs to the monoid $E=2^H$ used in the proof. Remark 20 specializes the count to the original word morphism with codomain $M$. The maximum count is $2^{|M|}$ and each new round lowers the bound by one, giving the stated consequence. Section 5.2 correctly returns to the cyclic group $M$ of order four. Since $X$ is a leaf, the upper values there are group elements, and Example 11 gives $D_X(a^4)=\{1\}$ and $D_X(a^\omega)=M$. The revised pages are legible. I found no new issue.

| File | SHA-256 |
| --- | --- |
| `build/q/main.tex` | `b50750d6ae92b04ce4a7befafffa8b2d1dfdff8c43bf737e40e898d7e3edb5b5` |
| `build/q/main.pdf` | `5a3f08acdfabfb8589b23686b43d8faf6023cc9274f119682e399f748513738d` |
