# Joint Blondin–Pérez reading, round 8

**Accept for precision and economy.** I read the release source 42aa97df in order, including the examples, proofs, algorithm and extension. I compared both rendered editions through their respective bibliographies. I used the opening of the local article as the writing sample and checked attributions against the local records. I found no mathematical barrier.

## Revised convention

At lines 100–180 the failure on \(a,ab\) motivates the question about blocks. Adjacent marks then explain the move from \(A^+\) to \(A^*\). The footnote works in both directions. When \(\varepsilon\in X\), negation after dropping the empty initial block exchanges the two inputs and leaves \(j-1\) blocks for \(j>1\). The guard before negating back handles the empty word. At \(j=1\) only the universal language can contain it. Proposition 44 (p. 19) keeps possibly empty intervals throughout the induction and merges prefixes only on the nonempty whole word. Membership uses \(A^+\setminus X\). The cited level \(5/2\) alone now supplies the three-block case.

The simultaneous family in Theorem 7 and Algorithm 1 lies in \(\Sigma_j\) on \(A^*\). Lines 1628–1665 and 2375–2396 use the constants at \(\Pi_0\) and otherwise reverse the comparison in \(\Sigma_{i-1}\). The single occurrence \((m,\downarrow t)\) keeps the whole old value above the same middle word. At lines 2816–2819 and 3021–3043 the extension replaces both classes and retains the forward base comparison. Example 50 checks out with \(011\) and \(000\).

## Worked check and editions

In Examples 2, 15 and 25, \(aa,bb\) force separate maximal sets \(\{0,aba\},\{0,bab\}\) at image zero. I enumerated the 18 reachable states of \((\mu,q)\). For the state of \(aab\), only \(aa\) has image zero and supplies the larger set \(\{0,aba\}\). The two minimal test sets over zero are \(q(aa),q(bb)\), yielding \(L_{aa}\cup L_{bb}\), disjoint from \(\{ab,ba\}\). On nonempty binary words one sentence is \(\exists x\exists y\,(x<y\land(\mathbf a(x)\leftrightarrow\mathbf a(y)))\).

One pre-existing editorial point concerns the shorter reading copy. Lines 487–488 (p. 4 left) announce the group extension, while this copy ends after the proof of Theorem 1. If it circulates separately, “The full paper also asks how to start the recursion with languages recognized by finite groups” would identify where to look.

I checked the sole change in 68745de0 (p. 18 left, both editions) and confirm that Section IX instantiates (22) with \(Q_n\), \(t=(p(e),F)\) and \(S=\mathsf I(\mu)\), while Section X correctly replaces (22) by (26) using \(\mathcal V_j\) and requiring both witnesses to agree with \(\varepsilon\) on \(\mathcal G\).

I accept both edits in 6e63b5bb. On p. 7, Example 2 rules out a single word of image zero below both targets. On p. 14, naming the value monoid \(H\) before choosing \(H'\subseteq H\) makes the later exclusion of \(H\setminus J_e\) unambiguous.
