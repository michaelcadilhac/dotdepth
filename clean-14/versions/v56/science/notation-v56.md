# Scientific preservation in v56

[Earlier paper](../versions/v55/paper.pdf) · [Revised source](../versions/v56/paper.tex) · [PDF](../versions/v56/paper.pdf) · [Language review](../reviews/full-paper/notation-v56.md)

The scientific author identified the dependencies in v55 and then checked the source diff, PDF text, selected rendered formulas and affected proofs. **The revision preserves the mathematics.** There was no new check of external publications.

- The Boolean base \(\mathcal B\) determines the equivalence \(\le_{\mathcal B}\) defining \(P\). Edge levels, positive half-levels \(\mathcal V_i\) and \(\Sigma_i[<]\) retain the index \(i\). Lemma 5.4 goes from \(\le_{\mathcal V}\) to \(\le_{\mathcal W}\) with \(\mathcal W=\operatorname{Pol}(\mathcal V)\).
- In Lemma 5.5 the lattice is \(\mathcal B\) at \(k=1\) and \(\operatorname{co}\mathcal V_{k-1}\) at \(k>1\). The first comparison uses the trace for \(p\) before the trace for \(m\). The higher comparison uses \((m,p)\). Success fixes the premise and output. The witnessing middle can change. The computation and recognizable supersets use joint induction on the terminating calls.
- Section 6 allows independent quotienting lattices \(\mathcal L_i\). The finite and cofinite example specializes \(\mathcal L_1\) locally. For \(r=n\), goodness requires absence of shortcuts throughout a class. For \(r>n\), induction at \(v\) needs this exclusion in \(R(v)\) alone. The restriction to \(T\), or to \(T^+\) while undoing an earlier merge, is preserved.
- For varying bases, either separation procedure and a morphism as in Lemma 4.2 suffice. Proposition 7.2 replaces the morphism by the exact idempotent count with separation by the base. The finite quotients in attainment are existential.
