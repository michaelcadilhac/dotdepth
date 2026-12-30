# The cost of deciding when to stop

Proof search on [clean-9 E](../archive/clean-9/main.tex), continuing the [intrinsic stopping argument](clean9-intrinsic-stopping.md). No changes to the manuscript. Here $O_n$ always means the table $O_n^{(N)}$ computed at the current cutoff $N$.

**Recommendation.** Use one counter per coordinate in both the algorithm and the proof. Reuse the level-one answer in the same tables to rule out impossible comparisons. The check takes polynomial time in the size of the explicit lower tables, with no additional oracle calls. The depth required to pass the check is a separate cost. Even a polynomial test can be expensive if it asks for one more power monoid.

## 1. Count only the inputs that could explain a failure

Fix the target level $j$. For $k<n\le N$ and $i>1$, put $E$ in $U_n(k,i)$ if there are $t^2=t\in O_n$ and $m\in O_k$ such that $t_{k,i}=E$ and replacing $E$ by $E\cup E\{m\}E$ gives a tuple missing from $O_n$. We call this insertion unresolved. Set
$$
 b(k,i)=\left|\bigcup_{k<n\le N} U_n(k,i)\right|.
$$
Count each set once, even when it occurs at several depths. Put $b(k,1)=0$. We can now forget the sets and keep their counts and the Boolean information $U_n(k,i)\ne\varnothing$.

Start with saved row $S_0$ empty. Row 1 contains just $(0,j)$ with count $b(0,j)$. In row $n$ choose a coordinate $(k,i)$ with positive count and $U_n(k,i)\ne\varnothing$. Save the row as $S_n$ with this count decreased by one. Continue with a copy of **$S_k$**, adjoining $(n,i-1)$ with count $b(n,i-1)$. Ignore zero counts.

**Return $L_N$ if no sequence makes $N$ choices.** Otherwise increase the cutoff. The only choice at each step is the earlier depth $k$. The level of its coordinate was fixed when it was first added. Saved rows refer to the current sequence only. Implementation can store each saved row as a reference to an earlier row, the one coordinate added and the one decrement.

### Why this suffices

The saved row at $k$ describes what could be needed to get the middle at its witness $z$. The newly saved row at $n$ describes what could be needed for the input tuple at $h$. The next comparison asks for that tuple above the **same** $z$. This explains the return to $k$ and addition of the new set of tuples of depth $n$.

