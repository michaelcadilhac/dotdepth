# Complete proof v15 · focused scientific verification

**Verdict.** The [v14 verification](complete-v14.md) carries forward. The hypotheses, claims, proof dependencies, algorithm and termination argument are unchanged. I found no new mathematical obligation in the eight source edits or their downstream uses.

| Frozen item | SHA-256 |
| --- | --- |
| [Source](../versions/v15/complete.tex) | 36e900c7c553e820e8ddfe501f721b8ef0709b41b1834888470af1d21d90a23e |
| [PDF](../versions/v15/complete.pdf) | e807d2b216ce5f01878a9ae95e44043204ab3ee78b43cef04e5dd8f00dace9b8 |

- [Preview before Lemma 1.7](../versions/v15/complete.tex#L219-L233). Either separation test gives two points agreeing on the Boolean base by Lemma 1.2 and $\mathcal V\subseteq\mathcal W_1$. The neighborhoods cover the roots of the entire idempotent premise and the proposed middle. Applying (2) separately with empty contexts gives genuine roots with equal $(\omega+1)$-powers in $P$. [Lemma 3.7](../versions/v15/complete.tex#L664-L752) realizes the proposed output from that premise, allowing the middle to change. The preview correctly reserves agreement on the base for the initial points.
- [Recursive comparison](../versions/v15/complete.tex#L583-L607). The dual inclusion and complementation give the forward implication $h\le_k z\Rightarrow z\le_{k-1}h$ for $k>1$. This explains the order $(m,p)$. The converse construction still uses attainment and $q=rzh$. All calls, including those for substitution, are retained.
- [Substitution](../versions/v15/complete.tex#L792-L822). The same premise occurs at $v'_j$ and $h_j$, so [Lemma 2.5](../versions/v15/complete.tex#L454-L484) gives $g_j$ at $v'_jh_j$. This choice precedes the contexts. The successive replacements and single limiting subsequence preserve (2).
- [Lemmas 4.8 and 4.9](../versions/v15/complete.tex#L1124-L1234). Condition (3) at $h$ holds throughout $V$ for every indicated multiplicity. This gives $R(v),R(c)\subseteq R(h)$ and $D_r(v)\subseteq D_r(h)$ where needed. The shortcut exclusions in goodness still range over the full $\alpha$-class. Lemma 4.9 constructs $V$ by intersection with that class. Recognition gives $\beta^{-1}(c)\subseteq V$, hence $L^+\subseteq V$, with the original center $h$.
- [Corollary 5.4](../versions/v15/complete.tex#L1378-L1405). Computing a complete finite list with recognizers is the [audited presentation](audit-v13.md#examples-uniformity-and-applications). It supplies the joint morphism, the finite separation test and the atoms for the join. The group-base procedure still needs to return only decision answers.

The two other edits bind the empty union to its value on p. 1 and the reminder to its formula on p. 8. I compared all 15 rendered pages and inspected the changed pages 1–3, 6–9, 11–12 and 14. The reflow preserves formulas, proof continuations and Example 3.8. All 47 labels remain in order and references resolve. Only the clarification in Lemma 4.8 changes the text of a formal statement.
