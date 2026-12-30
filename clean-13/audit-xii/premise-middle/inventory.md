# Paperman XII · Premises and middles in §8

The [brief](PROJECT-BRIEF.md) fixes the scope of this expert note. [M](verification/M.md) and the [scientific argument](science.md) supersede the entries for questions and lists $E$ in the [prior inventory](../finite-questions/inventory.md). The [inventory for §§1–7](../root-languages/inventory.md) and the [author's terminology decisions](../projections/review/author-decisions.md) still apply.

## Definitions and uses

| Introduced | Type and purpose | First use and dependencies |
| --- | --- | --- |
| Definitions 3.1, 3.4 and §6.1 | Each $t\in K_T$ denotes a labelled tree. Targets are normalized, rooted at zero and subject to the multiplicity bounds of §4 for the augmented $\mu$. | The decision tests reduced lifts. Premises, conclusions, comparison trees and replacements can be unreduced. Traversals and Lemma 8.3 apply to all target maps. |
| §§6.2–6.3 and Premises and middles | $E$ is a finite set of ordered pairs $(p,m)$ of labelled trees, possibly empty. The premise $p=p^2\in K_P$ has at least two ordinary copies of the ordered tree $S$ at its root. The middle $m\in K_S$ has root level $j\ge1$. | Enumerate across all targets without generation witnesses. For each ordered choice of distinct copies, their restrictions $e,e'$ flank $m$. The other labels $s$ follow the matching of unchanged vertices. Every conclusion order and matching of §6.2 is allowed, so the pair need not determine $g=(s,eme')$. |
| Premises and middles | The languages $P_E(t)\subseteq A^*$ form the least family closed under unit, diagonal letter, product on a common target and merge. A merge with $(p,m)\in E$ carries each $w\in P_E(p)$ to $P_E(g)$. | Paths in the automaton of Lemma 6.5 give products of letters and merge conclusions, including the empty product. Only the premise languages require recursion. Each duplication consumes one unused copy of an existing shape at the root. |
| §6.3 and Checking $E$ and the input | Compute $q_b$ for every level-$j$ vertex $b$ of $S$, including the root. Orders and survivors in §6.3 depend only on $p,m,b$. | The same $q_b$ serves every conclusion of this pair. At level one test inseparability of $P_E(p)$ from $P_E(q_b)$ in this order by the supplied class. At higher levels the comparison with the premise is already an edge of $q_b$. |
| Definition 8.2 and Checking $E$ and the input | A witness $\varphi$ for $q\preceq s$ is a tree map preserving values and weakly decreasing costs at indices strictly above each vertex level. | Find some $s$ with $q\preceq s$ and $P_E(s)\ne\varnothing$ for each higher $q=q_b$ and independently for $q=t$, even for empty $E$. Both searches have level-zero roots and allow the identity. |
| §§6.4 and 6.6, Rejection and Decision procedure | At stage $n\ge1$ the original $L_n(t)$ gives rejection on emptiness. Otherwise use the $n$th $E$ for all checks and the input condition. | Each ordinary source in Traversals can use its own depth $r(f)$ for the converse. The depth recursion and its rank are unchanged. Theorem 3.2 retains each full map with a successful lift and restricts it to the original vertices under the input morphism. |
| Lemma 8.3 | Under the checks on $E$, each $w\in\overline{P_E(t)}$ gives a realization with projection $t\circ f$ and a root satisfying (1) with $w$. | The rank induction of §6.6 first uses $f^+$ at the premise word even if no child is affected. At level one both additional closure witnesses can vary with $b$. Above it, $\varphi\circ\psi_a$ retains the source paths and the strict rank decrease. Lemma 6.4, products and simultaneous limits give the assertion, then Traversals and pullback give soundness. |
| Lemmas 8.4–8.5 and Corollary 8.6 | The finite lists of higher parts generated at a word and the common replacement generated above a word yield a finite family $F$ at level zero. | The lists used here remain local to the proof of finite replacement. Every generated target map has a replacement in $F$. |
| Lemma 8.7 | Choose $B$ bounding each immediate subtree at the roots of trees in $F$. Take all enumerated pairs on bounded $P$ with $p\in D_P(h)$ and $m\in D_S(\uparrow_j h)$ for the same $h=h^2$. | A merge into a bounded target has a bounded premise and its pair belongs to $E$. Restricting generation only on bounded targets gives persistence by leastness before any checks. Section 6.5 at each pair and each $b$ gives $z\ge_j h$. Use $h,z$ at level one and $F$ for higher comparisons and every generated input. Neither $B$, $F$ nor generation witnesses enter the algorithm. |

## First revision

The [baseline](baseline/paperman-xii.tex) has SHA-256 f7518d49e9e7290a39c9c4ebdee0758dba522f999f1a5d07d795fa20df803faa. The [first revision](round-1/paperman-xii.tex) has SHA-256 e897fb3a9f1798e4bbca22d1b5c32849979db14b3f5ffc55cf72d88c6b0edd05.

The revised source has 142 internal references with unique destinations among 55 labels. The labels for Lemmas 8.3 and 8.7 now refer to acceptance and sufficiency. The text through Rejection, Definition 8.2, Lemmas 8.4–8.5 through the proof of Corollary 8.6 and the text from the proof of Theorem 1.1 to the end match the baseline byte for byte. From the §8 heading up to the proof of Theorem 1.1, the source grew from 2,493 to 2,534 whitespace-separated tokens. The new displays give the four rules and the text distinguishes the choices of conclusions from the construction of $q_b$.

## Final wording

The [final source](final/paperman-xii.tex) has SHA-256 337d3082a378b765a8ba6062e7ccf3bf34257f5e4206a0e66ae158ed6f249c19. The [four changes](final/changes.diff) keep the same definitions and dependencies.

* Line 577 links the comparisons of §6.4 to the languages $P_E$. The fixed choices in §6.3 let the same comparison serve every choice of flanks.
* Line 590 recalls the level and tree of $b$ at the checks.
* Line 663 shortens the choice of $B$ and $E$ in Lemma 8.7. Both generation conditions still use the same idempotent $h$. The paragraph ends on [page 13](final/paperman-xii.pdf#page=13).
* Line 669 identifies $g$ as the conclusion of the merge giving the inclusion of languages.

All 143 internal references resolve among the same 55 labels. The same span of §8 now has 2,546 whitespace-separated tokens.
