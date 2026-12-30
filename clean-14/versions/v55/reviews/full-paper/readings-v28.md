# Independent readings of full paper v28

[Source](../../versions/v28/paper.tex) · [24-page rendering](../../versions/v28/paper.pdf) · [Plan](plan-v28.md) · [Developmental consultation](opening-v28.md)

Source SHA-256 2cd92a33453e4994929bc1422c87fdb4ee19695538c17b34974dab19b52f6d23. PDF SHA-256 5914f7938d3e41d004b4cb4eb617f3811665f8fdc6acc11c0bbab3ed544a8ae3. The two narrative readers received the same audience and manuscript in separate fresh contexts. They returned their findings independently. We combined the reports only after the readings. Source checks are [separate](sources-v28.md).

## Argument reader

The reading covered the entire text and all rendered pages, checking the statements separately against the overview, diagram, illustrations, proof and conclusion. The proof was recoverable. Three transitions in its explanation needed revision.

* On p. 2 the example with two pairs shows the loss of a common witness, but a single pair suffices for separation. Explain why a computation for one pair will need more. Concatenation over a common idempotent is one instance. A covering example alone does not explain this need.
* On p. 3 the reversal to the preceding half-level yields a weaker comparison. The equality \(e(emf)f=emf\) explains the final image but cannot by itself make the new middle available. Preview the idempotent power and the interior copy missed by all marks. Name the information preserved by the approximation at level one. Motivate recording idempotents on p. 7 by the later need to append a merge root.
* On pp. 16–19 distinguish the entries supplied together from the independently available middle. The two ends of a block will be constrained to \(F\). In §4.3 explain that the finite class can contain an idempotent at which the merge becomes possible. The original approximating points need not acquire solutions.

Keep the opening reversal question, the one-edge and covering distinction, the unfolding diagram, Examples 3.3 and 3.8 and the split into \(r=n\) and \(r>n\). Reduce immediate questions where a distinction does the same work. The effect of the extra factor in \(s^{\omega+1}\) can be seen with length residues. State the data used in §5 as requirements of the procedure.

## Precision reader

The reading covered the whole source and all pages. The reader identified three issues, corroborated independently by the [scientist](../../science/paper-v28.md).

* At the end of the abstract the output of the computation should be the possible finite images. It does not select or manipulate arbitrary profinite witnesses.
* A local split alone cannot keep all targets distinct. The reader tested two steps \(0\to1\) and \(1\to0\) under addition modulo two with \(F=\{0\}\) and \(B\) the whole group. Splitting gives targets \(0,1,1,0\). The original list violates the required exclusion. Explain the exclusion between different equations as well as the one within a split. Keep the stronger condition in \(B\) before the split and its consequence in \(F\) afterwards.
* In §3.4 a substituted language lies in \(A^*\). Its closure covers profinite merge roots by the premise condition and inductive coverage. Lemma 2.5 is used to recover an output from another premise root. The later proof already separates the two steps.

Additional local recommendations were to name the finite tuple on which idempotence is imposed, choose \(\mu(a)\ne1\) for the non-diagonal example, use the existing base-test coordinates of \(P\) in Proposition 5.2, state the positive modulus convention and distinguish sufficient data from general necessity in the conclusion. Keep the distinctions in Lemma 3.7, the two suffixes in §3.4 and the locations of exclusions and idempotents in §4.

## Scientific reading

The [scientific report](../../science/paper-v28.md) checks the full argument against v27, the new explanations and the sources. It requires the closure correction above and recommends using inverse images of an open cover for compactness of a continuous image. No lemma or proof mechanism has to change.

## Architect

The architect approved the order after checking the full implementation of the reconstruction. The shared-witness example, whole-tuple subsequence and finite-word version of the index work with the independent proof of attainment. Explain coordinatewise multiplication and what the index controls in the overview, restrict the equal-powers statement before Lemma 3.5 to edge level one, and correct the two directions in §3.4. Watch the break within Definition 4.5 on pp. 17–18 and the isolated reference on p. 24 after reflow.

