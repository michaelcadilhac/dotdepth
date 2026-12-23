# Paperman IX — Thirteen reviewed revisions

The folders run from the first reviewed manuscript (01) to the notation revision of the grouped proof (13). Each contains the exact TeX source and PDF identified by a pair of final checksums in the [review record](../audit-ix/proof-check.md). The numbering is local to this archive. Intermediate drafts mentioned within a review are excluded.

For the change in the **main theorem**, compare 03, 04 and 06. For **compression**, compare §5 in 06–08. For the **proof of attainment**, compare §3 in 07 and 09–12.

| Revision | Principal change | Pages | Manuscript |
| --- | --- | ---: | --- |
| 01 | Separation by realizations of trees | 7 | [PDF](01/paperman-ix.pdf) · [TeX](01/paperman-ix.tex) |
| 02 | Replacement costs and finite deletion rounds | 7 | [PDF](02/paperman-ix.pdf) · [TeX](02/paperman-ix.tex) |
| 03 | Lists of equations and reattachment | 7 | [PDF](03/paperman-ix.pdf) · [TeX](03/paperman-ix.tex) |
| 04 | Arbitrary comparison trees and indexed equations | 7 | [PDF](04/paperman-ix.pdf) · [TeX](04/paperman-ix.tex) |
| 05 | Products, powers and notation | 7 | [PDF](05/paperman-ix.pdf) · [TeX](05/paperman-ix.tex) |
| 06 | Projected realizations as the main theorem | 7 | [PDF](06/paperman-ix.pdf) · [TeX](06/paperman-ix.tex) |
| 07 | Normalization by least level, left contexts and one list for compression | 8 | [PDF](07/paperman-ix.pdf) · [TeX](07/paperman-ix.tex) |
| 08 | Local compression by one language | 8 | [PDF](08/paperman-ix.pdf) · [TeX](08/paperman-ix.tex) |
| 09 | Groups of equations | 8 | [PDF](09/paperman-ix.pdf) · [TeX](09/paperman-ix.tex) |
| 10 | Attainment at an unused level | 8 | [PDF](10/paperman-ix.pdf) · [TeX](10/paperman-ix.tex) |
| 11 | One insertion at a time under increasing bounds | 8 | [PDF](11/paperman-ix.pdf) · [TeX](11/paperman-ix.tex) |
| 12 | Groups of equations and the union over a finite morphism class | 8 | [PDF](12/paperman-ix.pdf) · [TeX](12/paperman-ix.tex) |
| 13 | Direct notation for continuations and their permitted labels | 8 | [PDF](13/paperman-ix.pdf) · [TeX](13/paperman-ix.tex) |

## What changed

Entries 02–10 compare successive revisions. Both 11 and 12 start from 09. Revision 13 starts from 12. Write $N=|K_S|$ for the number of possible labellings of a branch of type $S$.

**01 · Initial formulation.** Trees record comparisons with a common source. Maps from ordinary trees test realizability, including the equivalence constraints expressed by bidirected stars. The algorithm deletes failing merges within increasing dependency distances. The proof relates finite and possibly infinite justifications. An extra coordinate distinguishes original requests in the attainment proof, which permits $N^2$ copies per type.

**02 · Finite deletion rounds (§§4–7).** The replacement cost becomes the pair consisting of the largest branch size and the negative number of branches. Duplicating a branch decreases this cost. Soundness now uses survival through sufficiently many rounds for each fixed map, uniformly over the starting set and labelling. This removes the argument through an infinite justification. The sorted path rank remains.

**03 · Lists and reattachment (§§1–6).** One ordered list per requested copy replaces the extra coordinate in §3. Forward shortcuts are forbidden within a list, while all lists must be solved jointly. In §4 the comparison attaches the premise and moves its lower branches to the new root. Only the moved branches lose identical repetitions. The source of the map in §6 keeps every copy.

**04 · General normalization (§§2–7).** The input now allows arbitrary sequences of levels and arbitrary placements of bidirected edges. Normalization reattaches edges, introduces chains of copies and forms bidirected stars. A single bidirected edge suffices for Boolean separation. The notation $D_S(\uparrow_i u)$ replaces $R_S(u)$. An unordered condition on sets of equation indices replaces the ordered lists. Every set in which each context reaches every target has size at most $N$. Section 5 introduces the deletion rounds and displays the implications from generation to realizability.

**05 · Notation (§§1–4 and 6).** Cartesian powers use $X^r$ and setwise products use juxtaposition. For example, the idempotent merge proof writes the product of two copies of $D_{T^+}(h)$ explicitly. It also becomes easier to distinguish the fixed finite morphism from its successive refinements. The proof and bounds are unchanged.

**06 · Main theorem (§§1–2 and 7).** Computing all projected realizations of an arbitrary comparison tree becomes the main theorem. Normalization opens its proof. The algorithm tests labellings over the augmented monoid and projects the answers back to the original coordinates. Half-level and Boolean-level separation follow by taking one ordinary or one bidirected edge, respectively.

**07 · Three proof changes (§§2–3 and 5).** Normalization recurses on the least edge level and preserves whole bidirected blocks. Section 3 introduces projection in a left context. For $r$ original requests it bounds the sets of indices from 04 by $r$, giving at most $rN$ equations. Section 5 works with profinite words, chooses a maximal failure up to equivalence, and uses a single list of generated trees and a smallest branch that fails to map into the constructed block.

