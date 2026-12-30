# Which formulations help a first-year reader?

I read the complete f manuscript in order, then compared the relevant sequence arguments in src/main.tex. The SHA-256 prefixes were 276295fa1aaf and 43df34e56550, respectively. Page numbers refer to the single-column f rendering. This is a comparative reading using the student and writer criteria. I knew which alternatives I was testing, so this is separate from a fresh acceptance review.

**My preference is to keep the tuple model, explain closedness with witnesses, and use the greatest-set description followed by the proposed equivalence for (8).** The question I keep asking as I read is which objects have to occur at the same word. This decides most of the choices below.

## Limits and finite morphisms

- **Profinite words, p. 9.** Keep the tuple of eventual images and simultaneous realizability on any finite list of coordinates. In src, lines 452–525, I had to distinguish a sequence, its class, and a sequence of classes before seeing why the last sequence has a limit. In f I can choose a finite word matching the first \(n\) images of the proposed limit. This is exactly the operation needed again for refinement on pp. 15–16 and splitting on p. 19. Borrow the concrete step from src, lines 1764–1776, if expanding the diagonal proof. The \(n\)th term of the \(n\)th nested subsequence eventually agrees on each fixed coordinate.
- **Closed preorder and graph, pp. 9–10, 12.** I would spell out the implication in src, lines 573–576, and call it closedness. If \(u_n\leq_{\mathcal V}v_n\), \(u_n\to u\) and \(v_n\to v\), then \(u\leq_{\mathcal V}v\). A separating regular language at the limit separates all sufficiently late pairs. Likewise for a fixed \(l\), if \(l\in R(u_n)\) for every \(n\), then \(l\in R(u)\). This is the meaning I need when the text later says a graph is closed. Keep “continuous” for multiplication and morphisms that commute with limits. On p. 11, \(D(a^{n!})=\{1\}\) eventually while \(D(a^\omega)=M\). A claim that the set-valued function into the finite powerset is continuous would rule out the very example that motivates the proof.
- **Projection, pp. 11, 13, 16.** Show the missing witness once, as in src, lines 2357–2374. For \(u_n\to u\) and \(m\in D(u_n)\), choose \(v_n\) above \(u_n\) of image \(m\). Take a subsequence \(v_{n_k}\to v\). Then \(u_{n_k}\to u\), so \(u\leq_{\mathcal W}v\) and \(\hat\mu(v)=m\). This proves the projection is closed and explains the promise on p. 5. Each \(m\) can use its own subsequence. For the next uses, cite this argument with \(m\in S(v_n)\) in place of fixed image, or state once that projecting a closed set in these compact products preserves closedness. “Compact projection over \(z\)” alone on p. 13 makes me stop to identify the omitted witness. A readable alternative is “For fixed \(t,m\), pass to a convergent subsequence of the witnesses \(z\) in (10).” Include the compactness hypothesis in any general projection statement.
- **Closed submonoids, pp. 12–18.** Keep \([B]\) and “least closed submonoid” together with the explicit construction on p. 12. First take finite products, including the unit, then limits of these products. This tells me which approximants I may choose in the forest proof and why limits add no finite value on p. 22. Repeating “closed under products and limits” throughout would obscure the unit and the difference between the generators and \([B]\). In §2 the finite-subcover proof is also worth keeping. It applies to both compact separation and the set of factorizations without enumerating morphisms twice.

## A relation that keeps the old value

On pp. 4–5, the two words \(aa,bb\) of image \(0\) can witness \(aba,bab\) separately. No single first word witnesses both. This made “common first witness” and “above” useful terms. The same distinction is the test for the three alternatives on p. 13.

