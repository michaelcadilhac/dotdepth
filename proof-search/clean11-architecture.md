# What is computed at every depth?

Research note for [clean-11 F](../archive/clean-11/main.tex), using its notation and numbering. The proposed main route preserves Algorithm 1 and the original tests in §7. It retains the stronger corollary. No change to the manuscript is part of this search.

## 1. A single operation at a fixed depth

Work in $M_d$. Choose one coordinate $c=(k,i)$, $k<d$, on which no input is enabled. Its value at $u$ is necessarily $\{\hat\beta_k(u)\}$. Let $P$ be the old family, $S$ any fixed generated family on $M_k$, and $Q$ the result of enabling every idempotent input on $c$ with supplier $S$. Leave the suppliers of all other coordinates fixed, including those with larger indices. Write $p[c\leftarrow E]$ for replacement of that coordinate. Put
$$
D_S(u)=\bigcup_{u\le_{\operatorname{Pol}(\mathcal V_i)}v} S(v).
$$

**Theorem 20 in place.** For every $p\in P(u)$,
$$p[c\leftarrow D_S(u)]\in Q(u).$$
Conversely, every $q\in Q(u)$ has $q_c\subseteq D_S(u)$ and
$q[c\leftarrow\{\hat\beta_k(u)\}]\in P(u)$.

**Why §5 proves this.** At $u$ identify $q$ with the pair consisting of its old tuple (reset the coordinate to its forced singleton) and its new set. This correspondence respects the unit, letters, products and limits. At every insertion word $h^2=h$ the reset singleton is idempotent, so the test on the full pair agrees with the test on $q$. An old insertion acts on the old tuple, leaving the new set fixed. The new insertion acts on the set alone and takes its value from $S$. Thus the least families correspond, by transporting the rules in both directions. Equivalently use the product of the remaining coordinates as the old finite monoid. No old rule reads the changed coordinate as a supplier.

The proof in §5 uses the two finite monoids, the fixed suppliers, the letter maps, and the rules just verified. Splitting at a cut is a statement about each generated family. Repeating an old insertion uses deletion with $S$ fixed. The uniform finite approximation and the two forest arguments do not compare $d$ and $k$. The old restriction on the relative depths arose from appending new coordinates. This argument generalizes the statement by reusing an existing one. It does not follow just by citing the old theorem with incompatible indices.

**Three applications.**

* For a single image take $d=1$, $k=0$. Suppress the forced coordinates and obtain Theorem 5.
* For reversal in §4.3, take $m\in P_k(z)$, $t\in P_n^-(h)$, $z\le_{i-1}h$. Copy the rules of $P_k$ into $M_{n+1}$ and leave every further coordinate inactive. This gives exactly the old tuples with forced singletons attached. Both projection and attachment preserve the rules as above. Activate $(n,i-1)$ with supplier $P_n^-$. The resulting tuple at $z$ projects to $m$ and contains $t$ in that coordinate. This is precisely (11).
* For the full family on $M_n$, turn on all its coordinates successively. There is no passage to $M_{n+1}$ in this application.

## 2. The greatest tuple and the stronger corollary

Take $P_0(u)=\{\hat\mu(u)\}$. At depth $n$ enable all inputs with supplier $P_k$ on $(k,i)$. Write $\le_i$ for the level-$i$ preorder.

**Pointwise characterization.** $P_n(u)$ has a greatest tuple $p_n(u)$ under ordinary inclusion on every set coordinate, with first image $\hat\mu(u)$ and
$$
       p_n(u)_{k,i}=\bigcup_{u\le_i v}P_k(v) \qquad (k<n).
$$
Indeed start with $\hat\beta_n(u)$ and activate the coordinates one at a time. Each activation preserves the other values. For the upper inclusion take any chosen coordinate last. The final family is independent of the order since the suppliers were fixed. This proves attainment and maximality simultaneously.

The tuples are consistent under projection, $\pi_k p_n(u)=p_k(u)$. By Lemma 25 they satisfy $p_n(uv)=p_n(u)p_n(v)$. They need not preserve the ambient unit (already $D(\varepsilon)=M$ at level one), and Example 11 rules out continuity in general.

