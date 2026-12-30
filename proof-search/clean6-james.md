# James on the deletion proposal

**Adopt deletion for the separation proof.** Against clean-6 H I retain A for structure and raise conceptual economy from A− to A. I expect A for exposition if the first computation precedes the trees. This grades a proposal. The applications and ordinary round bound survive. The [brief](../archive/clean-6/brief.md) also asks for exact occurrences after arbitrary prescribed rounds. The new theorem concerns simultaneous least closure. Retain the former result separately if that scope stands.

The opening earns its question at [lines 114–127](../archive/clean-6/main.tex#L114). Keep the last letter, the incompatible witnesses for $aba,bab$ and the word theorem. My first detour is [§1.3](../archive/clean-6/main.tex#L395), where the reader expecting a computation gets the forest proof before the first comparison. Keep one compression argument there. Move the counting details to the proof. In [§3](../archive/clean-6/main.tex#L950) the reader has just learned why $(s,F)$ matters and must suddenly reason about three arbitrary relations. Replace that passage with the following question.

> To insert into $F$, we first have to obtain $F$. Could that require an earlier insertion into $F$ itself? A strict insertion decreases the number of distinct right products, and multiplication can never increase it again. We may therefore forbid that insertion while looking for its premise.

Forbid it on this coordinate only. Keep the coordinate. Now compute with the [cyclic example](../archive/clean-6/main.tex#L874). Put $p=(g,\{g\})$, $e=p^4=(1,\{1\})$. To insert $g$ into $\{1\}$ at level two, seek $(g,K)$ with $e\in K$ at level one. The old coordinate still gives $p^3$ by multiplication. Insert it into the new unit set $\{e\}$ at level one. Both tests use letter products or the unit. Then

$$
 (g,\{p\})(1,\{e,p^3\})=(g,\{p,e\}).
$$

This gives $(1,\{1,g\})$ in the original call, with $z=a$ and $h=a^4$. Show a second reversal at level three before drawing the tree. Its branches record the old set at the lower word and the new set sought above that same word. One morphism suffices.

**Contents after preliminaries**

3. Computing occurrences by deletion and reversal · The first two reversals · The finite recursion · Why it terminates
4. Why the recursion computes the right pairs · Deletion preserves every premise · Adding a set at the same word · From occurrences to common witnesses
5. Why the greatest set occurs · Cutting products · Lifting letters and insertions · Preserving stability at one word · Bounding products of preimages at limits
6. From common witnesses to separating sentences
7. Group bases and the comparison at the empty word

In §4 state [identity (1)](clean6-intrinsic-search.md) once and immediately use its one-edge and singleton cases. Prove correctness conditional on that identity before §5. The algorithm returns occurrences anywhere and takes subsets only at the end. The morphism preserving stability at one word enters only in §5, where existence suffices.