## Independent mathematical auditor

After the [independent challenges](plan-v28.md) the auditor checked pp. 1–2, 6–8 and the uniformity discussion against the [source record](sources-v28.md). Both implications pass. The representation by finite monoid coordinates is independent of the finiteness argument. For the historical comparison distinguish Place's own rank tests from the passage to a different syntactic convention for an arbitrary fixed sentence. The domain, empty word and potential change of rank are treated correctly. No additional review of the external papers was claimed.

## Language editor

The editor read the entire manuscript and PDF in isolation after the scientific and narrative readings. Keep the example-led prose, the genuine reversal question and the emphasis on the same premise and root. The main recommendations concern types and quantifiers.

* Say the two lists can suggest a common witness where none exists. Describe each implication from parent to child as holding at the limit. Two copies of a child subtree rooted at \(v_1,v_2\) have images \(e,f\) in one idempotent tuple at \(h\). Insert a third copy rooted at \(z\) with image \(m\) and concatenate the three vertex by vertex.
* Write “restrict the product to its image” at lines 508, 623, 741 and 1508. At lines 1072–76, 1156, 1214, 1257 and 1264 use \(k=1\) and \(k>1\) for the branches of the comparison. “Level one” already denotes the Boolean level. For a genuine merge neither class separates the traces. Either procedure suffices in the converse. Correct §3.4 as above.
* In §4, \(t\) records the images at the vertices of the old unfolded tree. In the products lemma compactness gives one cut with \(v'\) passing every test passed by \(v\) and \(w'\) every test passed by \(w\). No point passes all tests.
* In §5 allow varying patterns in the definition of piecewise testability. For each \(i\in I\) use \(b_i\) once, including all required summands from \(F_i\) in this first occurrence. Further copies of \(b_i\) may be added freely. This avoids unexplained “base” and “periods” here. Keep positive moduli and qualify the uniformity claim.

## Decisions for the writer

Adopt the local repairs above. Retain the mathematical results, arguments, section order, applications, examples, citations, notation and diagrams. Keep the opening question and both goals of the overview. They can be stated directly if that saves the immediate answers. Use a single substantive question in §4.2. Preserve the historical comparison, specifying Place’s own rank tests and Figure 7. Explain the finite images as automaton transformations multiplied in reading order, making the first uses of monoid, morphism and concatenation of profinite words intelligible. The scientist checked the following points for the proposed explanations.

1. Before the three-language example, multiplication above a common root gives \(h^2=h,\ h\le_k v_1,v_2\Rightarrow h\le_k v_1v_2\) by compatibility. The example illustrates loss of a common witness only. Do not assume \(ab\) is idempotent.
2. Preview the key step of §3.3 without introducing all its notation. Changing one occurrence in an idempotent power first preserves the implication for unmarked factors. For \(k>1\) this uses reversal. At \(k=1\) equality of the powers gives \(\pi(h)=\pi(q)\) after the change, without assuming \(v\le_{\mathcal L}z\). Among \(s+3\) copies and \(s\) marks an unmarked interior copy permits this replacement. The comparison lifts to marked products since \(q=hqh\). Keep the same output and allow a changed middle. The \(n!+1\) answers are preserved jointly over all base tests, with a threshold per test. For length modulo \(d\) these powers preserve the residue for \(n\ge d\). Replace the aperiodicity aside with this example.
3. At \(h=\varepsilon\) the unit tuple supplies entries in \(F=\{1\}\) and middles come from \(B=R(\varepsilon)\), with \(FBF=B\). A nonunit middle permits two positions because \(|K|\ge2\). For later blocks \(F\) bounds the two ends. Near the introduction of finite precision, explain that particular blocks in §4.4 permit the use of an idempotent in their class. An arbitrary class need not contain one. Remind the reader what \(\mathcal V_k\) denotes in the products lemma.
4. The topology of \(P\) gives the finite union of basic clopens in Proposition 5.2 directly, by compactness. Their traces on words are finite Boolean combinations of base tests.
