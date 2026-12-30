## M. List pairs of premises and middles

Choose a finite set \(E\) of pairs \((p,m)\) with \(p^2=p\) on a premise tree having at least two copies of the tree of \(m\) as immediate subtrees. Its attachment level \(j\) is the root level of \(m\). Compute \(P_E(t)\) as in Q, now allowing a merge exactly when \((p,m)\in E\). For each listed pair check the questions for the level-\(j\) vertices \(b\) of the middle by the two tests in Q. Choose the orders and survivors in §6.3 as functions of \(p,m,b\) alone. The choices of which two copies to merge and how to order the output affect the product generator but do not affect these questions, by the fixed conventions in §6.3. In particular they do not call for any extra guesses. Apply the single-assignment test of Q to the input.

The soundness proof is identical. For existence list precisely the pairs from actual merges into bounded trees. Again these merges are all allowed, and the same bounded persistence and generation of the \(q_b\) prove all checks and acceptance of every generated input.

