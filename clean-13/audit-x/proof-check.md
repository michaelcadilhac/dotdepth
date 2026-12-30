# Paperman X · Scientific record

[Project brief and baseline hashes](README.md) · [Paperman IX](../paperman-ix.tex) · [IX review history](../audit-ix/proof-check.md)

## Scope and status

The construction below was checked against the working IX source at `b55438ce…` and the proposed separation of the two decisions in `sharedroad.tex` at `42ca3922…`. The working IX adds two clarifications to [archived revision 13](../paperman-ix-archive/13/paperman-ix.tex). The induction in §3 ranges over all old trees and sources. The last paragraph of §6 chooses the round and initial set separately for each map. Both quantifiers matter in X.

**Scientific check complete.** The two decisions in [Paperman X](../paperman-x.tex) follow from the argument below. The [draft check](#written-draft) and [final check](#final-check) identify the revisions examined and the changes verified. No scientific objection remains in this expert-note review.

## What carries over

For a fixed quotienting Boolean algebra $\mathcal V$ over a finite alphabet, assume the quotient $P$ has finitely many idempotents and separation is given for $\mathcal V$ or $W_1$. The objective remains the set of all projected realizations for any comparison tree and finite morphism, uniformly in $k\ge1$. IX §1 supplies the language preorders, the separation criterion, the finite augmentation and the two lifting hypotheses. Keep the extra coordinate for varying bases, or the exact idempotent count with base separation.

Use IX §§2–3 for normalization, generation and simultaneous attainment. For each original labelling by the augmented image copy labels to new parents and remove identical labelled sibling branches bottom-up. On this reduced tree realizability and generation coincide. A branch type $S$ has at most $N=|M^{V(S)}|$ copies per parent there. Generation and the tests allow $N^2$. The ordinary trees serving as **sources of maps** have unrestricted multiplicities. After testing, restore duplicates, restrict to original vertices and project each coordinate. This also covers nonsurjective input morphisms.

## A prescribed number of rounds

Use the formal merges, substitution languages and comparisons of IX §4. First test $L_q(E)\ne\varnothing$ at $j>1$ for the comparison $q$ itself. At $j=1$ retain inseparability of $L_p(E)$ from $L_q(E)$ for the supplied class. Test every level-$j$ vertex of the middle. The query for $t$ asks whether $L_t(E)\ne\varnothing$.

One dependency step includes all merges into the tree of each language read by a test or query **and** into every tree obtained by successive allowed root duplications. This finite list suffices even in the presence of cycles among tests. Substitution itself visits only trees with fewer unused copies of existing root types. Thus each language depends on finitely many merges and grows with $E$. Inseparability and nonemptiness are both preserved under enlargement.

Let the query have distance zero. For $n\ge1$ start with every merge at distance at most $n$. Form $E_{r+1}$ by retaining the members of $E_r$ passing on $E_r$. For any other initial family $F$, every survivor after $r$ deletions from $F$ at distance at most $n-r$ lies in $E_r$. This holds initially. At the next step all dependencies of a merge at distance at most $n-r-1$ lie within $n-r$, so monotonicity gives the assertion. Hence the query survives round $n$ for some finite initial set iff it survives for this particular finite set. Round $n$ reads $E_{n-1}$.

For a generated query let $F$ be the set of all formal merges with actual witnesses, possibly infinitely many. For each $s\in D_T(u)$ we have $u\in\overline{L_s(F)}$. Apply the product description of IX §3, inducting on unused root multiplicities to substitute the premise at the same source for each actual merge. Every member of $F$ passes on $F$. Indeed, at a middle representative $z\ge_j h$, deletion supplies the higher part and the whole branch of its block is permitted at $z$. For $j>1$ we have $z\equiv_{j-1}h$. All moved lower branches are still permitted, as is the remaining premise on the new $(j-1)$-edge. Removing identical moved copies allows attainment to append these branches at $z$. Thus $q$ is generated there. At level one $h\le_1 z$ also gives agreement on the base, so the two closure witnesses work with either oracle. Applying the distance argument to this $F$ proves survival for every finite number of rounds without computing $F$.

## An effective threshold for one map

Fix the augmented monoid and $k$. For a level-preserving map $f:U\to T$ from an ordinary tree as in IX §4, compute $r(f)$ independent of $t$ and $E_0$. For $r\ge r(f)$ and every $w\in\overline{L_t(E_r)}$ the required realization of $t\circ f$ has root $x$ with

$$
\pi((uxv)^{\omega+1})=\pi((uwv)^{\omega+1})\qquad\text{for all }u,v.
$$

Use IX §6 from “Rank” through “A common root”. Enumerate all formal merges into $T$. For each, form the one premise map $f^+$ duplicating **all** source branches over the merged branch. For every such occurrence form its middle map into the corresponding comparison. These are finite constructions on trees and labels. They require no decision about actual witnesses.

* At level $j$ duplication preserves the maximum sorted path list and strictly lowers the cost at the root of the target. This holds even if no source branch meets the merged branch.
* Each middle path at $j$ omits the old root term. For $j>1$ the list at $j-1$ replaces the old root term with the smaller middle term and, on a nontrivial path, the smaller premise term. Redirection to an identical retained branch preserves all higher costs there. At each lower level only the root term decreases. The ranks are computed on source paths with costs at their images.

Consequently $R_1$ strictly decreases on every recursive call. Take one plus the maximum of these thresholds, using zero for the empty maximum. Finite branching and the well-order in IX §6 give termination. A merge in $E_r$ passed on $E_{r-1}$, precisely where the recursive calls apply. Products use the same map and the two-sided context identity, so incur no further call.

All premise roots belong to one set $H$ realizing the same $p\circ f^+$. For $j>1$ recover a root in $H$ by reattaching the lower branches using equivalence below $j-1$. For $j=1$ use the two closure witnesses and the context identity with empty contexts. The product of the root for $w$ with the idempotent powers of the premise roots for all occurrences gives a single root. IX §6 proves that each insertion preserves the identity using the augmented morphism. This is why separate premise realizations for individual branches alone would be insufficient.

For an ordinary reduced target take $f=\mathrm{id}_T$ and run $r(f)+1$ rounds. Generation gives survival. The threshold applied to any word of $L_t(E_{r(f)})$ proves the converse. This decides the ordinary pair and star queries for half-level separation and covering.

## Bidirected edges and the extended tests

IX §6, “Realizability”, uses one ordinary tree for each $n$ with all the prescribed traversals and attached subtrees. One realization supplies all its vertices. Choose traversals constant on the first $n$ tests at their levels and extract simultaneous limits on the original tree. Thus survival for arbitrarily many rounds suffices by applying the threshold separately to each map. The proof supplies no uniform threshold over those maps.

At $j>1$ require $L_{t'}(E)\ne\varnothing$ for some $q\preceq t'$ and include every candidate in the dependencies. Keep the level-one test unchanged. The identity permits the previous choice $t'=q$. The cost bounds at a level-zero root and the multiplicity bounds give finitely many target trees, labellings and maps. A detached branch alone has no such enumeration. A replacement need not decrease the total number of vertices.

For soundness compose each middle map with every eligible replacement map. The source paths stay fixed and the cost inequalities at levels strictly above each vertex give nonincrease of all ranks by downward induction. The composite still has smaller root rank and pulls back the same labels. Compute the threshold with this enlarged list of calls. The previous numerical threshold need not be assumed to work.

Use IX §5 for the existence of a uniform bound on root branch sizes of generated replacements. Enlarge it to cover the input. Root duplication preserves this bound. The substitution argument above therefore works on the bounded trees with the finite family of their actually witnessed merges. Level-one comparisons fit the bound directly. At higher levels a generated replacement fits it. This gives a finite $F$ passing on itself with $L_t(F)\ne\varnothing$.

At radius $n$ use the extended dependencies. Reject failure within $n$ rounds, accept survival to stabilization of the same finite set, and otherwise increase $n$. Stabilization with survival or an infinite search implies survival for arbitrarily many rounds. Conversely a realizable query survives every finite test. Eventually the radius contains every reachable member of $F$. All these members persist by monotonicity, since any dependency in $F$ of a reachable member is itself reachable. The query then survives to stabilization. This proves termination without computing the compression bound. The bidirected edge and star give the Boolean separation and covering tests of IX §7.

## Written draft

The first check covers TeX SHA-256 `95af1ce7e87c1dd4b54d408831b92da6911dd9b3224d101f7f249fb24bd03077`. The body through §3 is byte-identical to the working IX. I checked the reordered arguments and their dependencies against that source. The underlying external results and base examples are inherited from IX. This check concerns the changed proof and its consequences.

| X lines | Check |
| --- | --- |
| 210–255 | The direct tests use the comparison itself. The induction with the family of witnessed merges proves survival at every chosen radius. In particular the last query reads the dependencies at distance one in $E_{n-1}$. |
| 257–310 | The recursion enumerates maps for every formal merge, independently of the outcome of any test. The common premise, the redirection of source copies and the contextual identity are preserved. On ordinary inputs all duplications and comparisons stay ordinary. Taking $n=r(\mathrm{id}_T)+1$ gives the desired projected labellings and hence the half-level pairs. |
| 312–330 | The traversal argument uses unrestricted ordinary sources. At each higher comparison one may choose a different replacement. The enlarged list of composites is finite for fixed $f$, preserves the pulled-back labels and still gives strict rank descent. The text explicitly recomputes the thresholds. |
| 332–361 | The proof from “Sequences of higher trees” to “Choosing the finite set” agrees with IX §5. The uniform bound is used only to prove existence of the finite family. At level one the original comparison fits. At higher levels the bounded generated replacement may have a different source. All reachable members of this family eventually fit, which gives the positive stopping condition. |
| 363–370 | The Boolean corollary, bases and covering paragraph agree with IX §7. The reduction keeps one common source in each star. For a bidirected star the normalization adds an ordinary parent when needed, then restriction discards that parent. |

**Clarifications requested on the draft.** In §3 line 155 intersect those among the first $n$ languages of $W_i$ whose closures contain $x$, and likewise for $y$, with empty intersection $A^*$. Both finite families then refer to the same first $n$ tests. In §4 line 214 permission concerns a labelling $m\in K_S$ of a branch of type $S$. In §6 lines 324–330 the comparison $q$ is fixed. Quantify the replacement $s$ in the test $\exists s\,(q\preceq s\ \land\ L_s(E)\ne\varnothing)$, using a map from the tree of $q$ to the tree of $s$. Section 7 proves that a generated $s$ suffices for the finite family. At line 356 name the witness $h$ and middle $m$ of the given merge.

## Final check

I compared all changes from the draft above to [the final TeX](../paperman-x.tex), SHA-256 `bb9d9e00f083b98dce9e77834c0a40d3ed1bda30eab3c5a2d92c788a33e25585`, and checked the affected arguments.

* Sections 1–3 retain the augmentation, the common source and the simultaneous induction. The flank labellings are identified in the rule. The splitting proof now uses the same first $n$ languages for both factors and for the maximization. Taking $A^*$ when none qualify makes the product argument valid in that case too.
* Sections 4–5 type each labelling by its tree and define permission on $K_S$. A first $j$-edge can reach any level-$j$ vertex in the chosen branch. A subsequent $j$-edge can collapse there, which explains why the comparison keeps another copy of that vertex. The enumeration for the threshold depends only on the map, $k$ and the augmented morphism. The ordinary decision still uses $r(\mathrm{id}_T)+1$ rounds.
* Sections 6–7 explicitly allow a separate round and initial set for each map. For each fixed $q$ the replacement test quantifies $s$. The equality $s\circ f\circ g=q\circ g$ follows from $q=s\circ f$ for the replacement map $f$ and the middle map $g$ into the tree of $q$. All composites enter the recomputed threshold. The finite-family proof names $p,m,h$, uses the original witnesses at level one and a bounded generated replacement at higher levels. The last paragraph now states why the reachable members of $F$ suffice at stabilization.

All requested clarifications are present. The applications use the original recognizing morphism after projection. The [coordinator’s source checks](README.md#review-history) cover the comparison cited in the splitting proof and the group separation procedure supplied by Place and Zeitoun. This assessment concerns the mathematical content of the expert note.
