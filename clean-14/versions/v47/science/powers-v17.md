# Recovering powers in the recursive construction · proposal v17

**Scientific decision before implementation.** The proposed appending formula, power equality, local product calculation and restricted substitution are valid. Both choices of separation procedure give the same set of outputs for each fixed edge, position and idempotent premise. The two recursive guarantees alone do **not** justify the unrestricted substitution. The example below gives the precise counterexample and its scope. I found no outstanding proof obligation in the proposal. Verification of an edited manuscript remains separate.

| Input | SHA-256 |
| --- | --- |
| [Proposed claims](../reviews/complete-proof/claims-v17.md) | 7562829af814810683e2b870dfdf504956447a6865f8f08d7e7dd952bfe577ef |
| [Preceding complete proof](../versions/v16/complete.tex) | 37fe4b3d02f3bf9906b25f31a0b98a3274da4c9a6a21bda0a4769bbe3580f9ff |
| [Preceding PDF](../versions/v16/complete.pdf) | 2ba93b017d89c23933af78af645f20c451adba12b866fd7ac41cbbc9ced8c38e |

This record continues the [v16 verification](complete-v16.md) and the [verified external inputs](../reviews/complete-proof/sources-v14.md). I reconstructed the appending formula, rotations and failure of unrestricted substitution from the claims and the specified matrix monoid before seeing the proposed calculation. The example uses the whole extra matrix-unit class as requested. No additional external theorem is used.

## Setting and conclusion

