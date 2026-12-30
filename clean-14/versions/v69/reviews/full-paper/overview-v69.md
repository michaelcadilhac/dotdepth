# Review of the shorter overview in v69

[Paper](../../versions/v69/paper.pdf) · [Source](../../versions/v69/paper.tex) · [Scientific review](../../science/overview-v69.md) · [Statements and length](references-v69.md)

## Scope and initial checks

The [v68 paper](../../versions/v68/paper.pdf) and [source](../../versions/v68/paper.tex) were identical to the live pair at the start of the revision. The independent [architect’s reconstruction](architecture-v66.md) still applies to the proof. The author requested a shorter route through the ideas, keeping the proof and its hypotheses. The architect and scientist checked how much of §2.2 could move out of the overview without losing the reasons for the constructions.

The architect identified two distinct questions. While computing outputs, how can a weaker comparison suffice if the premise must stay the same? While proving that all permitted attachments can be generated, why do we need simultaneous equations for several entries? The first requires explaining what appending an idempotent does to the base image. The second requires the bound by the number of possible child tuples, including those that need not be permitted at a particular root. The overview can end with the role of Simon’s theorem. The proof gives the choices of finite quotients and distinguishes the two inductions.

The scientist checked the unary example before writing. In each finite monoid the eventual period of the powers of the image of \(a\) divides every sufficiently large factorial. Thus \(u=\lim a^{n!}\) satisfies \(u^2=u\) and \(v=\lim a^{n!+1}\) satisfies \(v=ua=au\). Hence \(uvu=v\). Exactly the cofinite languages of the base contain both limits in their closures. Lemma 6.4 gives \(u\le_1 v\), so Lemma 4.1 applies to even and odd lengths. Each finite pair is still separated by the singleton of its first word, since the polynomial closure contains the base.

The supplied quotation matches the last clause of the second paragraph of [Thomas Place, §VIII](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=12). It concerns the next separation problem after his result on two quantifier alternations. The passage in §1 keeps the notation of the quotation. The related work continues to distinguish the restriction in Place’s computation from the definition of the trees, and Appendix B proves the connection with the present comparison problem.

## Reading the fixed copy

The scientist and the adversarial reviewer independently found a scope problem in the compressed account of splitting on page 6. The possible entries at an idempotent root form a set \(B\). The outer copies may be restricted to a subset \(F\). At the empty word, \(F=\{1\}\) and an entry \(d\in B\setminus F\) give an example. Splitting \(1p=d\) rules out the shortcut in \(F\) while \(d\) still gives that shortcut in \(B\). The overview should distinguish the two sets and say what happens across different equations. The scientist also recommended identifying the pairs labelled in the use of Simon’s theorem and pointing to Lemma 5.2.

On page 5 the adversarial reviewer identified an ambiguity about the root of a merge. The weaker comparison can succeed at a different idempotent root for the same premise. The reader must know what the comparison keeps fixed. The reviewer checked the whole change from v68, the corresponding proofs and algorithms, and all 36 rendered pages. The conclusion of Definition 7.5 fell on the page after its display.

The language editor read pages 3–6, 11 and 25. A fixed root serves several comparisons, but the request for all pairs concerns varying roots. Say this explicitly at the start of §2.2. Identify the copies and the split pair again where they are needed on page 6. The editor found no language objection to Related work, §2.1, Remark 4.5 or the three applications of Lemma 7.4.

The independent student’s connection failed twice, before a verdict. This review copy has no student acceptance. A fresh reading is due on the repaired manuscript.

## Typesetting and disposition

The overview occupies about 2.38 pages, compared with 3.77 in v68. The whole paper occupies 36 pages instead of 37. The printed contents, bookmarks, citations and 299 cross-references resolve. The single change to a label replaces the corollary on covering by Remark 4.5. The two algorithms, 33 proofs and both appendices are unchanged. Removing the page break before Appendix A avoided leaving the last two references alone on a page.

The local repairs above are pending. They concern the scope of the overview and the fit of Definition 7.5. No new proof is required.