**08 · One language (§5 only).** Local compression previously required agreement on finitely many languages. It now suffices for the source to belong to the closure of one language $H\in W_i$ whose closure contains the chosen word $u$. Intersecting the languages satisfied by $u$ among the first $n$ tests gives the direction of comparison needed at the limit. The maximality argument remains.

**09 · Groups of equations (§3 only).** Each initial request starts a group. Both equations produced by a split stay in that group. Within a group, two contexts cannot each reach the other's target. Individual solvability therefore makes the targets distinct within each group. The proof still solves the groups jointly and retains the $rN$ bound.

**10 · One branch per level (§§2–7).** The input reduction distributes ordinary siblings of the same level along a bidirected path of copies of their parent. Section 4 applies the same operation to the lower branches moved to the comparison root. Attainment only has to append a branch at an unused root level. One initial equation suffices, the groups disappear and generation allows $N$ copies per type. Section 6 maps ordinary edges along the longer paths without adding source vertices. The projection theorem retains its full scope. The larger branches can increase $N$ itself, so this is a bound per type, with no claim of a faster algorithm.

**11 · Increasing the bound (§§2–3).** The trees and $N^2$ bound of 09 return. To append one branch, §3 increases the permitted number of copies at the root from $rN$ to $(r+1)N$. The detached middles keep their original meaning. One initial equation suffices. For a finite morphism $\alpha$, the pair condition is tested in the union $R_\alpha(v)$ of the permitted sets at all words with the same $\alpha$-image as $v$. The resulting product inclusion treats both sides of a cut together.

**12 · Groups and the union (§§3 and 6).** The proof keeps 09’s groups throughout the induction, testing the pair condition in $R_\alpha(v)$ within each group. Individual solvability is still required at $v$, and all groups share one joint solution at a single word with the prescribed finite image. The $rN$ equation bound and the original generation rule suffice. Three reminders from 10 recall the meaning of $\eta_n$, the purpose of contexts for the base quotient $\pi$, and the use of the augmentation of $\mu$.

**13 · Direct notation (§3 only).** The equality $xp=xp'$ explains why the proof asks for a solution of $xp=y$. The named projection disappears. The pair condition shows the source $u$ explicitly. At the common idempotent the product $D_S(\uparrow_i d)D_S(\uparrow_i h)D_S(\uparrow_i d)$ identifies the source of each factor. The general splitting argument still uses $F,B$ and the finite-morphism argument keeps $R_\alpha$.

## Blind student comparison of 01–10

A fresh student reader chose **[09](09/paperman-ix.pdf)**, with **[10](10/paperman-ix.pdf)** second. The reader weighed how readily they could reconstruct attainment, follow the witnesses through compression and soundness, and tell what the algorithm computes.

The deciding example was a pair of requests $1p_1=m_1$ and $1p_2=m_2$. Both contexts can reach both targets. In 09 the pair condition applies within each group, so it never has to separate those two original requests. The reader preferred keeping that distinction in §3. In 10 the simpler bound comes with new paths to construct in §4, realize in §5 and follow in §6.

The reader's main reservation about 09 was on page 4. The pair condition must hold separately at every word with the prescribed finite image, while the joint solution can occur at any one of them. The reader found that the earlier explanation of the factorization $dwd$ in [04](04/paperman-ix.pdf) helped explain the role of the two outside factors.

The reader received the ten PDFs with document metadata removed and the corresponding TeX bodies in a fresh context, without dates, revision numbers, prior reports or the key. The randomized labels A through J corresponded respectively to 09, 06, 03, 02, 08, 04, 07, 05, 10 and 01. The reader compared shared passages using exact text comparisons and checked the rendered PDFs. This is one reader's preference.

## Blind comparison of 07–12

Two fresh readers received the six complete TeX sources and PDFs with neutral filenames and timestamps. The PDFs had their metadata removed and their page renderings checked against the originals. Each reader saw a different order and had no access to the other verdict or earlier assessments in the reading material. Both reports were collected before the key was opened.

| Criterion | Student | Argument reviewer |
| --- | --- | --- |
| Mathematical naturalness | 12 | 12 |
| Conceptual economy | 08 | 09 |
| Clarity of argument | 12 | 12 |
| Basis for the full paper | 12 | 12 |

Both readers found it helpful to keep the descendants of each request together. The bound of $N$ per group then follows from the impossibility of exchanging targets after a cut. They preferred 12’s distinction between individual solvability at the given word, the pair condition over its entire finite class, and one joint solution at a single representative. The product inclusion for $R_\alpha$ handles both sides of a cut. Both readers also found the §6 reminders useful.

For economy the student preferred 08, which looks only at the current equations. The argument reviewer preferred 09, which retains the groups and proves preservation at a cut without naming the union. Both found 10’s one-request proof simple in isolation but had to track the inserted paths in later sections. In 11 they had to distinguish the two bounds on generation from the unrestricted detached middles.

For expansion the student singled out the two successive limit arguments in §3. The argument reviewer would explain earlier why §6 needs the extra coordinate of $\mu$ and why §4 must test a comparison at every possible endpoint of a path.

Both readers covered all seven sections of each note, using exact comparisons for repeated material. In order A–F, the student received 12, 11, 07, 10, 09, 08 and the argument reviewer received 07, 12, 10, 08, 11, 09.

## Verification

Run `sha256sum -c SHA256SUMS` from this directory to verify all 26 files against the [manifest](SHA256SUMS). Every archived PDF passed `qpdf --check`. All thirteen sources were also built separately with pdfLaTeX via latexmk. For each pair, `pdftotext -layout` gave identical output on the rebuild and the archived PDF. The archive retains the original PDF bytes.