Use the minimal-family proof of the [original test](clean9-intrinsic-stopping.md#why-failure-forces-all-n-choices), with just one change. For a coordinate $(k,i)$ the counter bounds
$$
 \left|\{E\text{ enabled here}\}\cap\bigcup_{k<d\le N}U_d(k,i)\right|.
$$
This holds initially and for each new coordinate. Shrinking the enabled inputs preserves it. At a minimal undetected family, a missing strict generator has a detected input by deletion, and a detected middle from the earlier saved family. Level one would already have inserted it. Thus its actual input $E$ belongs to $U_n(k,i)$. Disabling that input decreases the displayed number, and the resulting family is detected. Theorem 20 now forces an undetected extension at the next depth, or we have made choice $N$. This proves the contrapositive.

The proof of termination in the original note already uses counters. For a bound independent of the current cutoff, replace $b(k,i)$ for $i>1$ by the number of idempotent subsets of $M_k$, keep $b(k,1)=0$ and ignore the nonemptiness tests. The unrestricted search is finitely branching and has no infinite continuation by the same lexicographic induction. Neither these large counts nor any unobserved subsets are needed in the actual computation.

The counter can allow a repeated use of an input that would have been deleted in the original test. It may therefore delay acceptance. The example below separates the counters from the rank refinement, and leaves open whether the original single-deletion test ever beats the counters. No equality of consecutive outputs is used.

### Group languages

Use the original test's group convention throughout. Require $t\in Z_n$, $m\in Z_k$, $\delta_t\preceq\delta_m$, a strict change and a missing family of insertion transitions. A successful rule adds all its left translates, so one can record the distinct insertion outputs. Use the detected-generator property from the [group proof](clean9-intrinsic-stopping.md#group-bases). The same counter invariant applies. Keep the joined morphism $\theta$ through the stopping test.

For the full tables one may also run the proof with a stronger stopping test, using $r\notin Z_n$ for the changed tuple $r$ instead of missing transitions. For this version, say $t$ is detected at $u$ if some point of the profinite closure of the language of paths to $t$ agrees with $u$ on the group languages. This condition is closed by compactness and multiplicative by path concatenation. It implies reachability and at neutral $u$ is exactly membership in $Z_n$. At depth zero the condition holds for the image of each $u$, by density. Thus Lemma 19 again gives a missing strict generator if detection fails. Its idempotent witness is neutral. This version needs no test at an arbitrary profinite word in the algorithm.

## 2. How much branching remains?

At depth $n$ there are at most $n$ choices, since a fixed $k$ has only one level along a sequence. Thus there are at most $\sum_{n=0}^N n!\le (N+1)!$ prefixes including the empty one. This bounds the number of histories. We still need to bound the work per history.

**If there is anything to check, the top table already has at least $(N+1)!$ distinct tuples.** This is a lower bound on generated entries, independent of the size of the ambient monoid. Here is a direct proof for both settings.

Write $e_k$ for the diagonal tuple in $M_k$ of scalar $e$, obtained by iterated singleton formation. In the logical case take any $e^2=e$ and $m$ with $eme\ne e$, for instance the identity and any image different from it. In the group case we require $m\in Z_0$ and $\delta_e\preceq\delta_m$. The diagonal lifts $e_k,m_k$ have neutral witnesses in the path languages. For $e$ take an idempotent power of a representative and for $m$ use the depth-zero paths, which have diagonal lifts.

If no such pair exists, there can be no first strict insertion. Prior to it all tuples are diagonal, a higher-level reversal on diagonal tuples changes nothing and a level-one change would give such a pair. The same argument on the diagonal tables excludes unresolved strict insertions. Hence the search ends immediately in this case.

Otherwise, at depth $k$, change each of the $k$ coordinates $(p,1)$ of $e_k$ **separately**, using $m_p$. Together with $e_k$ this gives $k+1$ distinct tuples $x$ of scalar $e$ satisfying $e_kxe_k=x$. Each changed coordinate is $\{e_p,(eme)_p\}$. In the group case each changed tuple has an empty-label path.

At $e_N$ the coordinate $(k,1)$ has the following possibilities. In the group case $\delta_e\preceq\delta_e$ holds since $e$ has a neutral representative.

* Keep $\{e_k\}$.
* Use one of the $k$ changed tuples $x$ to get $\{e_k,x\}$.
* Use $m_k$ to get $\{e_k,(eme)_k\}$. This last choice is distinguished by its scalar.

These $k+2$ choices can be made independently by multiplying the single-coordinate results. Every displayed set is unchanged by multiplication by $\{e_k\}$ on either side. All the resulting tuples belong to $O_N$, and in the group case even to $Z_N$. There are $\prod_{k<N}(k+2)=(N+1)!$ of them.

Precompute the unresolved sets by inspecting obtained idempotents and middles. In the group case use the neutral sets and the finite table of base comparisons already used for saturation. With explicit sets of tuples, representing repeated members by references, these operations take polynomial time in the total table encoding. For example, products of three nested members can be evaluated once per triple of nodes, bottom up. No power set need be enumerated. The search then does polynomial work per prefix, so the whole **additional test** is polynomial in that encoding. This statement excludes building the tables, finding a sufficient cutoff, and printing a downward closure explicitly. It gives no polynomial bound in the size of the original morphism.

## 3. An extra depth can matter more than the cost of searching

Let $j=3$ and let $M$ be the join semilattice with bottom $1$, $d\ge2$ incomparable atoms and top. Map one letter to each atom. The image records the join of the letters present. Above level one, comparable profinite words have the same letters, since presence and absence of each letter are expressible. Thus the answer at level three consists just of the subsets of the diagonal singletons. Already $L_1=\mathcal T$.

Nevertheless the plain counter test first stops at $2d+3$.

* Every $(0,3)$ coordinate is the singleton of its scalar by soundness and nonemptiness. Every scalar except top permits a strict unresolved change from its diagonal tuple, by joining with an atom outside it. Thus $b(0,3)=d+1$.
* Every newly required level-two coordinate at the next depth has an unresolved insertion from the unit with a diagonal middle of scalar different from the identity. Its result would violate agreement on letter presence at level two.
* The only choices therefore alternate between the original level-three coordinate and a fresh level-two coordinate. Each level-three choice decrements the original counter. Exactly $2d+2$ choices are possible if the cutoff allows them.

### Reuse the level-one answer

For each target $1\le a\le j$ read the output at $(0,a)$ from the **same** $O_1$. The proof for that target starts at $(0,a)$ and leaves the other coordinates initially inactive. The extra levels in the ambient monoids do not affect the proof. Thus at every cutoff the level-one relation $\mathcal T_1$ is exact, since the first row has no positive counter.

For a proposed unresolved insertion at $(k,i)$ with $i>1$ keep it only if
$$
  \bigl(\pi_0(m),\{\pi_0(t)\}\cup\pi_0(E)\bigr)\in\mathcal T_1,
  \qquad E=t_{k,i}.
$$
Here $\pi_0(E)$ denotes the direct image, and $\pi_0$ on $M_0$ is the identity. To check this, look for one tuple in $O_1$ of the required scalar whose level-one set contains the whole request. Do this before forming the counters. Never infer that passing the test suffices to authorize an insertion.

Indeed, in the families used in the proof, at the **specified** witness $h$ each member of $E$ has first image above $h$ at level $i$. This follows from the rules of Definition 16. The letter and unit cases are immediate, products and limits preserve the assertion, and an insertion at $h^2=h$ uses $h\le_i hzh$ together with the actual middle image at $z$. Every saved supplier has first image given by its witness. Also $z\le_{i-1}h$. Thus the very same $z$ puts all requested images above it at level one. No genuine failure is discarded. In the group case use Lemma 31 for the reversal and the joined scalar images before projection.

In the semilattice example this condition forces the middle's join to be below the input's join. Hence no strict change survives at the first coordinate. The test stops at **depth 1**.

Any already certified level $a<i$ works in place of level one. Check targets in increasing order if using this option. An uncertified lower approximation cannot justify rejecting a comparison.

## 4. Optional refinements

### A more selective test without branching over sets

For the full tables there is a refinement that stops at least as early as the original deletion test, when using the same unresolved insertions. Keep the actual lists of eligible inputs from the original note. Represent a fresh unrestricted list implicitly. At depth $n$, for each possible coordinate $(k,i)$ form the submonoid
$$
 D=\{x_{k,i}:x\in O_n\},\qquad c_D(F)=|FD|\quad(F\in D).
$$
Here $FD$ denotes the family of products $FX$ for $X\in D$. Among the still eligible $E\in U_n(k,i)$ take the smallest value $a=c_D(E)$. If none exists the coordinate is unavailable. Otherwise, on saving the row, intersect the old list on this coordinate with
$$
 \{F\in D:c_D(F)>a\}.
$$
All ties give the same list. This is one branch per coordinate. Store the surviving sets since the monoid $D$ can change when a coordinate returns at another depth. No comparison of ranks computed in different monoids is justified here.

To prove this, let $E_0$ be the actual missing generator's input in the minimal family, so $a\le c_D(E_0)$. First delete just $E_0$ by Lemma 18 to obtain a detected family $P^-$. At every profinite word the chosen coordinate of every tuple of $P^-$ now belongs to $D$. Inside $P^-$ retain only enabled inputs at this coordinate with $F\in D$ and $c_D(F)>c_D(E_0)$, obtaining $Q$. At each $u$ form
$$
 Q(u)\cup\{x\in P^-(u):c_D(x_{k,i})<c_D(E_0)\}.
$$
This family satisfies the rules for $P^-$. All products and applicable insertion outputs stay inside $P^-$, hence inside $D$ on this coordinate. Lemma 17 works in $D$ because it uses only products, the identity and inclusion. An omitted input outside $D$ is unavailable. A newly forbidden strict insertion inside $D$ strictly decreases its rank. Products cannot raise the rank of either factor, and limits preserve the displayed condition. By minimality the displayed family is $P^-$. The required tuple $t$ has rank exactly $c_D(E_0)$, hence belongs to $Q(h)$. This proves the saved list suffices. Restriction preserves detection.

A history of this test gives a history of the original test by taking a minimizing $E$ at each choice. In turn, each history of the original test is permitted by the counter test. Consequently, with identical filters, the local rank test accepts at least as early as the original, and the original at least as early as the counters. All ranks here can be computed from actual products. In the semilattice example without the level-one check, the possible ranks of unresolved sets at $(0,3)$ are $2$ for each atom and $d+2$ for the bottom. This version stops at depth 5.

### A stronger comparison from certified levels

For a certified level $1\le a<i$, let $J_a(t)$ contain the scalar of $t$ and the scalars of all tuples reached from it by following set members through levels at least $a$. Compute these sets by unions from smaller depths. Require
$$
  (\pi_0(m),J_a(m)\cup J_a(t))\in\mathcal T_a .
$$
If $a+1<i$, require the same pair with first image $\pi_0(t)$ as well.

The proof families satisfy realization at the specified witness. For insertion, if $x,y\in E$ are realized at $v_x,v_y$ above $h$ at level $i$, then $xmy$ is realized at $v_x z v_y$ above $h$ by $h\le_i hzh\le_i v_x z v_y$. Products and limits preserve realization. This proves the assertion by minimality, starting from the depth-zero family and using the already established assertion for each saved supplier. Following the indicated nested sets thus gives images above the same starting point at level $a$. Use $z\le_{i-1}h$ for the first check and, for the second, the inclusion of the complements of level $a$ in level $i-1$. This optional check also takes polynomial time in the explicit tables.

### Reducing what is stored

One can also discard some tuples while generating the tables. This is a separate variation on the counter test. At each step $k+1$, across a tuple and **all its nested set members**, allow at most one level $i$ at which the set on $(k,i)$ differs from the singleton lift of the local scalar to $M_k$. That is, at each visited tuple $x$ inspect the slots with $k$ below its depth and compare with $\{s_k\}$, where $s=\pi_0(x)$ and $s_k$ is its diagonal tuple. Different tuples in a table may use different levels.

Start with the usual seeds and discard products and insertion outputs violating this condition. In the group automata retain only allowed states, letter transitions between them and, for an allowed successful insertion output $r$, every empty-label transition with both endpoints allowed. Use the missing-transition convention in §1, requiring a strict allowed output and testing whether its transitions have been installed. Do not assume general path concatenation through discarded states.

Soundness follows by restriction. For completeness, fix one sequence of proof choices. It assigns one level to each step, initially $j$ at step 1, then $i-1$ at step $n+1$ when the selected level is $i$. An assignment is never changed, even when a counter reaches zero. All earlier suppliers use the same assignment on their common steps. For a fixed assignment the tuples with every other slot forced to its diagonal singleton, recursively, form a submonoid. This follows by the homomorphism property of the diagonal embeddings. Insertions of the proof families preserve the condition since their middles use the same earlier assignments. Thus the minimal-family argument takes place entirely among retained tuples. Every product of generators needed in that argument, including every partial product, survives. The group path argument uses only those partial products and the installed transitions. This proves correctness and eventual stopping. The level-one readout uses its own assignment, which is also retained. The factorial construction uses only level one throughout, so the polynomial charge still works with this restriction.

This statement concerns the answer returned on stopping. It does not require equality of all intermediate tables or path languages. Do not combine the local $D$ proof with arbitrary pruning without checking closure of $D$.

## Assessment

The independent mathematical checks covered the counters, local ranks, table-size argument, certified comparisons, group cases and the common-level restriction. The first-year reader preferred the counters for the main argument, followed by the level-one check and the semilattice example. The rank and storage variants are optional. The proof still needs the dependency between the chosen depth $k$ and its earlier saved row. These arguments do not establish that a single sequence of scalar counts, with all such references forgotten, suffices.
