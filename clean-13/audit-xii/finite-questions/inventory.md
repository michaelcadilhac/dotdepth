# Paperman XII · Finite lists of questions

This continues the [inventory for §§1–7](../root-languages/inventory.md) and the [terminology decisions](../projections/review/author-decisions.md). The [brief](PROJECT-BRIEF.md) fixes the scope of §8. The [scientific record](science.md) justifies [the list construction](proposals/Q.md) and [finite replacement for single trees](proposals/direct.md).

## Definitions and uses in §8

| Introduced | Type and purpose | First use and consequences |
| --- | --- | --- |
| Definition 3.1, §6.1 | A map $t\in K_T$ can stand for its labelled tree. A target is normalized, rooted at zero and subject to the bounds of §4 for the augmented $\mu$. | Traversals uses arbitrary maps on these targets. The decision tests reduced lifts. The full maps retained in §6.1 give the output on the original vertices under the input morphism, as used in the applications. |
| §§6.1, 6.4, 6.6 | $L_n(t)$ is the original depth-$n$ language. The recursion of §6.6 computes $r(f)$ for a tree map $f$ from an ordinary source. The rank proves termination of that recursion. | Rejection uses emptiness at depth $n$. In the converse each $f$ uses its own depth $r(f)$ in Theorem 6.3. Section 7 still computes $r(\mathrm{id}_T)$ for ordinary trees. |
| §§6.2–6.3 and Finite lists of questions | A question is an ordered pair $(p,q_b)$ at $j=1$ or a single $q_b$ at $j>1$. The finite list $E$ can be empty. | Use every level-$j$ vertex of $S$, including its root. Enumerate across targets, with all choices of orders, positions, matchings, $p^2=p$ on the duplicated premise $P$ and $m\in K_S$. No witness $h$ is needed. |
| Finite lists of questions | $P_E(t)\subseteq A^*$ is the language computed at $t$ for fixed $E$. The subscript distinguishes it from the premise tree $P$. | Exact membership of every question admits the entire premise language as a generator language for $g$. The only recursive calls compute $P_E(p)$. Duplicating a tree already present at the root consumes one unit of its unused multiplicity. Lemma 6.5 supplies the automaton, including the unit. |
| Definition 8.2 and Checking the list and the input | $q\preceq s$ requires a tree map $\varphi$ preserving values and weakly decreasing the costs strictly above each vertex level. | For a single $q$ search for $q\preceq s$ with $P_E(s)\ne\varnothing$, allowing $s=q$. This finite search applies also to the input independently of its occurrence in $E$. A pair uses inseparability of $P_E(p)$ from $P_E(q_b)$ in that order by the supplied class. |
| Lemma 8.3, using §§6.2–6.3 and 6.6 | Assume every question in $E$ satisfies its condition. For every target, even unreduced, $w\in\overline{P_E(t)}$ gives a root satisfying (1) with $w$ for the projection $t\circ f$ on the ordinary source. | The initial $v\in X$ comes from $f^+$ at $w$. Each affected child uses $v_a\in X$ for the entire duplicated source. At level one the two closure witnesses may vary with $b$. At higher levels $\varphi\circ\psi_a$ keeps the source paths and the strict decrease in root rank. Traversals and pullback give soundness for the input test. |
| Finite replacement and Lemmas 8.4–8.5 | A condition of length $n$ at $x$ fixes the first $n$ coordinates of §2. The higher part $\tau_a$ of §6.3 retains $a$ at its inherited level and all higher branches there. | Lemma 8.5 takes a finite list generated **at** $x$ under one condition. Lemma 8.4 at a positive level takes one replacement generated **above** $u$. Its proof selects finitely many conditions together for all $y\ge_i v$ with $v$ agreeing sufficiently far with $u$. Attach entire trees from strict successors before joining higher parts from equivalent representatives. |
| Corollary 8.6 and Lemma 8.7 | $F$ is a finite family of generated maps on trees rooted at zero. The proof chooses $B$ bounding sizes of individual subtrees attached at their roots. | The sufficient $E$ consists precisely of questions from merges into bounded targets with $p^2=p$, $h^2=h$, $p\in D_P(h)$ and $m\in D_S(\uparrow_j h)$ for the same $h$. Leastness restricts generation only on bounded targets. The pair check uses §6.5 at $h,z$ with $h\le_1 z$. Singles and every generated input have replacements in $F$. |

At stage $n$ the algorithm rejects on emptiness of $L_n(t)$. Otherwise it checks the $n$-th list and the input. For fixed base, $k$ and augmented $\mu$, Lemma 8.7 gives one list sufficient for all reduced lifts that are projected realizations. The coordinate lengths, representatives, $F$, $B$ and witnesses of generation occur only in the proof. This supersedes the previous inventory's entries for the modified update and the finite table.

## First revision

The [first source](round-1/paperman-xii.tex) has SHA-256 0fb02bd2a4ffedf69739fdb6d5f14cc7bb34d97a4c9dd1260a5ac8caf8610d66. The source through Traversals, Definition 8.2 and the text from the proof of Theorem 1.1 to the end agree byte for byte with the [baseline](baseline/paperman-xii.tex). All 141 internal references have unique targets among 55 labels. From the §8 heading up to the proof of Theorem 1.1, the source grew from 1,809 to 2,363 whitespace-separated tokens. The added text gives the list computation and its checks, the rank induction, finite choices at the two kinds of roots and the leastness argument.

## Second revision

The [second source](round-2/paperman-xii.tex) has SHA-256 26b10fe3ba16f01490aeae138a85c91928527435e95c8d143aefbf19fc593a87. The [nine changed lines](round-2/changes.diff) bring the same span to 2,479 whitespace-separated tokens.

* Lines 546 and 561 recall the normalized targets rooted at zero and the roles of $P,p,m,S,g$ before listing questions.
* Lines 571, 582 and 589 explain why the size and multiplicity bounds leave finitely many targets, place the input instruction with the two checks and connect the cost inequalities to the rank decrease. Line 600 recalls the duplicated source, the map to the premise and the branch map.
* Lines 612 and 655 keep the choice of $B$ in the existence proof. The enumeration needs no such bound. Line 627 compares the root costs separately at vacated and retained levels.

## Third revision

The [third source](round-3/paperman-xii.tex) has SHA-256 97bbb7f9f5a96f2f718aeb27db2f104898fde6ae3be04abfc8e9e418f1a4bb97. The [changes from the second revision](round-3/changes.diff) clarify the common size bound at line 571, the use of a single $E$ at line 582, the witness $\varphi$ at line 589 and the role of finite replacement in proving existence at line 612. The same span has 2,499 whitespace-separated tokens.

## Final wording

The [final source](final/paperman-xii.tex) has SHA-256 f7518d49e9e7290a39c9c4ebdee0758dba522f999f1a5d07d795fa20df803faa. The [only change](final/changes.diff) shortens line 661 by 36 characters to keep the end of the leastness argument together. The restriction on generation still applies only to bounded targets. The same span has 2,493 whitespace-separated tokens. The second, third and final revisions each have 144 internal references with unique targets among 55 labels. Sections 1–7, Traversals, Replacement and the final applications remain identical to the baseline.
