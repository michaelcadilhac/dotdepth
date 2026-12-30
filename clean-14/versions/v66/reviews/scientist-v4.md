# Structured note v4 · focused preservation check

**Outcome.** C1–C4 from the [v1 review](scientist-v1.md#open-clarifications) are resolved in v4. The algorithm retains all successful merge outputs. Both restrictions to nonempty products in Lemma 4.8 agree with its statement and subsequent use. No new issue arose in the changed passages or their dependencies.

I compared the entire source diff from the frozen v1 copy in the build directory to [structured.tex](../versions/v4/structured.tex), checked the affected arguments and read the corresponding passages on pp. 4–9 of [structured.pdf](../versions/v4/structured.pdf). Versions 2 and 3 were intermediate reflows. The v1 review supplies the comparison with Paperman V for the unchanged text.

| V4 file | SHA-256 |
| --- | --- |
| structured.tex | d79cfbb6a351da246014e1e40e01b77619d600d5df2f480626b93c3a4ef2273e |
| structured.pdf | cfcb7f3789dfc1f9a4bf03282a11ef7623cb97ae80239a16d031e628e54caae9 |

**C1. Separation and successful candidates, pp. 5–6, lines 527–594.** Section 3.2 now assumes either $\mathcal V$-separation or $\mathcal W_1$-separation before invoking Lemma 3.9. This supplies the dependency of Proposition 3.11 and agrees with Theorems 1.1 and 1.4 and Proposition 5.1. The instruction to retain a merge now appears with the enumeration. Every eligible edge and position, idempotent $p$ and entry $d$ satisfying $edf=d$ is still tried. Success means passing the applicable test below that instruction, either the level-one test or $(d,p)\in U(S')$ at higher levels. Every successful $\operatorname{merge}_{\rho,i}(p,d)$ contributes to $G_T$. The recursive calls and termination argument are unchanged.

**C2. The set of entries $R(u)$, p. 6, lines 603–614.** The formula now directly repeats the union from lines 216–219. Lemma 2.2 gives entrywise inclusion for bounded trees. Theorem 3.2 gives equality for the fresh edge of multiplicity one. Example 3.5 and the distinction in Proposition 4.4 between individual solvability and a single joint tuple are preserved.

**C3. The proposed rule, p. 4, lines 362–375.** Each of $T,S$ consists of one vertex in the example. Forgetting the profinite root after attachment asks for precisely the single-edge image pairs. Theorem 3.2 retains arbitrary bounded $T,S$.

**C4. Blocks and nonempty products, pp. 8–9, lines 805–866.** Both occurrences of $U\cup (UU)\cup (UCU)$ retain the same piece $U$ at the two ends. The decomposition starts from a nonempty product over $L$, hence has a first factor. The compact set is formed from products of at least one block and at most as many blocks as pieces. This covers $L^+$ and its closure without requiring the unit to have the fixed tuple $t$. Lemma 4.9 continues to use this conclusion for higher arity.

Both versions have ten pages and 1,004 source lines. The source grew from 45,061 to 45,179 bytes. This focused comparison leaves the six labelled sketches and the [complete-proof checks](../science/paperman-v-eeb8153.md#deferred-justifications-and-checks) open. It includes no proof audit or external verification.