1. **The two inclusions in f.** I can point to one side to recover witnesses and the other to obtain a pair. This is convenient in the proof on p. 21. But the inclusion of sets of pairs makes me unpack several types before I can see what the algorithm can ask.
2. **Greatest member alone.** This is the clearest way to state the goal. For each word \(u\) and value \(l\), the family \(\{F\mid(l,F)\in C(u)\}\) is empty if \(l\notin R(u)\). Otherwise its greatest member under inclusion is \(D_{\mathcal W}^S(u)\). “Empty” applies to the family. If \(l\in R(u)\) and \(D_{\mathcal W}^S(u)=\varnothing\), the family must be \(\{\varnothing\}\). A union of the available sets would also lose the requirement that the greatest set actually occur.
3. **Greatest member in prose, followed by a test for \(J\).** I prefer this version. Abbreviating \(D_{\mathcal W}^S(u)\) by \(D(u)\) here, for each \(u,l\) and every \(J\subseteq H\) the test is

   \[
   \exists F\;[(l,F)\in C(u)\ \land\ J\subseteq F]
      \quad\Longleftrightarrow\quad
   l\in R(u)\ \land\ J\subseteq D(u).
   \]

   From the prose, choose \(F=D(u)\) for the reverse implication. Every available \(F\) is contained in \(D(u)\) and requires \(l\in R(u)\), giving the forward implication. Conversely \(J=\varnothing\) tests whether any pair with this \(l\) occurs, taking \(J=F\) bounds each actual pair, and \(J=D(u)\) forces the greatest member when \(l\in R(u)\). The requested \(J\) need only be contained in an available set. It can be absent from the family itself. For example, at \(aa\) on p. 25 the set \(\{0,aba\}\) suffices for \(J=\{aba\}\).

I would keep “collects \(S\) above \(R\)” as a short reference to the whole specification when rounds are copied in §5.4. The order becomes easier to remember if the first use says “keep \(l\in R(u)\) and collect the values of \(S\) above that same \(u\).” If the name is dropped, use this wording at the reversal. Replace the references to the left and right inclusions on pp. 13–14 with the corresponding claims about available pairs and the greatest member. On p. 14, Theorem 16 first gives some \(G\supseteq D(u)\) for a given old value. One also needs the bound \(G\subseteq D(u)\) to conclude equality and the projection into \(R(u)\) to exclude spurious old values.

### How the proposed (8) reads at its uses

| Passage in f | Instantiation and what I learn |
| --- | --- |
| First insertion question, p. 13 | Use \(u=z,\ l=m,\ J=\{(s,F)\}\) at level \(i-1\). Call the existential set \(K\) to avoid reusing \(F\). A pair \((m,K)\in C(z)\) with \((s,F)\in K\) says precisely that \(\hat\mu(z)=m\) and one \(h\) above \(z\) has both image \(s\) and \(F\in P_n(h)\). The example \(a^4,a^\omega\) on p. 12 explains why the whole pair is the single item requested. |
| Recursive call, p. 23 | The roles have reversed. Keep \(m\in S(z)\), collect \(Q\) above \(z\), and take \(J=\{t\}\). Existentially quantify \(z\) to obtain (17). This explains why the finite output of the recursive call suffices. It also explains why computing a separate table for each of \(Q,S\) would miss the comparison of the two witnesses. |
| Group case, p. 29 | Use the same singleton at level \(i-1\), now restricting \(z\equiv_{\mathcal G}\varepsilon\) by the empty-word separation test for \((m,K)\). The witness \(h\) above \(z\) then agrees with it on \(\mathcal G\). The comparison \(\delta_t\preceq\delta_m\) still comes from the values. Equation (8) alone does not check it. At level one we test the two occurrences independently. |
| Output, pp. 24–25, 30 | For the ordinary output use \(R=S=\mathsf I(\mu)\), \(l=s\), \(J\subseteq M\) arbitrary at a fixed \(u\), then quantify \(u\). This gives precisely the subsets printed for each occurring pair, and keeps the two outputs for image \(0\) separate. For \(\theta=(\mu,\delta)\) take subsets in its image monoid and then project. Equivalently output every \(J\subseteq\pi(G)\) by choosing, for each member of \(J\), a preimage in that same \(G\). |

## Other names and formulas

