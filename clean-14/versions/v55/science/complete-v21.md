# Complete proof v21 · final scientific check

**Verdict.** Both clarifications are accurate. The frozen manuscript meets the researcher complete-proof standard. I found no new gap or change to the hypotheses, algorithm, conclusions or applications.

| Frozen item | SHA-256 |
| --- | --- |
| [Source](../versions/v21/complete.tex) | 55649403e47af3109f48c462159a91def696024c185e0c5f8b4f1a5388071061 |
| [PDF](../versions/v21/complete.pdf) | 7cc0584e5c6c34575ea370a9e5e09db8b635d15efdff9db7b4d25b49f555c6d2 |

The hashes match the active files. The full diff against [v20](complete-v20.md) contains only the two edits below. All 30 statement blocks and 47 labels are unchanged, and the references resolve. A raster comparison of all 15 pages showed changes only on pp. 8 and 14. I inspected both pages. The formulas, page continuations and scopes of the claims are intact.

**[Substitution, p. 8](../versions/v21/complete.tex#L761-L795).** The power $\pi(w)^{\omega+1}$ is taken for the substituted word $w\in A^*$. The sequence of symbols still has product $t\in K_T$. Each merge contribution separately enforces $\mu(w_j)=p_0=(g_j)_0$, so multiple contributions to the same symbol are consistent. An empty merge factor requires $p_0=1_M$. The empty sequence has no condition to meet, and a diagonal letter needs no idempotence hypothesis. [Recovery and multiplication](../versions/v21/complete.tex#L810-L875) use this same root entry to match the finite images of both products and its idempotence for the rotated comparison. The two guarantees and passage to the closure are preserved.

**[Group extensions, p. 14](../versions/v21/complete.tex#L1414-L1431).** All idempotents have identity image in every finite group. Each extension language agrees with a group language away from $\varepsilon$. Since $\{\varepsilon\}$ is clopen and [closure respects finite Boolean operations](../versions/v21/complete.tex#L87-L94), their closures also agree there. Thus all idempotent profinite words other than $\varepsilon$ agree on $\mathcal G^+$. Recording nonemptiness gives the implication of Lemma 1.7, so [lifting](../versions/v21/complete.tex#L263-L272) gives finite idempotent index. The separation test still treats $\varepsilon$ independently. Transfer applies to both rows of Corollary 5.3.

The [prior dependencies and external verification limits](complete-v20.md#consequences-and-limits-of-this-check) carry over.
