# Structured note v6 · focused scientific recheck

I compared the full source diff against [frozen v5](../versions/v5/structured.tex) and checked the four changes on PDF pages 5, 6 and 8. The two pending clarifications in the [v5 review](scientist-v5.md) are resolved. No change to a mathematical claim or dependency was found.

| File | SHA-256 |
| --- | --- |
| structured.tex | 4f8359562db84b0f302d3d1fc40769b8fd307028d8ba5a155ea64e6372d8eaa4 |
| structured.pdf | ed685f2c872a5eb17b5c4c066c73dcc56a4da801d027e7272dcc4514a6b8396e |

- **Lemma 3.7, lines 517–521.** The reminder identifies the projection $L$ of lines 239–243. It retains the left flank and all untouched entries. Thus $Lg=g$ and equal root entries still permit the final insertion used in Lemma 2.2(2).
- **Lemma 3.9, lines 568–592.** The candidate $p$ is idempotent in $K_{T^+}$, with adjacent flanks $e,f$ on the level-one edge. The candidate $d\in K_S$ must satisfy $edf=d$. Lemma 3.1 still supplies an actual merge from (2) under that condition. Both separation tests keep the same direction.
- **Proposition 4.4, lines 761–769.** The existential choice of one tuple at $u$ precedes the requirement for every equation, with no uniqueness claim. The joint induction and the specialization $n=1$ remain valid as stated.
- **Transition to §4.4, lines 865–866.** Naming $R$ identifies precisely what may gain entries at a limit. Example 3.8 illustrates this possibility as detailed in the v5 review. The limit argument still uses generation of rooted pairs.

Both PDFs have ten pages. This recheck leaves the five labelled sketches, full proof audit and external verification pending.
