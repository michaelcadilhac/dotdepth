# Direct construction of $B_T$ · scientific record for v7

## Decision and scope

This is the mathematical assessment before implementation. I recommend adopting the direct recursion, with one comparison for each edge, idempotent premise and arbitrary middle. The two procedures compute the same $B_T$ at every word. Their successful comparisons can differ. The proof must identify the possible **output tuples** for each fixed edge, position and premise.

The reference is [frozen v6](../versions/v6/structured.tex), SHA-256 4f8359562db84b0f302d3d1fc40769b8fd307028d8ba5a155ea64e6372d8eaa4, with [its PDF](../versions/v6/structured.pdf), SHA-256 ed685f2c872a5eb17b5c4c066c73dcc56a4da801d027e7272dcc4514a6b8396e. The [v6 check](../reviews/scientist-v6.md) and [relational arguments](relational-v5.md) remain in the record. The author's new instruction supersedes the restriction $edf=d$ in the enumeration. The condition $p^2=p$ stays in force. The [baseline obligations](paperman-v-eeb8153.md#deferred-justifications-and-checks) continue to apply to surviving arguments.

### Order and hypotheses

Use the [v6 setting](../versions/v6/structured.tex#L41-L154). Fix a finite alphabet $A$, a quotienting Boolean algebra $\mathcal V$ of regular languages and its profinite quotient $\pi\colon\widehat{A^*}\twoheadrightarrow P$ by agreement, with finitely many idempotents in $P$. Use $\mathcal W_1=\operatorname{Pol}(\mathcal V)$ and $\mathcal W_k=\operatorname{Pol}(\operatorname{co}\mathcal W_{k-1})$ for $k>1$. The preorder $u\le_k v$ preserves membership in closures of languages of $\mathcal W_k$ from $u$ to $v$. Supply either separation procedure from the transfer theorem. Adjoin [the finite morphism $\delta$](../versions/v6/structured.tex#L168-L197) to the input morphism and restrict to the image before forming any tuple monoids. Equality under $\delta$ on idempotent profinite words implies equality under $\pi$. Write $\mu$ for the augmented morphism.

Keep [the least family, deletion and fixed-tree induction](../versions/v6/structured.tex#L199-L296), omitting the name for the set of unrooted outputs. Each tree satisfies $1\le n\le |K_S|$ on each edge to $S$. The relation $D_T$ has closed graph and contains the diagonal. It gives sound realization images at the prescribed root. Full realization there on input trees follows by [attainment](../versions/v6/structured.tex#L414-L463). Indeed
$$
R_\rho(u)=\bigcup_{u\le_k v}D_S(v)
$$
is exactly what can be appended to **any** tuple at $u$ on a fresh level-$k$ edge of multiplicity one to $S$. Attach the children successively at the same $u$, applying the result at every height. At a leaf the diagonal and root condition give equality. Arbitrary bounded multiplicities are needed internally and need not give completeness.

Keep [splitting](../versions/v6/structured.tex#L298-L332) and state attainment and its input-tree consequence before the recursion. The later proof of attainment uses only the semantic relations. Describe the finite construction, prove termination, and establish the properties of $B_T$ by induction on calls. The comparison argument uses the inductive assertions at the children only. At the parent it first gives the possible outputs, then inclusion and equality of sets of powers, and hence image equality. This order removes both uses of [the separate generation lemma](../versions/v6/structured.tex#L334-L349) in the algorithm. Its assertion about rooted pairs has a local proof after the forest argument.

## Finite construction

For every root edge $\rho$ labelled $(k,n)$ to $S$ with $n<|K_S|$, let $T^+$ increase that multiplicity by one. For each $p^2=p\in K_{T^+}$ and $m\in K_S$ use the following tests.

- At $k=1$ construct the descriptions for $T^+$ and $S$. Test inseparability of $\{x\in A^*:p\in B_{T^+}(x)\}$ from $\{y\in A^*:m\in B_S(y)\}$ in this order, by $\mathcal V$ or by $\mathcal W_1$ as supplied.
- At $k>1$ construct the description for $S'$ obtained by attaching $T^+$ to the root of $S$ by a fresh level-$(k-1)$ edge of multiplicity one. Keep the inherited multiplicities. Test $(m,p)\in\operatorname{Im}B_{S'}$.

The subcalls may be shared over all candidates on the edge. Neither test refers to $i$. For each success and each $1\le i\le n$, form $g=\operatorname{merge}_{\rho,i}(p,m)$ with entry $emf$ in place of the two flanks $e,f$ at $i,i+1$. Allow $s\mapsto sg$ exactly when $s$ and $sg$ have the same root entry. Testing once per $(\rho,p,m)$ still considers every position. The proof below can supply a different actual middle for each position.

For fixed $T$, write $\operatorname{cl}(X)$ for the least subset of $K_T$ containing $X$ closed under all those permitted multiplications. Iteratively adjoin their results until the subset ceases to grow. This local notation is useful in both formulas and the product proof below. There is no need to give the multipliers a separate name. Define
$$
B_T(\varepsilon)=\operatorname{cl}(\{1\}),\qquad
B_T(wa)=\operatorname{cl}\bigl(B_T(w)\operatorname{diag}_T(a)\bigr).
$$
These data are a finite description. By induction on the length of $w$, each value consists precisely of finite products of its diagonal letters in order with any finite number of permitted multiplications interspersed. The initial and final closures include both ends. With no eligible edge only diagonal products remain.

### Termination and effectiveness

The [termination proof](../versions/v6/structured.tex#L611-L641) applies to the same family of calls. The increment respects the bound by the strict inequality, and the new edge respects the bound since every monoid is nonempty. Record the remaining counts $|K_S|-n$ but allow arbitrary nonnegative counts even for new edges, since erasure changes the monoids. From a root edge with positive count allow descent and decrement at every level, and attachment for $k>1$. Induct on maximum level, zero being immediate. Among trees admitting an infinite sequence choose one with fewest vertices. All proper subtrees admit only finite sequences. Maintain this property by choosing an edge with a successor admitting an infinite sequence. Descent is excluded. Take the decrement if it admits an infinite sequence. Otherwise the attachment must admit one and the only new proper subtree $T^+$ admits only finite sequences. Erase level-one edges and their descendants and lower surviving levels by one, keeping counts. A level-two attachment becomes descent. Other surviving moves are legal, and the vanished decrements cannot alone constitute an infinite tail. This contradicts induction. Finite branching and termination of the given separation procedure suffice.

Equality of word values is a finite-index right congruence by the formulas. Starting from $B_T(\varepsilon)$ compute the family of subsets reached by successively adjoining the results of the letter operations. The family has at most $2^{|K_T|}$ members. Compose the letter maps on this family in reading order to obtain a finite monoid of transformations including the identity. Its multiplication table, letter images and the subset of transformations taking $B_T(\varepsilon)$ to a value containing $t$ recognize the required language for each $t$. This uses only the right congruence. It requires no claim that the word values multiply exactly in the power monoid.

The finite action extends continuously to profinite words and hence so does $B_T$ into $2^{K_T}$. Each membership set becomes the closure of the corresponding regular language, since it is clopen and words are dense. No additional values occur. Thus $\operatorname{Im}B_T$ is the union of the obtained word values. For the image alone, close $\{1\}$ under the permitted multiplications **and** right multiplication by every diagonal letter. Each resulting finite product belongs to the value at the word of its diagonal letters. Conversely the initial value and all word values are contained in that closure. This computes the same image directly in $K_T$, in particular for higher-level calls, without enumerating all attained subsets.

## Correctness on the terminating family of calls

For every bounded $T$ prove that $B_T$ is a relational morphism with closed graph containing $D_T$ and that, for every fixed $t\in K_T$,
$$
\{\pi(u)^{\omega+1}:t\in D_T(u)\}
=
\{\pi(u)^{\omega+1}:t\in B_T(u)\}.
$$
Nonemptiness of these sets is exactly membership in the respective images. Include this consequence in the induction. At $T$ suppose the assertions hold for every direct call. A tree with no calls has no possible merge into it, so the following argument also covers the initial case.

### One comparison argument for all levels

Fix $\rho,i,p$ as in the construction. The outputs from all successful middles are exactly the tuples from actual merges into $T$ with this $\rho,i,p$, forgetting the profinite root. This replaces [the possible-entry criterion](../versions/v6/structured.tex#L358-L412), [the higher call](../versions/v6/structured.tex#L437-L451) as a separate corollary and [the separation test](../versions/v6/structured.tex#L568-L592).

**From an actual merge.** Take its own $h^2=h$, $p\in D_{T^+}(h)$ and $m\in D_S(z)$ with $h\le_k z$. At level one both memberships pass to the child $B$ relations by induction. Thus $h,z$ lie in the closures of the two regular languages, in order. They witness $\mathcal W_1$-nonseparation by [the pairs lemma](../versions/v6/structured.tex#L65-L81), and also $\mathcal V$-nonseparation since $\mathcal V\subseteq\mathcal W_1$. At $k>1$, complementation gives $z\le_{k-1}h$. Attainment gives $(m,p)\in D_{S'}(z)$ with the same $z$ for all of $m$ and the same $h$ for all of $p$. Inductive image equality gives success.

**From a successful comparison.** At level one the pairs lemma supplies closure witnesses agreeing on $\mathcal V$, also for the alternative test since $\mathcal V$ is Boolean and contained in $\mathcal W_1$. Apply the inductive equalities of powers separately for $p,m$. We obtain $p\in D_{T^+}(v)$ and $m\in D_S(z)$ with
$\pi(v)^{\omega+1}=\pi(z)^{\omega+1}$. Those new roots may differ from the closure witnesses. At a higher level, inductive image equality supplies $(m,p)\in D_{S'}(z)$ for one $z$. By the forward inclusion of attainment, $m\in D_S(z)$ and $p\in D_{T^+}(v)$ for some $z\le_{k-1}v$. Only the call on $S'$ is needed in this case.

Put $h=v^\omega$, $r=v^{\omega-1}=\lim_{\ell\to\infty}v^{\ell!-1}$ and $q=rzh$. We have $h=rvh$ and $q=hqh$. For $\mathcal W_k=\operatorname{Pol}(\mathcal L)$, we first get $h\le_{\mathcal L}q$. At higher levels use $v\le_{\operatorname{co}\mathcal W_{k-1}} z$ in $rvh$. At level one put $a=\pi(v)$ and $b=\pi(z)$. Powering $a^{\omega+1}=b^{\omega+1}$ yields $a^\omega=b^\omega$, whence
$\pi(q)=a^{\omega-1}b^{\omega+1}=a^\omega=\pi(h)$.

For the lift to $h\le_k q$, take a marked product over $\mathcal L$ with $\ell$ marks whose closure contains $h$. Repeat each word of an approximating sequence for $h$ exactly $\ell+3$ times. These products tend to $h$ and eventually belong to the marked product, by regularity. In witnessing factorizations some interior copy has no mark. Pass to a subsequence fixing its index and enclosing language factor, then take limits of the pieces, including the contexts around that copy. Compatibility of $\le_{\mathcal L}$ preserves membership in the enclosing closure on replacing $h$ by $q$. The whole product becomes $hqh=q$. The same holds for each relevant marked product and hence for the polynomial closure. This is the inherited [unmarked-copy step](../versions/v6/structured.tex#L389-L405).

Positive powers and limits of $(v,p)$ give $p\in D_{T^+}(r)\cap D_{T^+}(h)$ because $p^2=p$. The entry conditions supply $e\in R_\rho(r)$ and $f\in R_\rho(h)$. Reflexivity gives $m\in R_\rho(z)$. Thus
$$
emf\in R_\rho(r)R_\rho(z)R_\rho(h)
\subseteq R_\rho(q)\subseteq R_\rho(h).
$$
The first inclusion uses compatibility and the product law of $D_S$. The second follows by transitivity from $h\le_k q$. There is some $y$ with $h\le_k y$ and $emf\in D_S(y)$. Use $p$ at $h$ and this **whole tuple** $emf$ as the actual middle. The resulting entry $e(emf)f=emf$ is the required one since $e,f$ are idempotents. The untouched coordinates are the same. This proves the output assertion without requiring $m\in R_\rho(h)$.

**Why equality only at the output matters.** Take $A=\{a\}$, the trivial base, $\mu$ recording nonemptiness in $(\{0,1\},\max)$, and $T$ a single level-one edge of multiplicity one to a leaf $S$. The doubled tree and the leaf have only diagonal products. For $p=(1,1,1)$ and $m=0$ the languages are $A^+$ and $\{\varepsilon\}$. The base cannot separate them. The marked product $A^*aA^*=A^+$ belongs to $\mathcal W_1$ and separates them. No root supporting $p$ can lie below a root supporting $0$ at that level, since membership in the closure of $A^+$ is preserved. Yet the output $(1,1)$ is an actual merge with middle $1$ at $h=z=a^\omega$. This also shows why the equality of base powers by itself cannot certify success of the $\mathcal W_1$ test for an arbitrary middle.

### Products, powers and the image

Equality of root entries is preserved by left multiplication. Consequently $s\operatorname{cl}(X)\subseteq\operatorname{cl}(sX)$ for each $s\in K_T$, by applying each permitted multiplication to the left translates. For $s\in B_T(x)$, induction on $y$ gives $sB_T(y)\subseteq B_T(xy)$. At $\varepsilon$ use $\operatorname{cl}(\{s\})\subseteq B_T(x)$. For the step,
$$
sB_T(ya)\subseteq\operatorname{cl}(sB_T(y)\operatorname{diag}_T(a))
\subseteq B_T(xya).
$$
Taking the diagonal products alone gives totality, diagonal containment and the unit. Continuity and density extend these facts and closure under permitted final multiplications to profinite inputs, with closed graph.

For any actual rooted output $(h,g)$, the first implication of the comparison proof makes $g$ available. The left projection $L$ of the premise satisfies $Lg=g$ with equal root entries. If $L\in B_T(h)$, append $g$ to obtain $g\in B_T(h)$. This suffices for [fixed-tree induction](../versions/v6/structured.tex#L239-L263) with $C=B_T$, giving $D_T\subseteq B_T$.

For the reverse inclusion of powers, let $t\in B_T(w)$ on a word. Choose an actual rooted output $(h,g)$ for each inserted factor by the second implication of the comparison proof. Insert these roots into $w$ in the corresponding positions. Products in the graph of $D_T$ give $t\in D_T(u)$ for the resulting $u$. Insert from left to right. In each replacement $vy\mapsto vhy$, $v$ includes every earlier insertion and $\mu(v)$ is the current root entry. Hence $\mu(vh)=\mu(v)$. Apply the property of $\delta$ to the idempotent powers of both rotations. In $P$, suppressing $\pi$, we have
$$
(vhy)^\omega=(vy)^\omega,\qquad (yvh)^\omega=(yv)^\omega.
$$
The second equality gives $(yv)^\omega h=(yv)^\omega$ since $h^2=h$. Thus
$$
(vhy)^{\omega+1}=(vy)^\omega vhy
=v(yv)^\omega hy=v(yv)^\omega y=(vy)^{\omega+1}.
$$
Iterate. For profinite $w$, approximate by words retaining $t$ in their values and take a convergent subsequence of the resulting roots. Closedness of the graph of $D_T$ and continuity of the power give the required witness. This preserves [both rotations and the limit argument](../versions/v6/structured.tex#L499-L545). Equality of the sets of powers now gives $\operatorname{Im}D_T=\operatorname{Im}B_T$ and completes the induction.

**Agreement with v6 on every word.** The comparison proof yields exactly the multipliers in [the v6 definition](../versions/v6/structured.tex#L482-L497) after forgetting the witnessing roots. Permission to multiply depends only on $s,g$. The finite products characterized by the two closure formulas are therefore exactly the old products, for either test. This proves wordwise equality and, by continuous extension, equality on profinite inputs. The new correctness proof does not use correctness of the old algorithm.

## The remaining uses of generation

The proof of attainment can still take $\mathcal W_k=\operatorname{Pol}(\mathcal V_k)$ for any quotienting lattice at each level independently. It uses no comparison between levels, no $B_T$ and no separation procedure. The [fixed-root merge at an idempotent](../versions/v6/structured.tex#L684-L710) uses splitting and deletion exactly as before. This fact about semantic tuples does not remove the idempotence requirement on a premise in the algorithm.

Keep [expansion, joint solution and goodness](../versions/v6/structured.tex#L712-L809). Exact induction decreases the sum of remaining multiplicity increases for the old edges and the new one. The finite quotient $\alpha$ around the target $u$ gives $R(w)\subseteq R(u)$ and $D_r(w)\subseteq D_r(u)$ throughout its class. At a general $v$, require individual solvability at $v$, exclusion of all forward shortcuts throughout its class and a joint solution for all equations at one root of that class. The [product and generator arguments](../versions/v6/structured.tex#L811-L866) give goodness for finite products of the compact family consisting of the unit, diagonal letter pairs and actual rooted merge outputs. The induction for such an output uses the extra old position and restores the original middle while preserving all new entries.

Keep [the limit argument](../versions/v6/structured.tex#L868-L935). A compact set $L$ of good roots for one idempotent $t$ with $L^+$ inside the designated clopen neighborhood gives goodness throughout $\overline{L^+}$. The proof uses the two cases for expansion, exact induction when a new position is needed, and the compact cover by products of boundedly many blocks. Both the initial products and the products of blocks are nonempty. In the forest proof leaves use compactness of the generating pairs, binary nodes use products of limits, and at higher arity all children have the same idempotent label $(c,t)$. The lower-height roots with that label together with their limits are compact, and their positive products lie in the $\beta$-class of $c$ within one designated neighborhood. The uniform height bound and finitely many labels give goodness of every limit of products.

**Local conclusion after the forest.** In place of [the appeal to generation](../versions/v6/structured.tex#L937-L947), take the closed submonoid of $\widehat{A^*}\times K_T$ generated by the diagonal letter pairs and all actual rooted outputs into $T$. It consists of limits of finite products, since the closure of a submonoid is a submonoid by continuity. The unit is already among the good pairs. The diagonal belongs by products, density and continuity, so this graph defines a total relational morphism $C$. Every rooted output $(h,g)$ belongs by construction, giving the implication required of $C$ by fixed-tree induction. Hence $D_T\subseteq C$. The other inclusion follows because all generators belong to the closed graph of $D_T$. Only the first inclusion is needed. The forest lemma therefore gives goodness for each $(u,t)$ in the graph. At the prescribed $u$ the two neighborhood inclusions transfer the shortcut exclusions and the common solution, respectively. Taking $n=1$ and $1p=m$ gives attainment. There is no assertion that goodness is closed, and replacing rooted pairs by arbitrary roots coupled with the computed output tuples would lose the proof.

## Examples, scope and cost

- In [the two-position example](../versions/v6/structured.tex#L465-L474), the trivial base and nonemptiness monoid allow only two positions. No merge into this tree is possible. Apply fixed-tree induction to the diagonal graph to obtain only diagonal tuples. The realization $(0,1,1)$ at $\varepsilon$ still exists. Two separate edges of multiplicity one admit the two merges around $\mu(a)$ at $\varepsilon$ from the doubled unit premises, giving $(0,1,0)$ and $(0,0,1)$, whose product is $(0,1,1)$.
- [Strict inclusion](../versions/v6/structured.tex#L547-L566) survives. For the finite and cofinite base and the letter-set morphism, $h=a^\omega$ and $hbh$ have the same base image $\infty$. The unmarked-copy argument gives $h\le_1 hbh$. At the doubled diagonal premise the actual merge produces $g=(\{a\},\{a,b\})$, hence is available to the construction. The equality $\operatorname{diag}_T(a)g=g$ allows the multiplication after $a$. The singleton $\{a\}$ forces every root above $a$ to equal $a$, so $g\notin D_T(a)$. Yet $\pi(a)^{\omega+1}=\pi(h)^{\omega+1}=\infty$.
- [Common witnesses](../versions/v6/structured.tex#L656-L661) follow by taking the computed image on an input tree, applying attainment and projecting off $\delta$. All comparisons on a shared vertex use one profinite word there. For the transfer theorem use a single level-$j$ edge with a common recognizing morphism and the ordered pair criterion. The procedure computes a finite image over all roots. It makes no assertion of computing $D_T(u)$ at arbitrary prescribed $u$.
- [Uniformity and exact count](../versions/v6/structured.tex#L949-L988) remain unchanged. Point the use of the supplied separation procedure to the new level-one test. Varying $A,\mathcal V$ requires $\delta$ as finite data for either procedure. The exact count construction uses $\mathcal V$-separation to test the fibers of finite quotients. Neither $\alpha$ nor $\beta$ must be computed. The [applications](../versions/v6/structured.tex#L990-L1070) still use trivial $\delta$ on group bases, nonemptiness on the extensions, the finite algebra's joint recognizing morphism on that algebra or its join with a group base having decidable separation, and letter sets for the piecewise testable and commutative cases. The cited separation results remain external inputs.
- At a fixed position and premise v6 tried the fixed points of $d\mapsto edf$, exactly $eK_Sf$ by idempotence. The revised range has $|K_S|$ elements and can duplicate outputs or fail additional comparisons. The ratio per position is $|K_S|/|eK_Sf|$. Across positions the new tests can be shared, giving $|K_S|$ tests per edge and idempotent premise, with each successful output formed at all positions. A version of the old procedure sharing the tests would need the union of its position-dependent ranges. Bounds on multiplicities and the recursive calls stay unchanged. Direct image closure avoids enumerating subsets for that purpose. The regular-language construction may still require many subsets and transformations. No general improvement in time or space follows.

## Status

The direct construction and the two economies above are justified relative to the retained semantic lemmas and background hypotheses of v6. The comparison is combined, the generation argument is localized, and the finite image follows from the equality of sets of powers. No separate output set or normalized-entry condition is used. Local closure notation is optional if the product proof instead concatenates finite products using preservation under left multiplication. The proposed revision does not settle the inherited proof sketches for pairs, the morphism $\delta$, the marked-product comparison, products in the attainment argument or limits in the forest. The implementation check, full independent proof audit and external verification are separate obligations. This entry records no verdict on a revised source or on other readers' assessments.