Use the recursive preorder of §4.5 only to compare with **arbitrary realizations**. For each $u$,
$$
       \{t\mid t\text{ realized at }u\}=\downarrow p_n(u).
$$
Induct on $n$. Each member of each displayed union is realized at the corresponding $v$ by induction, since it is below the greatest generated tuple there. Conversely each requested member at $v$ is below $p_k(v)\in P_k(v)$, which belongs to that union. Realization passes down the preorder. This proves both directions. Downward closure here really is recursive. An empty set is realizable at depth one and is never generated. A depth-two request can contain that empty-set tuple as a member.

By generator coverage below, $p_n(u)\in O_n$. Soundness gives $\downarrow O_n$ exactly the tuples realized somewhere. At neutral $u$ one also has $p_n(u)\in Z_n$, giving the analogous result for $Z_n$. At depth one the $(0,j)$ coordinate gives precisely $D(u)$, hence all of $\mathcal T$ after taking subsets. These statements apply to the union over finite depths. They give neither pointwise evaluation on input $u$ nor a claim of stabilization of all depths when Algorithm 1 stops.

## 3. One lower argument

In the proof call a strict insertion output **obtained by insertion** if its computational test succeeds at some finite depth. In §7 this means that its empty-label transitions are licensed. Keep track of this fact even if the same tuple is already a product. For Algorithm 1 it can be read from the final tests, with no extra data computed.

**Sufficiency.** Suppose every strict generator of a family $P$ on $M_d$ is obtained by insertion. Then $P(u)\subseteq O_d$ everywhere, and $P(u)\subseteq Z_d$ at neutral $u$ in the group setting. Indeed the finitely many required tuple values all pass at a common depth by persistence. Lemma 19 gives products of generators converging to $(u,t)$, eventually with tuple $t$. Products give ordinary reachability. For groups read letters and label insertion outputs by $\varepsilon$. Each label agrees on $\mathcal G$ with the corresponding product's profinite word since insertion words are idempotent. If $u$ is neutral every group language containing $\varepsilon$ eventually contains those labels. This is precisely failure of separation of $\{\varepsilon\}$ from the fixed path language. No individual label has to be neutral.

**Completeness.** Follow §4.3 with a first family having a strict generator whose output is never obtained by insertion. Minimize the enabled inputs retaining some such failure. Deletion keeps its premise $t$ at $h$ and leaves a family satisfying sufficiency. Earlier families do too. Level one now passes. Otherwise activate the coordinate of §1 to obtain $q$ at $z$. If all strict generators of this extension were obtained by insertion, sufficiency would give $q$ in the computation and the test would pass. This repeats the failure one depth higher, contradicting Lemma 21.

The same proof uses the original §7 tests. Actual $h,z$ are neutral because $h$ is idempotent and $h\le_{\mathcal V_i}z$. Thus sufficiency supplies the required neutral occurrences of $t,m$ at level one or $q$ above it, and (17) gives the forward base test. This is the only check needed after proving the path assertion. No second minimization, missing-transition argument or termination proof is needed.

## 4. One upper argument and the compactness step in §5

For simplicity write $\alpha_N$ for the increasing joins of finite morphisms refining the input (including $\delta$ when present). In the upper computation pull $R_i^{\alpha_N}$ back to profinite words. At level $i$ consider all pairs $(h,z)$ with $h^2=h$ and
$$
          \hat\alpha_N(z)\ R_{i-1}^{\alpha_N}\ \hat\alpha_N(h).
$$
In §7 impose in addition neutrality of $z$ and $\hat\delta(h)\preceq\hat\delta(z)$. These are decreasing compact sets. Every finite generating pair is the image of $(h,hzh)$ for such a pair. Lift its idempotent first component by an idempotent power and choose the other representative independently, neutral when required.

By induction on $i$ the intersection is exactly the actual insertion premises, using $R_0$ universal and, for §7, Lemma 33 and (17). The forward inclusion of true comparisons in every finite preorder follows by applying Theorem 5 to $\alpha_N$. At an insertion, if $e$ is below both $x,y$, then $e\,R_i\,eme\,R_i\,xmy$.

