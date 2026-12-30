# Editorial decisions worth carrying from clean-14 into clean-15

**Use the installed TCS-writer framework for this revision and its review.** Start with the [writing skill](../.agents/skills/tcs-writer/tcs-writing/SKILL.md), its [assignment table](../.agents/skills/tcs-writer/tcs-writing/references/ROUTING.md), the applicable references and the individual role instructions. Follow the [project conventions](../AGENTS.md) and the [current brief](PROJECT-BRIEF.md). Use the named profiles and report which were actually used.

The previous full paper went through 75 revisions. Much of the work concerned what a reader should understand on first encountering a construction. The [old brief](../clean-14/PROJECT-BRIEF.md#voice-of-the-paper) captures these decisions across several sections following “Voice of the paper”. The new brief points specifically to the voice guidance. Some of the later decisions deserve to carry over too.

This is an editorial handoff. The historical decisions below come from the brief and review records. The proposed applications to this draft are recommendations for the writing team. Check the current files first, since the paper was still being written at the time of comparison. Keep improvements already in place.

## 1. Recover the examples that explain why a construction is needed

The [v69 revision](../clean-14/reviews/full-paper/overview-v69.md) shortened the overview at the author's request. The [v75 review](../clean-14/reviews/full-paper/overview-v75.md) explains what proved worth keeping. A reader should see the difficulty before learning the device that resolves it. The resulting overview took about two and a half pages. Treat that as evidence of how little space the examples need.

### Why take limits?

Keep the [current parity example](overview.tex) over the trivial base. At the first full level, distinguish agreement on any finite list of languages from agreement on the entire class. Any two distinct finite unary words can be distinguished by a length threshold. Yet for \(n\ge 2\) the even and odd words

\[
a^{n!},\qquad a^{n!+1}
\]

eventually agree on each fixed Boolean combination of thresholds. Both sequences converge under every morphism into a finite monoid by ultimate periodicity. Return to this pair when introducing powers in [Preliminaries](preliminaries.tex). It also explains why the successor power matters. Modulo \(d\), the factorial power erases the residue of a length and the successor power retains it.

This adapts the [old example](../clean-14/paper.tex#L278) to the new proof. The old example used a different base. In the new example the need for limits appears at the **full** level. At the first half-level a finite pair already witnesses inseparability.

### Why merge two copies?

The [old introduction to merge](../clean-14/paper.tex#L404) made the need for two children apparent in a few lines. Recover that calculation before the general rule in [the overview](overview.tex).

> Starting with the same letter or the empty word at every vertex, products and limits still give the same image everywhere. How can we obtain the images of \(\varepsilon\le_1 a\) over the trivial base when the morphism distinguishes the two words? Put the empty word at the root and at two copies of its child. Inserting \(a\) between the two empty words at the children gives one child carrying \(a\), with the root unchanged.

This also motivates multiplicities. Keep the separate example with \(ab,ba,acb,bca\). It explains a different difficulty, namely why two comparisons must share a word even when a common morphism identifies the two possible parents.

### Why is attachment difficult at a limit?

This is the most valuable example to recover. The [old overview](../clean-14/paper.tex#L497) expressed it with equations. The same phenomenon explains the new proof of [attachment by doubling](attachment.tex).

Take the finite and cofinite languages over \(\{a,b\}\) as base, and map each word to its set of letters. A finite word \(a^{n!}\) lies below only itself for \(\le_1\), since its singleton belongs to the base. Yet at \(h=a^\omega\) we have

\[
h\le_1 hbh.
\]

Indeed \(h\) and \(hbh\) are limits of words of unbounded length and agree on the base, as do their successor powers. Apply lifting with \(v=h\) and \(z=hbh\). Thus a leaf above the root can have image \(\{a,b\}\) at the limit although it cannot have that image at any of the approximating roots.

Place the phenomenon just before the appeal to Simon's theorem. Closedness lets us retain values along convergent sequences. It gives no way to obtain a newly available value from the approximants. That is the difficulty the proof must address. Check the example against the current lifting statement and keep its verification economical.

## 2. Preserve three ways into the paper

The [v33 plan](../clean-14/reviews/full-paper/plan-v33.md) records the author's request for a results-only abstract, an introduction in the authors' voice and a body readable starting at the preliminaries.

- Keep the LIPIcs title and nontechnical abstract as agreed. Retain the opening example that leads from reducing quantifier blocks to separation. Preserve the related-work amendment and the credit to Thomas Place.
- Give a fresh reader the paper starting at [Preliminaries](preliminaries.tex). Check that the reader can recover the direction of separation, the hypotheses on the base, the indexing of the levels, the logical convention and the objects to be computed without relying on the overview. Supply missing definitions once, with precise references where appropriate.
- Preserve the elementary development through finite automata, eventual agreement and simultaneous extraction of subsequences. The [v37 review](../clean-14/reviews/full-paper/sequences-v37.md) and [standing convention](../AGENTS.md) explain the intended prerequisites.

The [v42](../clean-14/reviews/full-paper/structure-v42.md) and [v52](../clean-14/reviews/full-paper/review-v52.md) revisions separated standard background proofs from the main argument. In v52 this saved a page under identical formatting while retaining all 41 statements. Consider moving the detailed prefix conversion and empty-word discussion out of [the introduction](introduction.tex). State the convention briefly in the preliminaries and give the justification in an appendix. Consider the same treatment for the standard proof that polynomial closure preserves quotienting lattices. Keep the particular closure properties and identities needed for lifting and cutting visible at their point of use. Preserve self-containment.

## 3. Keep the proof and the algorithms easy to locate

The [v56 architectural review](../clean-14/reviews/full-paper/architecture-v56.md) located a recurring difficulty at changes of goal. Readers could follow individual proofs while losing track of which theorem was being established. The [root languages theorem](roots.tex) is a good model in the new draft. It tells the reader where the construction, termination proof and two implications occur. Apply that standard to deferred proofs and section transitions throughout.

The [v66 algorithm review](../clean-14/reviews/full-paper/algorithms-v66.md) found that explicit procedures earned their space. The new paper already gives several executable descriptions. Assess whether numbering the existing procedures and making their inputs, returns and calls explicit would suffice. Avoid duplicating them in pseudocode and prose. A reader should be able to reconstruct the following route.

1. From the input automata, obtain the morphism and the comparison tree. Augment before reduction. Normalize the tree, handle the maps on it, and return the requested projections on the original vertices under the original morphism.
2. For [ordinary trees](ordinary.tex), identify the two recursive calls used to compute the automaton for \(L(t)\) and the reason each terminates. Explain why nonemptiness decides the reduced input. A word of \(L(t)\) may differ from the root of the recovered realization. Retain the example demonstrating this.
3. For [arbitrary trees](arbitrary.tex), identify what is enumerated, what each finite check computes, and what causes acceptance or rejection. The [finite replacement family](replacement.tex) enters the proof of termination. The algorithm need not compute it.
4. In [Applications](applications.tex), point to the exact results giving the half-level and Boolean-level decisions and covering. Keep uniformity in the level separate from the extra inputs required when the base varies.

## 4. Restore the author's diction

The [old notation and diction decisions](../clean-14/PROJECT-BRIEF.md#notation-and-diction) and [v48 language review](../clean-14/reviews/full-paper/language-v48.md) give unusually explicit guidance. At the time of comparison the new TeX sources contained 23 occurrences of “prescribed”, five forms of “record” and two occurrences of “data”. The final old paper contained none.

- Recover the exclusions of “data”, “record”, “designated” and “prescribe”, including inflections and derivatives. State the mathematical relationship directly. Often “given”, “fixed”, or simply the variable suffices.
- When a language is meant, call it a language. Express membership by containment or \(u\in\overline L\). Review the heading “Finite tests on words” and phrases such as “every test true of the first limit”. Retain “test whether” for an algorithmic check, “piecewise testable” and “pass to a subsequence”.
- Preserve the current notation where it serves the new proof. Distinguish an edge indexed by \(i\) from hierarchy level \(i-\tfrac12\), and a map \(t\in K_T\) from a projected realization.

## 5. Scope and review

The [frozen Paperman XII](../clean-13/audit-xii/augment-before-reducing/final/paperman-xii.tex) governs the mathematics. Retain the ordinary-tree stopping point, the Boolean extension, covering and the current hypotheses. Leave behind the earlier continuation equations, forward shortcuts, recursive image algorithms and page-one contents constraint. Verify any adapted example against XII. Keep the earlier manuscripts and the framework untouched.

Use the TCS-writer assignments for structure, exposition, language and full-paper review. In particular, collect the structural reconstruction before showing the proofs, then examine paragraph and environment roles. Ask the student to identify the first point where a construction lacks a purpose or where a choice of witnesses admits two readings. Have the scientific review check the examples, the scope of completeness and the distinction between effective procedures and existence arguments. Use one writer, recheck changed passages in the actual rendering, and keep the review record outside the paper.

Report which recommendations were adopted, which were already satisfied, and which were set aside with reasons. The goal is a reader who can explain why the next construction is needed and what the algorithm will compute before reading the proof that it works.