Retain [§1](../versions/v16/complete.tex#L41-L193). Let $A$ be finite, $H=\widehat{A^*}$, and $\mathcal V$ a quotienting Boolean algebra of regular languages. The continuous quotient $\pi:H\twoheadrightarrow P$ by agreement on their closures has finitely many idempotents. Use $\mathcal W_1=\operatorname{Pol}(\mathcal V)$ and $\mathcal W_{j+1}=\operatorname{Pol}(\operatorname{co}\mathcal W_j)$. All lattices are bounded and closed under both word quotients. The associated closed preorders preserve products, complementation reverses them, and $\le_{\mathcal V}$ means equality in $P$. Assume a decision procedure on regular inputs for separation by $\mathcal V$ or by $\mathcal W_1$.

Use [Lemma 1.7 and augmentation](../versions/v16/complete.tex#L236-L285). Adjoin $\delta$ to the input morphism, restrict to the image and denote the resulting finite surjection and its continuous extension by $\mu$. For $s,t\in H$ we will use
$$
\mu(s)=\mu(t)\ \Longrightarrow\ \pi(s^\omega)=\pi(t^\omega).
$$
Indeed their idempotent powers have equal $\delta$-images. Put $F(w)=\pi(w)^{\omega+1}$ in this record. The factorial powers and hence $F$ are continuous. No computation of arbitrary elements of $P$ is required.

Use the unchanged [trees and generated graphs](../versions/v16/complete.tex#L295-L395). On every edge $(k,n)$ to $S$, $1\le n\le |K_S|$. An eligible root edge $\rho$ has $n<|K_S|$, and $T^+$ increases that $n$ by one. Positions carry whole tuples of $K_S$ and all tuple products are coordinatewise, in order. Write $t_0$ for the root coordinate of $t$. For $U=D_T^{-1}(t)$ the two requested properties are
$$
U\subseteq C,\qquad F(C)=F(U).
$$
A recognizable $C$ is given by finite monoid table, letter images and accepting subset. It equals the closure of its regular trace. Given coverage, power equality amounts to $\forall w\in C\ \exists v\in U$ with $F(v)=F(w)$. It immediately forces $C=\varnothing$ if $U=\varnothing$. The comparison and substitution below allow independent recognizable answers satisfying just these properties. They require no matching of the root coordinates of their extra points, no simultaneous choice for different requests and no preservation in contexts as an induction hypothesis.

## Appending and replacing a factor

**[Appending](../reviews/complete-proof/claims-v17.md#L180-L187).** Fix an actual merge at $\rho,i$ with premise $p^2=p\in D_{T^+}(h)$, $h^2=h$, $h\le_k z$, middle $m\in D_S(z)$ and output $g=\operatorname{merge}_{\rho,i}(p,m)$. For every $v$ with this same $p\in D_{T^+}(v)$, project $p$ keeping the left flank $e$, deleting the right flank $f$ and retaining all unaffected entries. By deletion this gives $L\in D_T(v)$. Idempotence gives $e(emf)=emf$ and fixes each untouched entry under squaring. Hence $Lg=g$ and products give $g\in D_T(vh)$. Now $\mu(v)=p_0=\mu(h)$, so $\pi(h)=\pi(h^\omega)=\pi(v^\omega)$. Consequently
$$
\pi(vh)=\pi(v)\pi(v^\omega)=F(v).
$$
This is equality of the image of the appended root with the power of the original image. No idempotence of $v$ or $vh$ is needed.

**[The identity used inside products](../reviews/complete-proof/claims-v17.md#L270-L287).** For $x,w,y\in H$ with $\mu(w)^2=\mu(w)$ put $d=w^\omega$. Since $\mu(wd)=\mu(w)$, the two rotations have equal finite images in pairs, $xwdy$ with $xwy$ and $yxwd$ with $yxw$. Apply the implication above to both pairs. Suppressing $\pi$ in $P$ yields
$$
(xwdy)^\omega=(xwy)^\omega,\qquad
E=(yxw)^\omega=(yxwd)^\omega.
$$
Every positive power of $yxwd$ absorbs $d$ on the right, so $Ed=E$. The finite identities $(ab)^n a=a(ba)^n$ pass to the factorial limit. Taking $a=xw$, $b=y$ gives
$$
(xwdy)^{\omega+1}
=(xwy)^\omega xwdy
=xwEdy
=xwEy
=(xwy)^{\omega+1}.
$$
Thus $F(xw^{\omega+1}y)=F(xwy)$. Only the chosen factor needs idempotent finite image. In particular, if $\pi(v)=F(w)=\pi(w^{\omega+1})$, multiplicativity permits replacing $w^{\omega+1}$ by $v$ inside this equality. This is the first point where the extra points of a neighborhood must be controlled for substitution.

## Calls, comparisons and the finite image

Induct on the [terminating calls](../versions/v16/complete.tex#L584-L655) for the image and neighborhood together. The additional intersection is a finite operation. The calls remain descents to $S$, decrements to $T^+$ at any level including the extra requests for substitution, and attachments at $k>1$. As in Lemma 3.6 allow arbitrary nonnegative integer counts, then induct on the maximum level. Among trees admitting an infinite sequence choose one with the fewest vertices. Its proper subtrees terminate. Prefer a decrement admitting an infinite continuation, which keeps those subtrees. Otherwise a continuing attachment adds only the terminating $T^+$ as a new proper subtree. This gives an infinite sequence without descents if any infinite sequence exists. Erasing level one and lowering other levels turns level-two attachments into legal descents, preserves higher attachments and surviving decrements, and drops only level-one decrements. These cannot form an infinite tail because they exhaust a finite sum. This contradicts the lower-level assertion, starting at level zero with no moves. Actual branching is finite. Independent choices mean a finite answer per request, fixed when used, with no search through all recognizable sets.

For an eligible edge compare every idempotent $p\in K_{T^+}$ against every $m\in K_S$. The comparison is independent of $i$. Use every success at all $1\le i\le n$. The [proof of Lemma 3.7](../versions/v16/complete.tex#L665-L753) has the following dependencies.

1. **Level one.** Test the trace for $p$ against that for $m$, in this order. An actual merge puts $h,z$ in the respective closures by coverage. Since $h\le_1 z$ and $\mathcal V\subseteq\mathcal W_1$, Lemma 1.2 gives inseparability by either class. Conversely success for either oracle gives two points in the respective closures agreeing on the Boolean base. Use power equality separately to obtain $p\in D_{T^+}(v)$ and $m\in D_S(z)$ with $F(v)=F(z)$. No root-coordinate intersection is needed for either comparison. The new roots need only have equal powers.
2. **Higher levels.** Attach $T^+$ to $S$ at level $k-1$ with multiplicity one. For an actual merge, the dual inclusion and complementation give $z\le_{k-1}h$. Attainment gives $(m,p)$ in the enlarged graph at $z$. Conversely a positive image test gives such a $z$ and by the fresh-edge formula some $v$ with $p\in D_{T^+}(v)$ and $z\le_{k-1}v$, together with $m\in D_S(z)$.
3. **Recovering the output.** Put $h=v^\omega$, $r=v^{\omega-1}$, $q=rzh$. Eventual periodicity gives $rv=h$, $hr=r$, hence $h=rvh$ and $q=hqh$. At level one put $a=\pi(v)$, $b=\pi(z)$. Equal $(\omega+1)$-powers imply $a^\omega=b^\omega$ by taking idempotent powers. Thus
$$
 \pi(q)=a^{\omega-1}ba^\omega=a^{\omega-1}b^{\omega+1}
 =a^{\omega-1}a^{\omega+1}=a^\omega.
$$
At higher levels compatibility gives $h\le_{\operatorname{co}\mathcal W_{k-1}}q$. In either case the [unmarked interior copy argument](../versions/v16/complete.tex#L720-L740) gives $h\le_k q$. Zero marks use the underlying preorder directly. With $s>0$ marks the approximating words can be taken nonempty, and $s+3$ copies leave an unmarked interior copy. Fix its index and enclosing factor, pass to limiting contexts by compactness, and replace that copy by $q$. The surrounding limits are both $h$, giving $hqh=q$.

Positive powers and limits keep the same $p$ at $r,h$. Taking its flanks from these two roots and using reflexivity at $z$ gives
$$
emf\in R_\rho(r)R_\rho(z)R_\rho(h)\subseteq R_\rho(q)\subseteq R_\rho(h).
$$
The first inclusion uses compatibility and products, the second transitivity. This supplies a middle, possibly changed to $emf$, for an actual merge from $p$ at $h$. The output is unchanged since $e(emf)f=emf$. The equality concerns outputs for fixed $\rho,i,p$, with the root forgotten. It gives neither a test for a particular middle at $h$ nor equality of the accepted middles of different tests. By Corollary 2.2 closing the unit under right multiplication by these outputs and the diagonal letters computes exactly $\operatorname{Im}D_T$ in finite time.

## Regular substitution for an arbitrary request

Fix a target $t$ and the [proposed substitution](../reviews/complete-proof/claims-v17.md#L270-L280). Take the regular language over $K_T$ of all sequences with ordered product $t$, recognized by multiplication. For an output symbol $g$ take the union of each singleton $\{a\}$ with $\operatorname{diag}_T(a)=g$ and one language for **every** successful contribution $\rho,i,p,m$ yielding $g$. For the latter take the trace on $A^*$ of
$$
B_p=C_p\cap\mu^{-1}(\{p_0\}),
$$
using any recursive answer $C_p$ for $p$ on $T^+$. It can differ from the one used for comparison. The $p$ in the restriction is always the premise of that contribution. Lemma 2.3 gives
$$
D_{T^+}^{-1}(p)\subseteq B_p\subseteq C_p.
$$
Thus the trimmed set retains both guarantees by inclusion. It is clopen, computed by a product of finite recognizers, and every member has idempotent $\mu$-image since $p^2=p$. Fix the finitely many contributions before substitution. No contribution means the empty language. Regular substitution, for example on regular expressions, gives a regular language $L$, and its finite recognizer presents $C=\overline L$.

**Coverage.** Each letter generator has its root in the appropriate singleton. For an actual merge $(h,g)$ the actual comparison succeeds, and $h\in B_p$, hence lies in the closure of the contributed trace. For a finite product of generators with tuple product $t$, approximate each root by words of its trace. Their concatenations lie in $L$ and tend to the product root. The empty product is included when $t=1$. Every pair $(u,t)$ in the graph is a limit of such products with eventually constant tuple $t$ by closed generation and discreteness. Hence $D_T^{-1}(t)\subseteq C$.

**Power equality on the trace.** For $w\in L$ choose a sequence $g_1\cdots g_d=t$ and a factorization $w=w_1\cdots w_d$ from that substitution. For each occurrence choose a contribution containing its factor. For a letter take $v_j=w_j=a$. For a merge contribution, power equality alone gives $v'_j$ generating $p$ with $F(v'_j)=F(w_j)$. The output calculation supplies an actual $(h_j,g_j)$ from this same $p$, allowing a different middle. Appending gives
$$
 v_j=v'_jh_j,\qquad g_j\in D_T(v_j),\qquad
 \pi(v_j)=F(v'_j)=F(w_j)=\pi(w_j^{\omega+1}).
$$
Since $\mu(w_j)=p_0$ is idempotent, the local product identity gives $F(xv_jy)=F(xw_jy)$ for every $x,y\in H$. For a letter the identity holds by equality of words, without any condition on its image. Products give $t\in D_T(v_1\cdots v_d)$. Replace the factors in order using $x=v_1\cdots v_{j-1}$ and $y=w_{j+1}\cdots w_d$ to obtain $F(w)=F(v_1\cdots v_d)$. Factors may be empty. For the empty sequence both products are units and $\varepsilon$ itself witnesses $t=1$.

**Closure.** The fiber $D_T^{-1}(t)$ is closed in compact $H$. Its continuous image under $F$ is compact and closed in Hausdorff $P$. Thus $F(L)\subseteq F(D_T^{-1}(t))$ implies the same inclusion for $\overline L$ by continuity. Coverage gives the opposite inclusion. This avoids any choice of limiting contexts. Empty fibers therefore force empty answers, including when no sequence contributes. If $A=\varnothing$, the onto image and every tuple monoid are trivial. The bound excludes all increases and the empty sequence supplies the unit.

## Omitting the intersection

Take $A=\{a,b\}$ and the monoid
$$
 M=\{1,0,e_{11},e_{12},e_{21},e_{22}\},\qquad
 e_{ij}e_{kl}=
 \begin{cases} e_{il}&j=k,\\0&j\ne k.\end{cases}
$$
Here $1$ is the identity and $0$ is absorbing. These are the two-by-two matrix units, zero and the identity under matrix multiplication. Map $a$ to $e_{12}$ and $b$ to $e_{21}$. The words $\varepsilon,aa,ab,a,b,ba$ give all six images. Take $\mathcal V$ to consist of the inverse images of all subsets of $M$. It is a finite quotienting Boolean algebra with decidable separation by enumeration. On profinite words its tests distinguish exactly the $\mu$-images, so $P=M$, $\pi=\mu$ and we can take $\delta=\mu$, identifying the augmented diagonal image with $M$.

Let $T$ have one $(1,1)$ edge to a leaf $S$. Its doubled tree $T^+$ is allowed since $|K_S|=6$. Take $p=(0,0,0)$, $m=0$ and $g=t=(0,0)$. The premise is idempotent. By diagonals and the root entry, the fibers of $p$ on $T^+$, $m$ on $S$ and $g$ on $T$ are all $\mu^{-1}(\{0\})$. At $h=z=(aa)^\omega$ the actual merge is legal by reflexivity and gives $g$. The comparison succeeds with either test. For $m$ take its exact fiber. For $p$ one may use, in particular for substitution,
$$
 C_p=\mu^{-1}(\{0,e_{12}\}).
$$
This clopen covers its fiber and has power image $\{0\}$ because $e_{12}^2=0$. Use any valid answers for the other requests. Without the intersection the contribution to $g$ contains $a$. The contribution to $\operatorname{diag}_T(b)$ contains $b$. Since $g\operatorname{diag}_T(b)=g$, the sequence of these two symbols accepts $ab$ in the substitution for $t$. Yet $F(ab)=e_{11}$ whereas $F(D_T^{-1}(t))=\{0\}$. Taking the union of contributions preserves this extra word. Also $F(a^{\omega+1}b)=0\ne F(ab)$, so the local calculation can fail without its idempotence assumption. For every genuine root $v$ of $p$, $F(vb)=0$. Thus $a\in C_p$ has no witness for the old contextual guarantee even for the single context $(\varepsilon,b)$.

**Scope of necessity.** This refutes omission for arbitrary recursive answers satisfying only coverage and power equality. It does not establish minimality of the particular restriction. In fact the literal recursive substitution with no arbitrary enlargements already keeps every result in the fiber of the target root coordinate, even if the intersection is omitted. Induct on calls. Diagonal letters have their stated root images. A trace from a recursive premise then has image $p_0=g_0$. Products give $t_0$, the unit is correct and the fiber is closed. Thus on those particular answers the intersection has no effect. The extra class in the example is permitted by the weaker specification alone.

## Consequences and placement

- Keep [generation, deletion and splitting](../versions/v16/complete.tex#L295-L449) unchanged. The simpler appending calculation belongs after deletion and splitting. The two rotations belong where substitution first needs to replace one factor inside a product. The [early preview](../versions/v16/complete.tex#L219-L234) and [neighborhood introduction](../versions/v16/complete.tex#L553-L582) should distinguish equality of powers on the two sets from the local calculation for a factor with idempotent finite image. The revised statement reduces the recursive promise. The rotation work moves, and the intersection adds one effective finite operation. No bound or improvement in runtime or length is inferred.
- [Example 3.4](../versions/v16/complete.tex#L537-L551) still distinguishes generation from realization. A saturated doubled nonemptiness edge permits only diagonals, so the idempotent $(0,1,1)$ has an empty neighborhood there. In [Example 3.8](../versions/v16/complete.tex#L825-L858), the finite/cofinite base and content morphism are unchanged. The common image $\infty$ of $h=a^\omega,hbh$ and $h(hbh)h=hbh$ give $h\le_1 hbh$ by the interior-copy argument. The doubled diagonal premise at both $h,a$ has root coordinate $\{a\}$, so the restriction retains $a$. The single-symbol sequence for $t=(\{a\},\{a,b\})$ still includes $a$, which cannot generate $t$ by the singleton test. Appending gives $t$ at $ah$ with $\pi(ah)=F(a)=\infty$, hence $F(ah)=F(a)$. Strict inclusion concerns this constructed neighborhood.
- [Attainment](../versions/v16/complete.tex#L860-L1252) depends on the semantic graphs, deletion, splitting and products for bounded quotienting lattices. Its exact induction, control of class exclusions, transfer to an idempotent center and compact forest argument are unchanged. It invokes neither the appending calculation nor recursive neighborhoods. Thus the higher-level test is acyclic. Fresh edges at the same prescribed root still give [input-tree completeness](../versions/v16/complete.tex#L500-L535). Projection forgets $\delta$ without changing realization constraints. One edge and the pairs criterion recover transfer uniformly in the level.
- [§5](../versions/v16/complete.tex#L1254-L1482) needs the same fixed finite data or, for varying inputs, an effective $\delta$ and either separation procedure. Intersection uses the already computed augmented morphism. The exact-count variant uses base separation against complements and idempotent lifting, with the single separating finite quotient witnessing termination. No computation of $F(C)$, $F(U)$ or the proof quotients $\alpha,\beta$ is involved. The group bases and their extensions retain trivial or nonemptiness recording, the effective finite algebra and its join retain joint recognition and atomwise tests, and the piecewise testable and commutative regular bases retain content recording and their respective automata and semilinear reductions. The [verification of these inputs](../reviews/complete-proof/sources-v14.md) still applies.

This is the scientific justification of the proposed revision at the researcher complete-proof stage. It makes no claim about an implementation or a later review.