For the converse fix $L$ at level $i$. The condition that $(h,hzh)$ preserve every two-sided quotient of $L$ is recognizable and holds on the intersection by Lemma 9. It therefore holds on some whole stage by nested compactness. At sufficiently late stages the morphism also recognizes $L$ and all its quotients. Preservation of those quotients defines a compatible preorder on the finite images, so it contains the entire generated preorder. This proves exactness in the limit. For a fixed pair $(s,E)$, the possible simultaneous witnesses $(u,(v_m)_{m\in E})$ with prescribed images and the finite comparisons are again decreasing compact sets. Nonemptiness at every stage gives a common witness. This proves both upper convergence assertions.

**Where the same step applies in §5.** For a closed stable submonoid $T$ of Lemma 29 take its image at $\alpha_N$ and close under insertions on the new coordinate, using $\hat\alpha_N(H_m)$ for the possible insertion points and a subset $J$ of enabled idempotent sets. Pull this finite submonoid back to $T_N^J$. It contains $T$ and decreases with $N$. Claim $\bigcap_N T_N^J=T$ by induction on $|J|$. For $J$ empty this is closedness. Fix a coarser quotient $\alpha_b$. Each strict generator of fixed type with input $t=(p,E)$ and inserted $m$ can be witnessed in
$$
  H_m\cap\{h\mid t\in T_N^{J\setminus\{E\}}(h)\}.
$$
This follows from Lemma 18 on the finite images, with arbitrary seeds from $T$. Its proof only uses the right-product count. The intersection over $N$ consists of genuine premises by induction. Stability puts their outputs in the image of $T$ at $\alpha_b$. This is a recognizable condition, so nested compactness gives it at all sufficiently late stages, simultaneously over the finite list of types. Products remain in that coarser image. Let $b$ vary. This proves the claim. With all inputs enabled one late stage is exact at a fixed $u_0$ by finiteness, and is recognizable and stable. This construction need not be computable from the closed sets.

This reuses deletion and the same compactness step. The common-representative refinement of Lemma 28 is still used in the forest proof. See also the [earlier finite approximation argument](clean6-approximation.md).

## 5. What survives the search

**Use the greatest tuple as the organizing result.** Section 3 still computes pairs, with finite preorders excluding false pairs and finite products establishing true ones. The proof can distinguish three questions in order.

1. What would be enough to generate at one profinite word? The in-place theorem gives the greatest tuple. The scalar word theorem and the full characterization are its two direct applications. In the logical hierarchy the map $p_n$ is a semigroup morphism, unital into $p_n(\varepsilon)M_np_n(\varepsilon)$. Its product identity also follows at once from Lemma 24 and monotonicity of multiplication.
2. Why does a finite stage find each needed insertion? Give the single generator argument of §3 of this note. Apply it to the full families and read off $\mathcal T$ at depth one. At this point no further projection argument is required for Corollary 23.
3. Why does activating a coordinate work even at a limit? This is the remaining substantial forest proof. Reuse the compactness step of §4 above. In the group extension prove the path assertion and check the extra hypotheses only where a witness enters an insertion.

As a minimal example for the two orders, let $M=\{1\}$ and $j=1$. The only generated tuple at depth one is $(1,\{1\})$. At depth two $(1,\{1\},\{(1,\varnothing)\})$ is realized, and is below the greatest generated tuple in the recursive preorder, but its last set is not literally included in the greatest generated last set.

**The unresolved cost is Lemma 21.** The combinatorics retains earlier choices that can reappear. In the notation of that lemma put $a=(0,4), b=(1,3), c=(2,2), d=(3,3), e=(4,2), f=(5,1), g=(6,2)$. The following are legal successive last rows, with the chosen entry underlined and juxtaposition denoting multiset union.

$$
 a\underline a,\quad 2b\underline b,\quad
 \underline a c,\quad \underline d,\quad
 \underline c e,\quad b\underline b f,\quad a g .
$$

