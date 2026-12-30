# Final checks of v21

[Source](../../versions/v21/complete.tex) · [PDF](../../versions/v21/complete.pdf) · [Full readings of v20](readings-v20.md) · [Final scientific check](../../science/complete-v21.md) · [Build](build-v21.md)

The complete source diff from v20 consists of two wording changes. The same readers checked those passages with their surrounding text and uses. The scope of the independent student verdict is the complete isolated reading of v20 followed by this focused check. No proof step or formal statement changed. Only the rendered pages 8 and 14 differ.

## Disposition

1. [Substitution, p. 8](../../versions/v21/complete.tex#L763-L790). The power under discussion is now explicitly \(\pi(w)^{\omega+1}\) for a word \(w\) obtained by substitution. The required finite image of a factor supplied by a merge is the root entry of its premise. This addresses the language editor's ambiguity about the type of the product and the simplifier's suggestion about the role of the restriction. It gives the equality of finite images at [the start of the calculation](../../versions/v21/complete.tex#L830-L867) and the idempotence used in the shift.
2. [Extension of group bases, p. 14](../../versions/v21/complete.tex#L1414-L1431). Idempotents other than \(\varepsilon\) agree on the extension. This explicitly states the equivalence needed for the nonemptiness morphism. Membership at \(\varepsilon\) can be set independently, as used in the separation procedure immediately below.

## Verdicts

- **Scientist.** Both clarifications preserve the complete proof. All premises for an output have the same root entry. An empty word supplied by a merge forces that entry to be the unit. The singleton \(\{\varepsilon\}\) is clopen, so changing membership there preserves agreement elsewhere on closures.
- **Independent auditor.** The restriction supports both uses of recording, and the statement about the group extension is sufficient. The audit of the implemented product proof stands.
- **Independent student.** Acceptable for the intended reader. Both elements of the nonemptiness monoid are idempotent, yet a premise with root entry zero admits only \(\varepsilon\). The student traced the precise class through the proof on p. 9 and Example 3.8. On p. 14 the student checked \(a^\omega,b^\omega\) against \(\varepsilon\) for \(\mathcal G^+\) and the return to agreement on \(\mathcal G\) on p. 15. No new problem on reflow.
- **Adversarial reviewer.** Both statements and their uses pass. The proof and rendered continuations are intact.
- **Narrative readers.** The argument reader confirmed that each sentence now prepares its next use. The precision reader checked the specified root entry at the merge and the exact class of idempotents in the extension. Both passed independently.
- **Language editor.** Both ambiguities are resolved. No further change was requested.

No unresolved scientific or editorial objection was identified at this stage. The [architect’s placement recommendation](architect-sections-v21.md) is recorded separately. The author asked for the architect’s judgment, so no proof was moved.
