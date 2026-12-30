# Paperman XII · The argument of §6

[Reviewed TeX](../premise-middle/final/paperman-xii.tex#L346) · [PDF, pp. 6–10](../premise-middle/final/paperman-xii.pdf#page=6) · [All 26 standalone paragraphs](paragraphs.md) · [Independent readings and a distinguishing example](readings.md)

**Recommendation.** Keep the order of the main proof steps after the current §6.1. Divide §6.1 at the point where the input reduction ends and the approximation problem begins. State exactly what nonemptiness of an approximation will buy before introducing a tree map. Extract three results from the prose or from longer proofs, because each is used again in §8.

The manuscript and its PDF are unchanged. References to existing mathematics use the current numbering. The seven headings proposed below illustrate the new numbering.

## What §6 proves

For a reduced $t$ the earlier results already tell us precisely when a word $u$ is a possible root. The condition is $t\in D_T(u)$. We need to decide whether **any** such root exists. The graph of $D_T$ describes the witnesses but supplies no finite test for existence.

The central idea is to compute one decreasing sequence of regular languages for $t$ and to measure how much of a realization nonemptiness forces at each depth. **The language depends on the target. The required depth depends on what we ask to recover.**

| Given | Computed | Guarantee | Where the current paper pays for it |
|---|---|---|---|
| A bounded target $T$, any $t\in K_T$ and a depth $n$ | $L_n(t)$ | Every $u$ generating $t$ belongs to $\overline{L_n(t)}$. | Definition in §6.4, algorithm and monotonicity in Lemma 6.5, induction in §6.5. |
| An ordinary normalized source with root level zero and a tree map $f:U\to T$ | $r(f)$ | For $n\ge r(f)$, any $w\in\overline{L_n(t)}$ yields a realization of $U$ projecting to $t\circ f$. Its root $x$ satisfies (1) for all contexts. | Branches and comparisons in §§6.2–6.3, depth calculation, strict decrease and recovery in §6.6. |

The two implications run in different directions. A genuine merge has a common generating idempotent. Each approximation admits other finite choices too. Recovery constructs a suitable root $x$, which can differ from $w$. The theorem makes no claim that the intersection of the closures is the set of generating roots.

For ordinary $T$, one takes $f=\mathrm{id}_T$. For a reduced lift the single nonemptiness test at that depth is exact. For general $T$, Lemma 8.1 uses **every** such map, each at its own depth. This gives rejection if a language becomes empty. The other half of §8 supplies finite evidence of acceptance. The theorem promises no uniform stopping depth over the maps.

## Proposed order

| New heading | What the reader should have at the end |
|---|---|
| **6.1 Reduction to one projection** | Normalize once, reduce each map, augment the morphism and test its lifts. Give the finite output convention and the qualifications on the base. Retain Lemma 6.2 and its proof here. |
| **6.2 What the root languages decide** | The reduced-root equivalence, ordinary sources, tree maps and pullback, then the two numbered assertions of the current Theorem 6.3. Give the identity-map consequence and locate both proofs. |
| **6.3 Combining branches at a merge** | The common-root difficulty, the finite data that can actually be enumerated and the duplicated premise. Lemma 6.4 explains why separate branch witnesses suffice, even with a prescribed initial premise root. |
| **6.4 Comparing a branch with the premise** | Define the target $q_b$ from $p,m,b$ alone. Then construct the map for each child $a$ and prove what a realization on its source supplies. |
| **6.5 Computing the root languages** | A recursive definition of $L_n(t)$ and the automaton proof of effectiveness and decrease. Each call uses the preceding depth. |
| **6.6 Generated roots persist** | Prove the comparison-generation lemma once. Deduce assertion (i) by induction on depth. |
| **6.7 Computing a sufficient depth and recovering realizations** | Define the recursive computation of $r(f)$. State and prove strict decrease. Finish assertion (ii) by induction on that same rank. |

This gives the reduction and the central theorem separate headings. One reviewer preferred to state the theorem under $(*)$ and prove augmentation afterwards. I would finish the reduction first. Then $M$, $K_S$ and both bounds have their final meanings at the theorem, which can lead straight into its proof. Only a short reason for $(*)$ belongs with augmentation. The proof will insert idempotent factors into products and must control their effect on agreement on the base for level-one lifting. The choice and multiplication of those factors belong with Lemma 6.4.

## Suggested passages

These are local proposals for the next revision. They illustrate what moves and what stays. They do not replace the source.

**From the reduced input to tree maps.** After taking one lift and fixing the product morphism, the following can replace the transition and the long preview.

> By Lemma 4.2 and Corollary 4.7, the possible roots of a realization with reduced projection $t$ are exactly the $u$ such that $t\in D_T(u)$. We shall compute decreasing regular languages whose closures contain all these roots.
>
> For an ordinary tree $T$, nonemptiness at a computable depth will already give a realization with projection $t$. For a tree with bidirected edges we shall recover one ordinary tree at a time. For instance, we can follow a bidirected edge back and forth along an ordinary path, prescribing at each step the value of $t$ at the vertex reached. The required depth will depend on the path, while the languages will be the same.
>
> **Definition (Tree maps).** Regard an ordinary $i$-edge as a downward arrow and a bidirected one as two opposite arrows. A tree map $f:U\to T$ preserves vertex levels and sends each $i$-arrow to a possibly empty directed $i$-path with the prescribed endpoints in order.
>
> Thus a level-zero root maps to the root, and only an edge whose endpoints have equal levels can collapse. By reflexivity and transitivity, any realization $\xi$ of $T$ with projection $t$ gives a realization $\xi\circ f$ of $U$ with projection $t\circ f$. Lemma 8.1 proves the converse when we require such a realization for every ordinary normalized source rooted at zero.

The path is a special case of the traversal observation already in the note. Any ordinary source can branch. Keep the theorem immediately after this passage, with arbitrary $t$ on targets within the generation bounds and unrestricted source multiplicities. Explain that merge premises can be unreduced. The definition of a tree map itself must continue to allow positive roots.

**At the end of the theorem.** Use the proposed subsection numbers and label the assertions in the theorem.

> For ordinary $T$ and reduced $t$, take $f=\mathrm{id}_T$. Then $t$ is a projected realization iff $L_{r(f)}(t)$ is nonempty. The root $x$ in (ii) may differ from $w$. We need (1) in empty contexts for lifting and in arbitrary contexts for products.
>
> We prove the theorem in the remainder of this section. The witnesses needed to recover one branch determine the comparisons in §§6.3–6.4. We compute the languages in §6.5 and prove (i) in §6.6. Section 6.7 computes the depth and proves (ii).

**At the start of the merge argument.**

> Definition 4.1 uses one idempotent $h$ both to generate the premise and to compare it with the middle. Testing the branches separately may give a different premise root for each branch. We first show how to combine the resulting realizations.
>
> Fix the two trees, positions, orders and matching of unchanged subtrees as in Definition 4.1. Choose any idempotent $p=(s,e,e')\in K_P$ and any $m\in K_S$, and put $g=(s,eme')$. We impose no generation condition on these choices.

Here $T,S,P$ and the attachment level must be introduced as in [397–401](../premise-middle/final/paperman-xii.tex#L397). Retain the construction of $f^+$ and the precise statement of Lemma 6.4. In the proof, lifting uses each pair $(v_a,z_a)$ separately. The product $v\prod_a v_a^\omega$ preserves (1) with the initial $v$. It need not replace each $v_a$ in the separate comparisons.

## Which arguments deserve statements

The criterion is whether a later inference needs the result with its own hypotheses. Three do. The following statements use the existing notation and have proofs already in the note.

1. **Recovery on a branch** ([437–451](../premise-middle/final/paperman-xii.tex#L437)). For each affected child $a$ with $b=f(a)$ we can construct $\psi_a$ into the tree of $q_b$. Its ordinary source is $U_a$ with its root reset to zero and, for $j>1$, with $U^+$ joined as in the construction, keeping every moved source copy. A realization with projection $q_b\circ\psi_a$ gives a realization of $U_a$ with projection $m\circ f|_{U_a}$ at $z_a$. For $j>1$ it also gives $v_a\in X$ with $z_a\le_{j-1}v_a$. This is the input to both [522](../premise-middle/final/paperman-xii.tex#L522) and [612](../premise-middle/final/paperman-xii.tex#L612). At $j=1$ the separate inseparability test supplies the comparison.
2. **Generation of the comparisons** ([480–484](../premise-middle/final/paperman-xii.tex#L480)). Given a merge of Definition 4.1 at $h$, for every level-$j$ vertex $b$ of $S$ there is $z\ge_j h$ such that $q_b$ is generated at $z$. The same assertion serves the depth induction at [486](../premise-middle/final/paperman-xii.tex#L486) and the proof about $P_E$ at [671](../premise-middle/final/paperman-xii.tex#L671). It is independent of both language constructions. It cannot be inferred from a realization of the comparison, which may be unreduced.
3. **Decrease under the recursive calls** ([490–513](../premise-middle/final/paperman-xii.tex#L490)). The root rank is well-founded and strictly decreases from $f$ to $f^+$ and to every $\psi_a$. Thus the finite recursion for $r(f)$ terminates, and the recovery induction is legitimate. The same strict decrease is needed at [612](../premise-middle/final/paperman-xii.tex#L612) after postcomposition by a replacement map. Prove the additional weak decrease for replacement in §8, where replacement is defined.

The first two claims separate two different properties of $q_b$. One goes from an ordinary source realization to branch witnesses. The other goes from a genuine merge to generation at a specified kind of root. The present equivalence for the **whole target** at [446](../premise-middle/final/paperman-xii.tex#L446) supplies neither implication. Retain its explanation of why the lower subtrees can move, at the point where the source subtrees are restored. The progression reader wanted this explanation preserved. The precision reader and scientist identified the correct place to use it.

For the remaining paragraphs, ordinary prose can carry brief setup, consequences and transitions. Use definitions for the comparison and recursive languages, retain the existing automaton and combination proofs, and leave the short pullback argument next to the definition. The [paragraph inventory](paragraphs.md) assigns a place to each passage.

## Scope and procedure

The installed framework was TCS-writer revision 32a693f. I used mathematical-structure for a statement-only reconstruction, mathematical-exposition for independent progression and precision readings, and the tcs-writing routing and expert-note criteria. The named profiles were two separate tcs_argument instances, tcs_precision, a fresh tcs_student and the continuing tcs_scientist. There were no substitutions. The [reading record](readings.md) distinguishes the first account from the later checks and gives the finite example for the ambiguity in the update. No manuscript revision, new proof search or whole-paper certification was undertaken.