Each earlier row is saved after deletion. Choosing $c$ restores the two remaining $b$ entries, then choosing $b$ restores $a$. The level counts from four down in the current and immediately preceding saved row combined increase from $(0,0,2,0)$ to $(0,2,1,1)$ to $(1,1,1,1)$. This refutes that proposed lexicographic measure on the abstract moves. It does not refute every possible algebraic descent or assert a missing tuple in the algorithm. An alternative induction on derivations of coverage needs extra closure under adding coordinates to their suppliers. It did not simplify the proof.

## 6. Alternatives and costs

* **A priori depth.** Start with a row for the enabled inputs of the family sought. At a reversal from depth $n$ there are at most $2^{|M_n|}$ new entries. Allow all choices up to that bound, including deletions without extension. This is a computable finitely branching tree with no infinite branch by Lemma 21, so it is finite. Use its largest depth in the lower computation. A missing result would force one more permissible step at each failure, which is impossible. This eliminates the upper computation entirely, but sacrifices early stopping. The [earlier cost study](clean9-stopping-cost.md) explains why depth matters. For arbitrary $n$ use the initial rows through $n$ when seeking completeness there.
* **One upper computation on sets.** It is possible to replace the scalar preorder by the word insertion rule on $H_N\times 2^{H_N}$. At level $i>1$ the comparison at $e$ for $m$ asks for $(m,Y)$ at level $i-1$ with $e\in Y$. Keep the original base tests. At each stage one can also compute the same rules for a fixed target morphism $\beta$ refined by $\alpha_N$, using the projected letter and inserted images in the set component. This gives exact pointwise approximation of the generated family for each fixed target, by the argument for Lemma 29 above with decreasing insertion conditions. For clarity, induct on the level. Every true insertion passes the finite conditions by the preceding level and Theorem 5. Consequently the projection of the exact family is already contained in the finite computation, so seeding by it leaves the result unchanged. Conversely if a comparison passes at all stages, project its witnessing sets to any fixed target $\beta$. The possible projected sets containing $\hat\beta(h)$ over $z$ decrease in a finite set, since finer derivations project to coarser ones. One survives, hence belongs to the preceding exact word family by induction. Taking $\beta$ to recognize each preceding-level language proves the true comparison. Thus the limiting insertion premises are exact, as required for the compactness argument. This shares more machinery with §5 but incurs a possible exponential cost in $|H_N|$. The student preferred the scalar preorders.
* **Weaker group tests.** At both bounds one can compare $\delta_e\preceq\delta_e\delta_m\delta_e$, where $e$ denotes the first image of the idempotent input. At level one test neutrality of the inserted value only. Above level one ordinary reachability of the comparing tuple suffices. In the lower proof take $u=h^\omega$ and $v$ a limit of $h^{d!-1}$, so $vh=u$. Put $w=uzu$ at level one, $w=u(vz)u$ otherwise. At higher levels $z\le_{i-1}h$ gives $w\le_{i-1}u$, hence neutrality. At level one use neutrality of $z$. Thus (17) gives $u\le_{\mathcal C}w$ and Lemma 33 gives $u\le_{\mathcal V_i}w$. Now $u\le_i uwu=w$ and $E^2=E$ supplies the extra factors for the tuple realization. In the upper limit take $w=hzh$ at idempotent $h$. Every actual insertion passes the weaker tests by $h\le_{\mathcal V_i}hzh$. This variant changes the finite tests. No better stopping depth is established. Keeping the existing tests saves the extra argument and preserves the computation exactly.

## Audit and decision

The independent mathematical audit confirmed the in-place theorem, simultaneous greatest tuple, common strict-generator argument, compactness proof and optional changes to the two bounds. A fresh student identified the three-family reversal as the principal global burden before seeing the proposals, and strongly preferred the fixed-coordinate formulation. The student valued the single-construction depth bound for explaining decidability. Keeping the upper preorders was preferred to computing sets on refinements. The audit favored the original group tests, while the student saw merit in restricting the neutral test to level one. This note recommends preserving the existing algorithm. No manuscript length or complexity improvement has been measured for a rewrite.