| Passage in f | Reading preference |
| --- | --- |
| “Call \(D(u)\) the full support at \(u\)” on p. 4 | Drop this definition. “The images above \(u\)” already says what I should compute. Use “the values of \(S\) above \(u\)” once relations appear. Keep the decorated \(D_{\mathcal W}^S\) where two levels or relations compete. On p. 17 the two facts \(Q(w)=Q(v_x)\) and \(D(w)\subseteq D(v_x)\) are particularly clear. |
| “Carries” on pp. 1, 7, 12, 16, 29 | Use “obtained at” in the abstract. On p. 12 I read first \(F\in P_1(a^\omega)\) and then \((s,F)\in S(z')\). The type changes without a change of verb. Use membership for both. On p. 29 write that \(w\in K_r\) need not imply \(r\in R(w)\). |
| “Factorization property” on pp. 10, 12, 19 | Keep (7), including \(1\in S(\varepsilon)\), and the explanation of splitting at **each** cut. A submonoid gives just \(S(u)S(v)\subseteq S(uv)\). The opposite inclusion is the work of §5.2. “Splitting a value after a round” would distinguish this step from splitting the word above a product on p. 10. |
| “A sound coordinate stays sound” on p. 13 | State \(F\subseteq D_{\mathcal W}^S(u)\) whenever \((l,F)\in Q(u)\) and refer to this inclusion. In the copied round on p. 21 specify \(S,i\) for the old coordinate and \(T,k\) for the new one. In the power proof on p. 23 explicitly use \(F\subseteq D_{\mathcal W}^S(h^{\omega-1})\) and \(F\subseteq D_{\mathcal W}^S(h^\omega)\) to get the two witnesses. Keep the hypothesis on input instructions visible in Theorem 25. |
| Strict insertion on pp. 13, 15–16, 22, 28–29 | Use one phrase for \(t[\{m\}]\ne t\), equivalently \(F\subsetneq F[\{m\}]\). It means that this set grows, even if the enlarged set was already obtained by another insertion. On p. 12 insertion of \(g\) enlarges \(\{1,g^2\}\) to \(M\) although \(M\) is already available. The distinction matters in the proof with \(d(F)\). Drop “strict update” as a second name. |
| “Reserved coordinate” on pp. 28–29 | Say “the \(\delta\)-coordinate of \(t\)” or “the image \(\hat\delta(h)=\delta_t\)”. Retain the condition that it lies outside every set coordinate. An \(\varepsilon\)-transition can stand for insertion at \(h^\omega\) because both have group image \(1\). Their \(\delta\)-images may differ. Read the image to compare from the value. |
| Rounds and termination on pp. 18–24 | Keep “round”, “stable under insertion”, “outer round” and “safe”. They distinguish a single simultaneous step from a fixed point, the list from its nested arguments, and ordinary termination from termination after adding lower-index safe rounds. The example \(X^rYX^r\) makes the distinction between the last two claims worth learning. |

## Follow-up comparison of I with F

I checked the changed arguments in I (TeX 8676a92ce425, PDF 871ab5b0e0a1) against F, including the rendered equation and its uses. This follow-up concerns those choices only.

**I is clearer.** On p. 13 both formulations of Lemma 13, their proof and the first test fit together. I can see why the request is for one pair \(J=\{(s,F)\}\), why \(K\) may be larger, and why one word must realize the pair. On pp. 23 and 29 “\(S\) at the first word and \(Q\) above it” tells me the direction immediately. The singleton test precedes quantification over \(z\) on p. 23 and the extra group test on p. 29. On p. 25 the substitution \(J=F\) explains the output for arbitrary subsets. These uses persuade me to drop “collects”.

One local loss occurs on p. 21. Lemma 23 says “satisfies (8) with” a list of substitutions, seven pages after the previous reference. I would state the result there in words. At each \(u\) the first coordinate is always \(\hat\alpha(u)\), and the greatest second coordinate under inclusion is \(D_{\mathcal W}^T(u)\). The proof can then refer to (8). In the proof “preserves this last bound” would be clearer as “each resulting set remains contained in \(D_{\mathcal W}^T(u)\) by (11).”

Keep “factorization property” as defined in revision I. It picks out exactly the hard inclusion in (7), and §5.2 recalls the split at the specified cut. Dropping strictness from (10) also works better. On p. 15 a new triple forces strict growth. On p. 17 an unchanged set needs no refinement because the old triple is already present. Even the extra empty transitions on p. 29 have the required group image by the same idempotent witness.

The shorter proofs help. The argument for a common subsequence on p. 19 applies both to the two cuts and to the final limit. Keeping the marked letter in Lemma 8 gives \(v=xay\) immediately on p. 20. Preserving \(Q(u)\) for one fixed \(u\) on pp. 16–17 explains exactly why the bound proved after enlargement suffices. On p. 29 testing the same separating language against \(K_r\) and \(X_r\) gets directly to (21). I found no missing implication in these shortcuts.

## Local check of the trial revision

Both reminders resolve my comparative concerns. The proof of Theorem 16 recalls how \([B]\) is generated and what \(G\) must contain. I can see why preserving \(Q(u)\) suffices and why only the original \(Q\) needs (11) for equality. Lemma 23 states both coordinates before citing (8), and its proof names the bound \(D_{\mathcal W}^T(u)\) that persists. Neither passage requires a lookup to understand its goal. I checked only trial source 3fc6ec3b2b9b, lines 1305–1318 and 1625–1645, without the PDF.
