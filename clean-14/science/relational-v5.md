# Relational morphisms and generation · scientific record for v5

## Scope and status

This entry records the assessment **before implementation** of the requested authorial revision within the structured-note stage. The input is [v4](../versions/v4/structured.tex), SHA-256 d79cfbb6a351da246014e1e40e01b77619d600d5df2f480626b93c3a4ef2273e, and the [v4 PDF](../versions/v4/structured.pdf), SHA-256 cfcb7f3789dfc1f9a4bf03282a11ef7623cb97ae80239a16d031e628e54caae9. The [baseline record](paperman-v-eeb8153.md) and [v4 recheck](../reviews/scientist-v4.md) give the inherited claims and open obligations. The author authorized only [lines 385–391 of the old source](../../src/main-flawed.tex#L385-L391) for the definition and notation. That passage gives the attribution to Tilson in Chapter XII of Eilenberg. I did not consult that publication or any other earlier argument.

I recommend adopting the simultaneous least family of relational morphisms, direct generation by leastness, one proof of deletion and induction on a fixed tree, and the two applications to splitting and insertion. I recommend retaining the class formulation of the finite-quotient induction. These are my mathematical recommendations to the coordinator. The independent challenge, the readers' views and the comparison against the revised manuscript have separate scopes. The arguments below concern the proposed changes. They do not certify the whole proof.

## 1. The object, its existence and its image

[Relevant v4 definitions](../versions/v4/structured.tex#L186-L224). In this record $X=\widehat{A^*}$. Use the augmented $\mu$ onto its image before forming $K_T$, as in v4. Work simultaneously over every finite tree satisfying $(*)$, namely $1\le n\le |K_S|$ on an edge to $S$. All merge premises and conclusions must be in that family.

A relational morphism `\tau\colon M\relto N` of semigroups takes every $m$ to a nonempty subset of $N$ and satisfies $\tau(m)\tau(m')\subseteq\tau(mm')$, with $EF=\{ef:e\in E,f\in F\}$. For monoids also require $1_N\in\tau(1_M)$. Equivalently, in the monoid case its graph is a submonoid of $M\times N$ projecting onto $M$. Its image $\operatorname{Im}\tau=\bigcup_m\tau(m)$ is a submonoid. In particular the unit condition allows additional elements in the value at the identity. For instance with the trivial base and the nonemptiness morphism, a merge at $\varepsilon$ between empty flanks gives the extra tuple $(0,1)$ on a single level-one edge, alongside $(0,0)$.

The map $\operatorname{diag}_T\colon X\to K_T$ is the continuous morphism repeating $\mu(u)$ at every vertex of the unfolding. Require the family $(D_T)_T$ to be least under pointwise inclusion among relational morphisms `D_T\colon X\relto K_T` with closed graphs containing these diagonals and satisfying the merge rule of v4. In any bounded tree $J$ take a root edge $\rho$ to $S$ labelled $(k,n)$ with $n\ge2$, and adjacent positions $i,i+1$ with $1\le i<n$. Let $Q$ be the tree obtained by decreasing that multiplicity by one. The rule takes
$$
p\in D_J(h),\qquad (h,p)^2=(h,p),\qquad h\le_k z,\qquad m\in D_S(z)
$$
to $g=\operatorname{merge}_{\rho,i}(p,m)\in D_Q(h)$. Here $S$ is the unchanged subtree on that edge.

**Existence.** The full family of products $X\times K_T$ qualifies. The intersection of the admissible families has closed submonoid graphs. Each contains every diagonal pair, so the intersection still projects onto $X$ at each tree. When both premises of a merge belong to the intersection they belong to each family with the same $h,p,z,m$. Each family contains the same output. Hence the intersection satisfies the rule. Totality here depends on the common diagonals.

**Equivalence in both directions.** Every admissible family contains the letter pairs and the unit of v4, and its graphs are closed under products and limits. Conversely a v4 family contains every diagonal on words by products, including $\varepsilon$, and every profinite diagonal by density of words and continuity of $\operatorname{diag}_T$. Closure under products, units and limits makes the graphs closed submonoids. The spaces here are compact metrizable since $A$ is finite and each $K_T$ is finite, so sequences suffice. The same merge rule and the same trees occur on both sides. Thus the two least families are equal. We have used neither continuity of $u\mapsto D_T(u)$ into the finite power monoid nor equality in the product law. The definition yields only $D_T(x)D_T(y)\subseteq D_T(xy)$.

**Computational objective.** The algorithm computes the finite submonoid $\operatorname{Im}D_T$ through $G_T$. For input trees the image is the union of all realization images over all profinite roots. This last characterization still requires attainment. It does not extend to every bounded tree, as [Example 3.5](../versions/v4/structured.tex#L412-L421) shows. Evaluation at a given arbitrary profinite root is outside the computational claim.

## 2. Direct generation

For each bounded $T$ let $H_T$ be the closed submonoid of $X\times K_T$ generated by the diagonal letter pairs and the **actual rooted outputs** of merges into $T$ in the original least family. The latter pairs are $(h,g)$ with the very root witnessing that merge. An arbitrary root paired with $g\in G_T$ need not qualify.

The graph of $D_T$ contains $H_T$ because it contains all its generators and is a closed submonoid. Each $H_T$ contains the diagonal by density, hence defines a total relational morphism. Any legal merge using two pairs from this family is a legal merge of the $D$-family. Its rooted output is therefore one of the generators of the required $H_T$. By simultaneous leastness $H_T$ contains the graph of $D_T$ as well. This argument uses no deletion or induction lemma.

Projection to finite $K_T$ now gives
$$
\operatorname{Im}D_T=\langle\operatorname{diag}_T(A)\cup G_T\rangle .
$$
A convergent sequence of products has eventually constant tuple coordinate, and every finite product of projected generators can be lifted by choosing a rooted witness for each factor. The closed generation statement is required at the end of the [forest argument](../versions/v4/structured.tex#L847-L879). Generation of the finite image alone would lose the limiting profinite root. The earlier approximation constraints on all prefixes and on words with merge factors erased are absent from this proof.

## 3. Deletion, entry conditions and induction on a fixed tree

**Statement.** For every bounded tree and every pair in its graph, the root entry is $\mu(u)$ and each position on a root edge $\rho$ to $S$ is in $R_\rho(u)=\bigcup_{u\le_k v}D_S(v)$. Every projection obtained by retaining subsequences of root positions, deleting the edge for the empty subsequence, belongs to the corresponding graph at the same root. In addition, fix any bounded $T$ and any relational morphism `C\colon X\relto K_T` with closed graph containing the diagonal. For each actual merge into $T$ at $h$ with output $g$, let $L,R$ be the projections of the premise keeping only the first or only the second of the merged positions, respectively, keeping all other entries. Assume
$$
L,R\in C(h)\quad\Longrightarrow\quad g\in C(h)
$$
for every such merge. Then $D_T\subseteq C$. Neither $C\subseteq D_T$ nor a closure property for arbitrary external middles is required.

**Proof by simultaneous leastness.** The graph of each $R_\rho$ is compact by projecting the compact set of triples $(u,v,d)$ satisfying $u\le_k v$ and $d\in D_S(v)$. It contains the diagonal of $S$ by reflexivity and respects products by compatibility of $\le_k$ and the inclusion for $D_S$. This uses only the original graphs. Fix $T,C$ as above. In every $D_J(u)$ retain the tuples whose every projection to a tree $Q$ lies in $D_Q(u)$, satisfies the root and entry conditions there and also belongs to $C(u)$ if $Q=T$. Include identity projections and every way to obtain the same tree. Equivalently one can impose the root and entry conditions before projecting since they survive every projection.

The retained graphs are closed submonoids. Every projection on tuple coordinates is a monoid morphism, and each imposed condition is a closed submonoid condition, including the root equality and entry constraints just established for $R_\rho$. Diagonals survive, so totality holds. Consider a merge whose premises are retained. Its output has the same root entry as the premise and preserves the untouched entries. The two flanks $e,f$ and the middle $m$ all belong to $R_\rho(h)$, by retention of the premise and the original comparison for the middle. Thus $emf\in R_\rho(h^3)=R_\rho(h)$.

Take any projection of this output to $Q$.

- If it drops the merged position, deleting both flanks in the premise gives the same projected tuple. The retained premise supplies all required memberships, including $C(h)$ when $Q=T$.
- Otherwise lift the projection to the premise by retaining both flanks. The resulting tree $Q^+$ has one additional position on that edge. Its multiplicity is at most the original premise multiplicity and its child subtree is unchanged. Other root edges only lose positions and internal edges remain unchanged. Thus $(*)$ holds. The two retained flanks are consecutive, possibly with a new index. The projected premise belongs to $D_{Q^+}(h)$ by retention of the original premise. It is idempotent because projection respects products. With the same middle and the same comparison this is an actual merge in $D$ into $Q$, giving the desired membership in $D_Q(h)$. If $Q=T$, keeping either flank alone instead is a projection of the original premise onto $T$. Both resulting tuples lie in $C(h)$ by retention of that premise. The hypothesis on $C$ now gives the projected output in $C(h)$.

The retained family therefore satisfies the defining requirements. Leastness and the identity projections give deletion, the entry conditions and $D_T\subseteq C$. For deletion alone one may take $C$ to be the full relation on any fixed tree. The argument assumes no previous deletion theorem. Induction on tree height now gives soundness for all bounded trees, choosing one upper word for each position together with its entire subtree tuple.

For each actual merge with untouched entries $s$, the premise is idempotent in all coordinates. Hence $L=(s,e)$ and $R=(s,f)$ satisfy $Lg=g=gR$ for $g=(s,emf)$, and all three root entries agree. These are the two identities used in splitting. The first and the equality of root entries suffice for insertion.

Proving deletion first and then repeating the projection dichotomy for fixed-tree induction would give the same result. Combining them shares that dichotomy once. The fixed-tree implication should remain visible in the statement since the applications choose different $C$.

## 4. Splitting at a marked or unmarked cut

Fix $T$. Retain in $D_T(u)$ exactly the tuples $t$ satisfying, for every $u=xby$ with $b\in A\cup\{\varepsilon\}$,
$$
t\in D_T(x)\operatorname{diag}_T(b)D_T(y).
$$
Call the resulting relation $C$. All factors on the right use the original $D_T$. The diagonal lies in $C$ by multiplicativity of the diagonal map, giving totality and the unit pair.

For each $t,b$ the set of pairs $(x,y)$ satisfying the membership condition is a finite union, over $r\operatorname{diag}_T(b)s=t$, of products of the closed sets $\{x:r\in D_T(x)\}$ and $\{y:s\in D_T(y)\}$. The failing cuts form an open set of pairs. Its image under $(x,y)\mapsto xby$ is open. Indeed, the image of a basic clopen rectangle is the closure of the concatenation of the two associated regular languages with $b$ in between, by density, continuity and compactness. This language is regular, so its closure is clopen. The union of the failing images over $b$ is open. Intersect its complement with $\{u:t\in D_T(u)\}$ for each $t$. This proves graph closedness of $C$ using only closedness of the original graph.

For $t\in C(v)$ and $s\in C(w)$, take any cut $vw=xby$. Either $v=xbr,\ y=rw$ or $w=rby,\ x=vr$ for some $r\in X$. In the first case split $t$ and multiply its right factor by $s$ using the inclusion for $D_T$. In the second split $s$ and multiply its left factor on the left by $t$. This covers $b=\varepsilon$, including the common boundary. For a marked cut the mark is in one of the factors. One justification of the cut dichotomy is to approximate $v,w$ by words. To find cuts of the approximating products with flanks approaching $x,y$, apply the openness argument to shrinking clopen rectangles around $x,y$. Their images under the cut map meet $A^*$ in exactly the associated regular concatenations. Pass to a subsequence with the same side of the cut and a convergent remainder. The two alternatives for words then give the claimed alternatives in $X$. This explains the use of equidivisibility in [v4](../versions/v4/structured.tex#L253-L259).

Now let $g$ be an actual merge at $h$, with $L,R\in C(h)$. We already have $g\in D_T(h)$ by actuality. Compare $h=xby=hh$. For $h=xbr,\ y=rh$, split $L$ at $xbr$ and append $g$ at $h$ to its last factor. This splits $Lg=g$ at $xby$. For $h=rby,\ x=hr$, split $R$ at $rby$ and prepend $g$ to its first factor. This splits $gR=g$. The fixed-tree implication gives $D_T\subseteq C$, proving the full statement. Taking $b=\varepsilon$ and the product inclusion now gives $D_T(xy)=D_T(x)D_T(y)$. This equality is used in [v4 lines 621–642](../versions/v4/structured.tex#L621-L642). The marked statement is still needed in [v4 lines 743–759](../versions/v4/structured.tex#L743-L759).

## 5. Insertion at level one

### The inclusion at a fixed root

Use the [same transitions as v4](../versions/v4/structured.tex#L429-L451) on the finite set $K_T$. Start at $1$, multiply by $\operatorname{diag}_T(a)$ while reading a letter, and allow $s\mapsto sg$ for $g\in G_T$ without reading input precisely when the root entries of $s$ and $sg$ coincide. End insertions and any finite number of successive insertions are allowed. For each $t$ the language of words admitting a run to $t$ is regular by this finite automaton with $\varepsilon$-transitions. Extending its characteristic function to the associated clopen set for each of the finitely many $t$ gives the continuous function $B_T\colon X\to 2^{K_T}$. In particular
$$
\{w\in X:t\in B_T(w)\}=\overline{\{x\in A^*:t\in B_T(x)\}}.
$$
The extension to profinite inputs is specific to $B_T$.

On words, runs with no insertions yield every diagonal. To multiply a run ending at $s$ by one ending at $t$, replay the second run from $s$. Each intermediate state $r$ becomes $sr$, and equality of the root entries of $r,rg$ implies the same for $sr,srg$. Thus concatenation yields $st$. For every $g\in G_T$ the same final transition gives $sg\in B_T(w)$ whenever $s\in B_T(w)$ and the two root entries coincide. To extend both laws to $X$ by continuity, approximate each input by words on which the same finite tuple memberships hold, multiply or append on those words, then take limits. Diagonal membership likewise extends. This gives totality, a closed graph, the unit pair and the product inclusion for $B_T$.

For an actual merge at $h$ with output $g$, suppose $L,R\in B_T(h)$. The root entries of $L$ and $g$ agree and $Lg=g$. The extension of the final transition yields $g\in B_T(h)$ just from $L\in B_T(h)$. Fixed-tree induction therefore gives $D_T(u)\subseteq B_T(u)$ for all $u$. The proof uses no representation of an arbitrary $(u,t)$ by products with special prefix conditions. Ordinary generation alone would not license inserting a merge at an arbitrary prefix.

### Equality of the sets of powers and the strict example

For a fixed tuple $t$, projection to $\pi(u)^{\omega+1}$ sends the inclusion above to one inclusion of sets. For the reverse, begin with a run on a word $w$ ending in $t$. Choose an actual witnessing profinite idempotent $h$ for each inserted $g$ and insert those roots at the same places. The product of the rooted outputs and diagonal pairs belongs to the graph of $D_T$, giving $t\in D_T(u)$ at the resulting profinite root $u$.

Insert the roots from left to right. At a step $vy\mapsto vhy$, the prefix $v$ already contains the earlier inserted roots. Its image is the current root entry, by the entry condition for the rooted factors, so $\mu(vh)=\mu(v)$. Thus $(vhy)^\omega,(vy)^\omega$ have equal $\mu$-images, as do $(yvh)^\omega,(yv)^\omega$. Apply the idempotent property of the adjoined $\delta$ to both pairs. In $P$, omitting $\pi$ as in v4, we obtain
$$
(vhy)^\omega=(vy)^\omega,\qquad (yvh)^\omega=(yv)^\omega.
$$
The second equality and $h^2=h$ give $(yv)^\omega h=(yv)^\omega$, since every positive power of $yvh$ ends in $h$. Using $(vy)^\omega v=v(yv)^\omega$, the first equality now gives
$$
(vhy)^{\omega+1}=(vy)^\omega vhy=v(yv)^\omega hy=v(yv)^\omega y=(vy)^{\omega+1}.
$$
Iterating gives $\pi(u)^{\omega+1}=\pi(w)^{\omega+1}$. For profinite $w$ with $t\in B_T(w)$, take a sequence of words tending to $w$ in the accepting language. The corresponding replacement roots have a convergent subsequence by compactness. Closedness of the graph of $D_T$ gives membership for its limit, and continuity of the power in the profinite quotient gives the same equality there. Consequently
$$
\{\pi(u)^{\omega+1}:t\in D_T(u)\}=\{\pi(u)^{\omega+1}:t\in B_T(u)\}.
$$
This step still uses finite idempotent index through $\delta$. The forward inclusion by induction did not use the power argument.

In [Example 3.8 of v4](../versions/v4/structured.tex#L482-L501), finite and cofinite languages distinguish ordinary words and identify all other profinite words with $\infty$. The idempotents $\varepsilon,\infty$ are distinguished by nonemptiness, already determined by the letter set. With $h=a^\omega$ and $T$ a single level-one edge to a leaf, the marked-product argument of the merge criterion gives $h\le_1 hbh$ from $\pi(h)=\pi(hbh)$ and the idempotent flanks. The doubled diagonal premise exists by definition, and the leaf contains $\mu(hbh)$ at $hbh$. The resulting $g=(\{a\},\{a,b\})$ satisfies $\operatorname{diag}_T(a)g=g$, so it can be inserted after $a$. By the root and entry conditions a tuple in $D_T(a)$ has a second entry from a root above $a$. The singleton $\{a\}$ forces that root to be $a$, so $g\notin D_T(a)$. Yet the witnessing $h$ and $a$ have base images with the same $(\omega+1)$-power $\infty$. This preserves the strict inclusion and the precise weaker equality.

### The two tests retain the same quantifiers

Keep the idempotent premise $p$ with flanks $e,f$ and the condition $edf=d$ on each candidate $d$. Under this condition the comparison of [v4 lines 318–359](../versions/v4/structured.tex#L318-L359) is equivalent to an actual merge replacing the flanks by **that entry** $d$. In the forward direction an actual merge supplies $p\in D_{T^+}(h)$ and, by the output entry condition, $d\in D_S(z)$ for some $h\le_1 z$ at level one. The inclusion in $B$ puts these roots in the closures of the two regular languages in [v4 lines 503–525](../versions/v4/structured.tex#L503-L525). The pair gives both $\mathcal W_1$- and $\mathcal V$-nonseparation in the stated order. Equality of powers by itself would not supply this particular ordered pair.

Conversely, either nonseparation gives closure witnesses agreeing on the Boolean base, using $\mathcal V\subseteq\mathcal W_1$. Equality of their powers and the two projection equalities for $p$ and $d$ supply roots $v,z$ for the comparison. The reverse implication of the merge criterion, including the unmarked-copy argument, then applies with $edf=d$. The higher-level test still attaches $T^+$ to $S$ and checks $(d,p)\in\operatorname{Im} D_{S'}$ with that order of coordinates. Only the name of this finite submonoid changes. The condition $edf=d$ is retained throughout. No claim about a characterization with arbitrary passing middles is needed.

**Dependency check for the reverse merge criterion.** To see explicitly what the revised proof supplies, start from $p^2=p\in D_{T^+}(v)$ and $d\in D_S(z)$ satisfying the comparison and $edf=d$. Let $h=v^\omega$, $r=v^{\omega-1}$, $q=rzh=hqh$. The graph product inclusion and closedness give $p\in D_{T^+}(r)\cap D_{T^+}(h)$ by taking positive powers of the pair and their limits. At level one, with $a=\pi(v)$ and $b=\pi(z)$, the comparison $a^{\omega+1}=b^{\omega+1}$ gives $a^\omega=b^\omega$ by powering. Thus $\pi(q)=a^{\omega-1}b^{\omega+1}=a^\omega=\pi(h)$. At higher levels use $v\le_{\operatorname{co}\mathcal W_{k-1}}z$ in $h=rvh$. Either way, $h\le_{\mathcal L}q$ for the lattice with $\mathcal W_k=\operatorname{Pol}(\mathcal L)$.

The marked-product step in v4 is still the one needed. For a product with $\ell$ marks whose closure contains $h$, split $h$ into $\ell+3$ equal copies. The marked factorization can be compared with these copies by the cut dichotomy of §4 above, assigning each mark to one copy. More explicitly, take a sequence of words tending to $h$ and repeat each word $\ell+3$ times. The products converge to $h$ and eventually lie in the regular marked product since its closure is clopen. Choose a witnessing factorization for each such word. At least one interior copy contains no marked position. Pass to a subsequence for which the copy and the enclosing language factor are fixed, then pass to limits of all factors including the two pieces of the enclosing factor around the copy. This places $h$ inside that factor with fixed profinite contexts. Replacing this copy by $q$ preserves the enclosing language by compatibility of $\le_{\mathcal L}$, and the resulting total product is $hqh=q$. Thus $h\le_k q$. This step depends on the quotienting lattice and polynomial closure as in v4, independently of the new definition of $D$.

Use the conditions on the entries of root edges for the flanks and reflexivity for $d$ to obtain $e\in R_\rho(r)$, $d\in R_\rho(z)$, $f\in R_\rho(h)$. Their product $edf=d$ belongs to $R_\rho(q)\subseteq R_\rho(h)$ by compatibility and transitivity. It may now be used as a middle for an actual merge at $h$. In the forward direction of the criterion $d=emf$ implies $edf=d$ since $e,f$ are idempotent, and the entry condition for the output supplies the required witness. No strengthened approximation or equality of the product law for $D$ entered this argument.

## 6. The optional finite quotient

Let $\alpha\colon X\twoheadrightarrow N$ be a finite quotient. For a relational morphism $D$ with source $X$ write $D^\alpha(c)=\bigcup_{\alpha(v)=c}D(v)$. This is the relational composite $D\circ\alpha^{-1}$ with the inverse relation of $\alpha$ in function-composition order. Every value is nonempty by surjectivity, the unit pair comes from $D$, and multiplying representative roots proves $D^\alpha(c)D^\alpha(c')\subseteq D^\alpha(cc')$. For $R$ and $D_n$ the diagonal gives the marked versions
$$
R^\alpha(\alpha(v))\operatorname{diag}_S(b)R^\alpha(\alpha(w))
\subseteq R^\alpha(\alpha(vbw)),\qquad
D_n^\alpha(\alpha(v))\operatorname{diag}_{T_n}(b)D_n^\alpha(\alpha(w))
\subseteq D_n^\alpha(\alpha(vbw)),
$$
where $T_n$ in this calculation means $T$ with the new edge of multiplicity $n$. The second inclusion uses the diagonal in all old and new coordinates. If one quotient refines another, the union over the smaller class is contained in the union over the larger class. All statements are set-theoretic, with no computation of these quotients asserted.

**What is equivalent.** For the pair $(v,t)$ keep $t\in D_T(v)$ and $y_i\in x_iR(v)$ at the actual root. Excluding $y_j\in x_iR^\alpha(\alpha(v))$ for $i<j$ is exactly the exclusion at every root of the class. Requiring the entire tuple $(t,p_1,\ldots,p_n)$ in $D_n^\alpha(\alpha(v))$ is equivalent to one common root in that class supporting all its entries. Separate conditions on the projections could choose different roots. For the special target $u$ the neighborhood inclusions of [v4 lines 714–741](../versions/v4/structured.tex#L714-L741) imply $R^\alpha(\alpha(u))=R(u)$ and $D_n^\alpha(\alpha(u))=D_n(u)$, since $u$ itself is in its class. There is no such hypothesis at a general $v$.

In the product step one must still use $R(vbw)=R(v)aR(w)$, $a=\operatorname{diag}_S(b)$, at the exact roots to obtain $z_i\in x_iR(v)$ with $y_i\in z_i aR(w)$. A shortcut to $z_j$ in the class of $v$ would put $y_j$ in $x_iR^\alpha(\alpha(v))aR(w)$. A shortcut from $z_i a$ in the class of $w$ would put $y_j$ in $x_iR(v)aR^\alpha(\alpha(w))$. The first inclusion above takes each to the forbidden class-wide shortcut at $vbw$. The second inclusion assembles the two joint solutions. This is precisely the two extensions and one multiplication in [v4 lines 761–772](../versions/v4/structured.tex#L761-L772).

**Why exact splitting cannot be inferred at the quotient.** Take the trivial base, a one-letter alphabet, a leaf and $\mu$ recording length capped at two in $\{0,1,2\}$ with capped addition. For the leaf, diagonal containment and the root entry give $D(v)=\{\mu(v)\}$. Let $\alpha$ record nonemptiness in $\{0,1\}$ with maximum, and set $c=1$. Then $D^\alpha(c)=\{1,2\}$ but $D^\alpha(c)D^\alpha(c)=\{2\}\subsetneq D^\alpha(c^2)$. The preimage of $c^2=c$ includes the one-letter word. It cannot be split into two nonempty words. The product inclusion holds strictly in this example.

**Recommendation.** Keep the existing definition using classes. The proposed notation is valid, but the exact-root split and both separate extensions of a shortcut remain necessary. The class formulation makes the common root explicit with no second pair of set-valued maps. Ordinary composition notation introduces the inverse relation and its evaluation without eliminating any of these steps. My assessment therefore does not meet the author's condition for unanimous adoption of the optional change.

## 7. Consequences for implementation and later review

- Replace $U(T)$ and $U(S')$ by the corresponding images in the computation, recursive test, example, and proof of common witnesses. The piece $U$ in the proof about limits has a separate meaning. Retain the counterexample to exactness on arbitrary bounded trees and the strict inclusion example for $B_T$.
- Update the aside in [v4 lines 362–366](../versions/v4/structured.tex#L362-L366) about a proposed extra rule. Its two single-vertex trees still ask for the desired pairs after forgetting the root. Counting four defining rules will be obsolete. At a leaf use diagonal containment and the root entry for equality.
- Remove both enhanced approximation conditions and their proofs, including the diagonal extraction for products with controlled prefixes. Keep the multiplication of runs, ordinary generation by actual rooted outputs, the limit argument for the reverse equality of powers and the full marked splitting statement. Repoint every use of [the old three-part lemma](../versions/v4/structured.tex#L224-L283) to the appropriate new statement.
- The bound, the direction of the recursive comparison, the two separation alternatives and the termination argument have the same hypotheses. The forest uses the unit, diagonal letter pairs and actual rooted outputs with their labels, then generation in the product space. Retain the two nonempty-product restrictions and the single solution in the quotient class. The effective data and applications in §5 are unaffected.
- The new arguments in §§1–6 of this record are checked against the frozen v4 definitions. Verification of the implemented revision remains pending. The inherited [complete-proof obligations](paperman-v-eeb8153.md#deferred-justifications-and-checks) still apply to surviving arguments and external dependencies. The strengthened approximation is superseded if the revised insertion proof is adopted. A full proof audit and external verification are outside this assignment.
