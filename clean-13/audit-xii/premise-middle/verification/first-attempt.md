# Independent verification before proof disclosure

The auditor received the [prerequisites](prerequisites.tex) and the following mathematical task, without the draft, proposed proof, earlier findings or other reviews.

Take a finite set $E$ of pairs $(p,m)$ with $p=p^2$ on a target $P$ having at least two immediate copies of the tree $S$ of $m$. For every target, take the least family of languages closed under unit, diagonal letters, products and the rule
\[
 \frac{(p,m)\in E\qquad p=(s,e,e')\qquad w\in P_E(p)}{w\in P_E(s,eme')}
\]
for all choices as in Definition 4.1. Apply the comparison tests to every pair and level-$j$ vertex $b$ of $S$ under fixed choices from $p,m,b$. At $j=1$ require inseparability of $P_E(p)$ from $P_E(q_b)$ by the supplied class. Above level one require some $q_b\preceq s$ with $P_E(s)$ nonempty. Test the input $t$ by the same replacement condition. Are all checks computable and sound even for unreduced inputs? Does one set suffice for all generated inputs at fixed parameters? Does enumeration with the original negative test decide projected realizations of reduced lifts?

The auditor independently recovered the automaton construction. Since calls for a fixed finite set reach only premises in that set and duplication increases tree size, recursion terminates. In the rank induction, composing the map for the branch with the replacement preserves the same source and weakly decreases each local cost. This leaves the composite strictly below the parent. Traversals then handles unreduced maps and pullback handles the input.

For completeness the auditor chose a common bound on immediate root-subtree sizes in the finite replacement family, then all pairs on bounded premises witnessed at a common idempotent. Duplication preserves the bound. Descending induction on size within the finite family using the generating products proves persistence there. At level one both witnesses are on bounded targets. Above level one the comparison may exceed the bound, and the family provides a replacement, as for the input. The auditor recovered rejection at the depth of a failing ordinary source map. The delivered proof instead uses leastness for persistence, checked separately in the [integration record](../README.md).
