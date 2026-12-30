# Paperman XII, §8. Finite choices for the positive answer

Use §§1–7 of revision 85551905, Traversals and Definition 8.2. Fix \(k\) and the augmented \(\mu\). We identify \(s\in K_T\) with its labelled tree. Targets are normalized, rooted at zero, within the generation bounds and possibly unreduced.

**Rejection.** For a reduced lift \(t\), reject as soon as \(L_n(t)=\varnothing\) in §6 without changes. A projected reduced lift is generated, hence excluded from rejection by Theorem 6.3. Conversely, if all these languages are nonempty, for each ordinary map \(f\) of Traversals take a word at depth \(r(f)\). The theorem gives a realization with projection \(t\circ f\), so Traversals gives one with projection \(t\).

## Q. List the questions of §6.4

At level one we compare two root languages. Above level one the comparison with the premise is already an edge of \(q_b\). Thus the questions on which a merge depends are
\[
   (p,q_b)\quad(j=1),\qquad q_b\quad(j>1)
\]
for each level-\(j\) vertex \(b\) of the middle. Choose a finite list \(E\) of such questions to answer affirmatively. We can enumerate the lists directly from the finite data of merges.

Compute \(P_E(t)\) for any \(t\) by the product construction of §6.4. Keep the letters and unit. A merge contributes all of \(P_E(p)\) precisely when **every one of its questions is listed**. The only recursive calls duplicate an existing root subtree. The sum of unused multiplicities over the distinct types present falls by one, so every requested language is regular and computable.

Duplicating a root subtree leaves the largest size of an immediate root subtree unchanged, and forming \(C_b\) at level one cannot increase it. At higher levels \(q_b\) may acquire a new child carrying the premise. This is where the check on a listed question allows a replacement.

* For a pair \((p,q)\), check that \(P_E(p)\) is inseparable from \(P_E(q)\) by the supplied class.
* For a single \(q\), check whether \(P_E(s)\ne\varnothing\) for some \(q\preceq s\). The search is finite by Definition 8.2.

Apply the single-assignment test also to the input \(t\).

At stage \(n=1,2,\ldots\) make the negative test at depth \(n\) and try the next finite list in an effective enumeration. Accept when the data pass their checks and the input passes its test. We show below that every acceptance is sound and that one list works simultaneously for all reduced positive inputs. This suffices for termination without testing whether a list is universal. Return all projected realizations by normalization, reduction, lifts and restriction as in §§6–7. The applications to separation and covering are unchanged.

**Soundness.** Suppose all listed answers pass. For every target, even unreduced, every \(w\in\overline{P_E(t)}\) and every map \(f\) of Theorem 6.3 we obtain a realization with projection \(t\circ f\) and root satisfying (1) with \(w\). This root can differ from \(w\). Repeat the rank induction of §6.6 without the depth parameter. For a merge, \(f^+\) at the word read from \(P_E(p)\) supplies the initial premise root. At level one the listed pair gives the two closure witnesses as before, separately for each \(b\). Apply induction at these witnesses to \(f^+\) and \(\psi_a\), respectively, for each affected child \(a\) with \(f(a)=b\). The premise witness may differ from the word read. For an affected child \(a\) with \(f(a)=b\) at a higher level take a word in the chosen \(P_E(s)\) and apply induction to \(\varphi\circ\psi_a\), where \(\varphi\) witnesses \(q_b\preceq s\). Postcomposition leaves every source path unchanged and cannot increase any rank by the cost inequalities and induction down the levels. Thus the strict decrease for \(\psi_a\) persists, and
\[
 s\circ\varphi\circ\psi_a=q_b\circ\psi_a.
\]
Restoring the moved branches gives \(z_a\le_{j-1}v_a\) with \(v_a\) a root for the entire duplicated source. Combining branches, products and simultaneous limits are unchanged. Thus by Traversals every \(s\) with \(P_E(s)\ne\varnothing\) is a projected realization. Pulling back along a replacement gives the assertion for \(t\).

**Existence.** By [finite replacement](direct.md) there is a finite family of generated assignments such that every generated \(q\) satisfies \(q\preceq s\) for some member \(s\). For this proof alone fix \(B\) large enough to include this family among the trees whose immediate root subtrees have size at most \(B\). Call these zero-root trees bounded. There are finitely many by the multiplicity bounds. List the questions of every merge of Definition 4.1 with witnesses \(h,p,m\) and bounded conclusion tree. Only finitely many distinct questions arise, even though some higher \(q_b\) may lie outside the bound.

On bounded zero-root trees, \(t\in D_T(u)\) implies \(u\in\overline{P_E(t)}\). Indeed, among the original pairs of generation on those trees retain only the ones satisfying this condition, leaving all other trees unchanged. The resulting subfamily is closed under the rules of §4.1. At a bounded conclusion, assembly is impossible, and letters, unit, products and limits preserve the condition. Each merge has a bounded premise and its questions were listed, so \(P_E(p)\subseteq P_E(g)\). Leastness gives the assertion.

By §6.5 each \(q_b\) is generated at some \(z\ge_j h\). At level one both trees are bounded, so \(h,z\) witness inseparability for either oracle. At higher levels \(q_b\) has a bounded generated replacement, whose language is therefore nonempty. The same holds for every generated input, hence for every projected reduced lift.

