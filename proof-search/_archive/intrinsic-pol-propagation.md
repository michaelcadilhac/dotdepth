# A symmetric condition on a lattice and its polynomial closure

## Result

There is an unindexed condition on a quotienting lattice $\mathcal V$ that supports the old theorem's **shape**, with a stronger hypothesis. It uses two operations on a single comparison incident to a repeatable record. Both operations retain a word satisfying any further specified observations. The hypotheses involve only $\mathcal V$, finite morphisms, and an effective choice of observations on profinite words. No hierarchy, base class, future level or separation oracle for a polynomial closure occurs in the condition.

Write $X_0(\mathcal V)$ for the presentation below. Uniformly in a presentation,
$$
\begin{aligned}
 X_0(\mathcal V)&\Longrightarrow X_0(\operatorname{co}\mathcal V),\\
 X_0(\mathcal V)&\Longrightarrow X_0(\operatorname{Pol}\mathcal V)
       \quad\text{and decidable covering and separation for }\operatorname{Pol}\mathcal V .
\end{aligned}
$$
Here $\operatorname{co}\mathcal V=\{A^*\setminus L:L\in\mathcal V\}$. If the property is to give separation for its **own** class, one can use $X(\mathcal V)$ consisting of $X_0$ and a finite test for ordinary $\mathcal V$-pairs of regular fibres. This extra clause is the draft's original hypothesis. It is preserved by reversal and supplied afresh by the polynomial step. We give below a version using regular comparison observations instead of assuming a pair algorithm. Neither version claims that a separation algorithm alone constructs the presentation.

The main distinction from an indexed invariant is that the hypotheses can be checked or supplied for a class without exhibiting a path to it. The proof extends a basis of tests by one kind of comparison. When iterated from the trivial basis, it generates essentially the layered tests of [the checked proof](../positive-level-propagation-complete.md), called CP below. The construction does not eliminate growth of this basis. Its new point is the **local, symmetric interface** and the proof that it is closed under both operations, including when the input is not polynomially closed.

## 1. The presentation

Fix a finite alphabet $A$. Use CP's profinite words, closed comparisons, ordered record monoids and weakening. An effective presentation provides finite data and algorithms uniformly for the allowed finite morphisms $\mu:A^*\to M$. Require $\mu$ to recognize $\{\varepsilon\}$ and the single letters, and allow a fixed finite auxiliary morphism $\gamma$ to be included. Any given recognition can be refined by this fixed information. All operations in one calculation share $\mu$. The basis may depend on $\mu$. Every test code in one call, including any target name inside it, uses that same morphism. As for CP programs, algorithms on names must work for **every** input name satisfying its stated bounds. They need not decide whether a program is a valid name. A finite code can have several admissible interpretations as a pair of rows or tests. All guarantees are uniform for every admissible interpretation of each input occurrence, including the specified target rows when a name is used inside a test. No algorithm selects a preferred interpretation.

### Values

Take a tuple $\pi$ of finite morphism values, with compact image $Q$ and
$$
                u\le_{\mathcal V}v\ \Longrightarrow\ \pi(u)=\pi(v).
$$
Allow the one-point tuple. Require finite descriptions of closed subsets with the empty set, singletons of finite words' values, finite unions, products, emptiness and the filter $E(X)=\{e\in X:e^2=e\}$. There is no requirement to compute membership at arbitrary values. For one-point values these are Boolean operations.

### Tests at one word

A basis $\mathscr T$ has finite codes for tests. A test uses a finite ordered monoid $N$ and two downset-valued maps
$$
 D(u)\subseteq D^+(u)\subseteq N.
$$
Each entry condition on either side is closed. The maps contain $1_N$ at $\varepsilon$, and with downset multiplication as in CP,
$$
 D(uv)=D(u)D(v),\qquad D^+(u)D^+(v)\subseteq D^+(uv).
$$
Require $D(u)=D(v)$ when $u\equiv_{\mathcal V}v$. Only the required side needs this invariance. The code supplies $N$ and a literal test at $u=\varepsilon$ or $a\in A$ and $r\in N$ that must answer yes for $r\in D(u)$ and may answer yes only for $r\in D^+(u)$. The basis can be empty. It need not enumerate arbitrary closed sets. Equalities of downsets here are multiplicativity statements, with no requirement that $D(\varepsilon)$ be exactly the unit downset.

A name of a closed set $B$ within a closed $U\supseteq B$ is a program taking a finite list of tests with entries $(D_i,r_i)$ and returning a described set $Y$ satisfying
$$
 \{\pi(u):u\in B,\ \forall i\ r_i\in D_i(u)\}
 \subseteq Y\subseteq
 \{\pi(u):u\in U,\ \forall i\ r_i\in D_i^+(u)\}. \tag{N}
$$
All tests concern the same word. A name of rows takes a record as an additional input. A row system on a finite ordered monoid $L$ has closed rows $B_t\subseteq\widehat\mu^{-1}(d(t))$, $d:L\to M$ a morphism constant on comparable records. It contains $\varepsilon$ at the unit and is weakened, so $p\le q$ implies $B_q\subseteq B_p$. Cuts mean that $uv\in B_t$ implies $u\in B_p,v\in B_q$ for some $pq\ge t$. Products mean $B_p B_q\subseteq B_{pq}$. Permitted systems $U$ have products. A single named set in (N) need not have any of these row closure properties.

### Two effective constructions

**Generation.** From a name for $B$ within $U$ with $B$ admitting cuts, construct a name for $[B]$ within $U$. Here $[B]_t$ is the closure of finite products of required words with record product at least $t$, including the empty product with unit record. This part of the interface is independent of the choice of preorder.

**Idempotent comparisons in both directions.** Take names of $B$ within $U$ and $R$ within $S$ with both required systems admitting cuts and products. Fix $t^2=t$ in the first system and any $r$ in the second. For each choice
$$
 L(h,z)=(h\le_{\mathcal V}z)\qquad\text{or}\qquad
 L(h,z)=(z\le_{\mathcal V}h)
$$
construct a single-set name (N) for
$$
\begin{split}
 B_L&=\{H\in B_t:H^2=H,\ \exists Z\in R_r\ L(H,Z)\},\\
 U_L&=\{h^\omega:h\in U_t,\ \exists z\in S_r\ L(h,z)\}.
\end{split} \tag{I}
$$
Closedness follows by compactness and continuity. The lower bound implies the upper one as a set inclusion because $H^\omega=H$. The permitted comparison is made **before powering**. The answer is observed at the power, which stays at $t$. In particular this operation does not require an incoming star at one fixed word. The external tests are those in $\mathscr T$.

This finishes the definition of $X_0$. It already explains complement stability. Complement reverses the two comparisons, keeps mutual agreement and preserves value invariance. Reuse the basis, generation and the two algorithms with their roles exchanged.

## 2. Elementary operations on names

Several operations need no further assumption.

* For a finite product of named sets distribute each required test entry over a list of child entries whose product dominates it. Use the simultaneous name on each child, then multiply the answers and take the finite union. The two multiplication laws give the respective inclusions. Empty products use literal tests at $\varepsilon$. Unions take unions of answers. An individual result can be put within a larger permitted row whenever the semantic containment has been proved.
* A list of tests can be **stored** in the record. Replace $l$ by $(l,F)$ for a tuple of downsets, requiring $F_i\subseteq D_i(u)$ on the required side and $F_i\subseteq D_i^+(u)$ on the permitted side. Append all the entries of these finite downsets to the name. Cuts follow by taking the full required downsets on the two factors. Products follow from the two multiplication laws. At an actual idempotent the full required tuple is idempotent. For any idempotent tuple $F$ supported on the permitted side at $h$, every positive power of $h$ still supports it, hence so does $h^\omega$ by closedness.
* Exact internal products are available by CP, “Exact records inside the proof”. For clarity, allow required rows without weakening internally. To use a public constructor take the finite union over stronger records, keeping the weakened permitted system. The weakened exact closed products equal the public closed products of the weakened rows, by monotonicity and passage to a subsequence of constant stronger record. The returned name covers every exact required product. The same wrapper for (I) includes every required exact pair and does not change its permitted system. At the public output take unions over the stronger final records. These translations preserve cuts and products when required. They do not apply a rank estimate to a weakened product.
* A name on all $\mu$-fibres with identical required and permitted rows is available. Put just $\varepsilon$ and the letters in their own image rows, using the literal tests and emptiness for other rows. Use all fibres as permitted rows. The distinct literal images force the specified representative. Apply generation and density. The same construction works on any refined discrete record morphism mapping down to $\mu$.

## 3. Extending the tests for the polynomial step

Put $\mathcal W=\operatorname{Pol}(\mathcal V)$. Keep $\pi$ and its operations, since $\mathcal V\subseteq\mathcal W$. Keep every test in $\mathscr T$. Adjoin one kind of test, coded by **any old name** of $R$ within $S$ with required cuts and products. Use its record monoid and set
$$
 D_R(u)=\{r:\exists v\in R_r,\ u\le_{\mathcal W}v\},
 \qquad D_R^+(u)=\{r:\exists v\in S_r,\ u\le_{\mathcal W}v\}. \tag{A}
$$
Call the enlarged basis $\mathscr T'$. No new name is needed to specify a new test. Each membership condition is closed by compactness. Weakening gives downsets. Multiplication in one direction follows by concatenation. In the other direction transfer the prescribed cut of $u$ to this particular upper word, then cut its required record. CP, “Cuts of profinite words”, applies because $\mathcal W$ is a lattice closed under ordinary concatenation. The required side is invariant under $\mathcal W$-equivalence by transitivity. Old tests are invariant there too.

**Literal algorithms.** At $\varepsilon$, use the outgoing operation (I) for $\mathcal V$ on the exact all-fibre system at $\mu(\varepsilon)$ and the named target. Test nonemptiness with no additional tests. All possible first words are $\varepsilon$. We have $\varepsilon\le_{\mathcal W}z$ iff $\varepsilon\le_{\mathcal V}z$, by insertion at the unit. At $a$, every upper has a factorization $uav$ with $\varepsilon\le_{\mathcal W}u,v$, and conversely. Indeed intersect the first $n$ tests of $\mathcal W$ true at $\varepsilon$ into $J_n$, use $J_naJ_n\in\mathcal W$, and pass to a subsequence of cuts as in CP, “Literal programs”. Enumerate three target records with product dominating the demand. Use the unit algorithm at the two ends. For the middle check its $\mu$-image is $\mu(a)$ and its old empty-list answer is nonempty. This forces the actual permitted word $a$. Required cuts and permitted products give both guarantees.

## 4. Generation for the enlarged basis

Take any $\mathscr T'$-name of $B$ within $U$ with required cuts. In a query separate the new tests (A) from the old tests. For the new tests store tuples of downsets as in §2, then restrict the supplied name to old additional tests. This is an old name of the decorated rows $A(B)$ within $A(U)$, with precisely the indicated required rows. Use old generation for the initial exact closed products $Q_0$. With no new tests the old generation alone suffices.

Use the semantic rounds of CP, “Semantic saturation”, with the single premise
$$
 H^2=H,\quad (H,t)\in Q_n,\quad t=(l,F)=t^2,\quad
 Z\in(R_a)_r,\qquad H\le_{\mathcal V} Z. \tag{S}
$$
The record $g$ changes only $F_a$ to $F_a\cup F_a(\downarrow r)F_a$. Use all exact middle records $r$. Denote the added pairs by $C_n$. Form $Q_{n+1}$ by taking exact closed products of $Q_n\cup Q_n C_n Q_n$.

**Applicability of the semantic lemma.** CP's first-case argument works with an arbitrary quotienting lattice $\mathcal V$ as the insertion premise and $\mathcal W$ as the target comparison. Here are the dependencies to make this substitution explicit. Soundness uses $H\le_{\mathcal V}HZH$ and insertion into $\mathcal W$. Compactness, $tg=gt=g$, cuts, and the strict rank increase in $N$ depend only on closedness and the finite record laws. The rank bound is $b=\max_{t\in N}(|N|-|NtN|)$. In the finite approximation lemma use truth vectors of the finite lists of $\mathcal V$-tests with their two-sided quotients, ordered by inclusion. A missing mandatory pair in a failed compact cell is witnessed by a $\mathcal V$-test true at $H$ and false at $Z$. Finite subcovers give exactly the rank-dependent refinements there. Every $\mathcal W$ comparison respects the ordered observations since $\mathcal V\subseteq\mathcal W$. The retained-block forest proof then uses only the cut equality for (A), these observations and their insertion closure. Exhausting the finite lists gives, for every $(x,l)\in[B]_{\rm ex}$, some $(x',(l,F))\in Q_b$ such that
$$
                    x'\equiv_{\mathcal V}x,\qquad D_R(x)\subseteq F
$$
componentwise for the new tests. Thus all old required tests and the value of $x$ survive. No equality of representatives at the new preorder has been inferred.

**Computing the additions.** Use the old outgoing operation (I) with $Q_n$ and $R_a$ at $t,r$ to name the first words in (S). Its permitted words are $X=h^\omega$ with $h$ at the permitted old record $t$, $z\in(S_a)_r$ and $h\le_{\mathcal V}z$. Put $p=h^{\omega-1}$. Both $p$ and $X$ retain $t$ by closed products. Since $ph=X$ and $Xp=p$,
$$
             X=phX\le_{\mathcal V}pzX,\qquad X(pzX)X=pzX.
$$
Insertion gives $X\le_{\mathcal W}pzX$. Substituting the available upper words at $p,X$ for the two flanks gives all entries of the enlarged $g$ at this same $X$. Hence the named set can be placed within $A(U)_g$. This is the burst step. Its proof uses the **unpowered** permitted comparison and the shifted left power. The old literal $\omega+1$ block is not needed in this generality.

Use finite products and unions for the padded generators, then old generation. The required cut property is the one in CP, proved by refining against $H=HH$ at $tg=gt=g$. After $b$ rounds take the union over the tuples containing the requested new entries and ask for all the old tests there. The semantic lemma gives coverage. Each permitted answer has one first word satisfying every old and new request. This proves generation for $\mathscr T'$.

## 5. The two new idempotent comparisons

This is the step needed to use the result again. It uses **no** reverse transfer of cuts. Let $B,U,R,S,t,r$ be the inputs of (I) with arbitrary $\mathscr T'$-names. Fix a list of external $\mathscr T'$-tests at the output word. Enumerate idempotent tuples $F$ of downsets of their monoids containing all requested entries. At a required $H$ the tuple of all supported entries qualifies. For each chosen $F$ proceed as follows.

**Outgoing, $h\le_{\mathcal W}z$.** Restrict the input name of $R$ to old tests. This gives an old name on the **same** $R,S$. Use (A) with this name. Ask the new name of $B$ at $t$ simultaneously for every entry of $F$ and for this one additional test at $r$. Apply $E$ to the answer.

**Incoming, $z\le_{\mathcal W}h$.** Store the external tests at $B$ as in §2, with all downset tuples available as records. For its old-name interface append the listed entries of the record to the old additional tests and run the supplied new name of $B$. This is an old name of the actual decorated $B$ within the decorated $U$. Required cuts and products hold by §2. Use it as the target in (A). Ask the new name of $R$ at $r$ for this single comparison to record $(t,F)$. Apply $E$ to the answer.

Take the finite union over $F$ for the respective direction. In both calculations required witnesses give a returned value, since $\pi(H)$ is idempotent and $\pi(Z)=\pi(H)$. A returned value $e$ has permitted witnesses $h,z$ to the requested comparison with **this** $h$ satisfying all entries of $F$ on the permitted side. In the incoming calculation only $\pi(z)$ was returned before the filter, but $\pi(h)=\pi(z)$ follows from the comparison. Hence $\pi(h^\omega)=e$ in either case. All external entries survive at $h^\omega$ by idempotence of $F$ and closedness. This gives exactly (N) for (I).

The restriction in this proof is a wrapper on an input program. Replacing its required target by a word merely equivalent for $\mathcal V$ would not justify $z\le_{\mathcal W}h$. The wrapper keeps the original quantified sets as its contract. Nor is there circularity. A code for (A) uses only an old name, and the program called to make that old name is an already supplied total program. The two new comparison algorithms do not call themselves. New generation uses only old generation, old comparisons and finitely many operations on supplied names.

## 6. Decisions and variants of the hypothesis

Apply new generation to the literal rows for an exact all-fibre source. Use as targets in (A) the exact all-fibre **old** name. At $s$ ask every $r\in F$ at once. The bounds coincide, giving the precise set of values of common first words at $s$ with all these $\mathcal W$-upper images. Emptiness and the finite choice of accepting images give covering and separation by CP (7). This proves the two implications for $X_0$.

The finite fibre-pair clause in $X$ can be stated as follows. At every allowed $\mu$ decide for each $s,r$ whether some $u\le_{\mathcal V}v$ has images $s,r$. This is equivalent to regular separation by CP (7) with one obstacle and finite refinement. Reversing the two images supplies the clause for $\operatorname{co}\mathcal V$. The preceding paragraph supplies it for $\mathcal W$ independently of the input clause.

Here is an alternative $X_{\rm obs}$ implying separation for its own class by observing words, without a separate pair algorithm. In addition to $X_0$, require that **one** of the two orientations $\mathcal D=\mathcal V,\operatorname{co}\mathcal V$ has, for each $\mu$, the following exact test in the basis, uniformly supplied on the discrete record monoid $M$:
$$
       D(u)=D^+(u)=\{\widehat\mu(v):u\le_{\mathcal D}v\}. \tag{R}
$$
This entails a genuine multiplicativity requirement on the chosen orientation. Exact all-fibre names and finite lists of (R) decide covering for $\mathcal D$, hence separation for both orientations by pair reversal. Complement keeps the same choice of $\mathcal D$, switching its sign. Every polynomial step above supplies (R) for $\mathcal W$ by (A) with the exact old all-fibre target. Thus
$$
 X_{\rm obs}(\mathcal V)\Longrightarrow
 X_{\rm obs}(\operatorname{co}\mathcal V),\quad
 X_{\rm obs}(\operatorname{Pol}\mathcal V),\quad
 \text{decidable separation for }\mathcal V\text{ and }\operatorname{Pol}\mathcal V .
$$
In fact $X_0(\mathcal V)$ alone supplies $X_{\rm obs}(\operatorname{Pol}\mathcal V)$. No multiplicativity claim is made for the other orientation.

## 7. Initialization

**Trivial lattice.** Use one-point values and no tests for $X_0$. An old name is a nonemptiness bit between the two bounds. For generation use the finite graph on records with edges $p\to pl$ whenever the bit at $l$ is positive, accepting at records at least the demand. A required limit needs a nonempty approximating set, and every accepting path concatenates permitted words. For (I) take the conjunction of the two bits and power the first permitted word. Both comparisons are universal. Even $X_{\rm obs}$ holds directly if one adds (R), which here is the constant set $\mu(A^*)$, a submonoid equal to its square. A list of these tests is checked independently of the first word, so the same algorithms work.

**Finite quotienting lattice.** Take $\gamma$ recognizing all its tests and refine $\mu$ accordingly. Use the same one-point generation with empty basis. At (I) also check implication of the recorded truth bits in the chosen direction between the two prescribed $\gamma$-images. This is exactly the comparison for any pair in the two rows. This supplies $X_0$ and the original pair clause by finite images. No assertion of (R) for an arbitrary finite lattice is needed.

**Boolean lattice of group languages.** With CP's singleton-versus-regular separation assumption use its group tuple and descriptions $[K]_\pi$ for regular $K$, and the empty basis. The sole idempotent value is the identity. Its membership in a description is exactly the singleton test in CP, “Group languages”, giving $E$. Products and unions use regular concatenation and union. Old generation uses the path calculation there, with regular edge descriptions. Required products and limits project into the path result, and products of permitted representatives followed by a subsequence lift every limit back into the permitted row. For either direction of (I) return the identity singleton iff it belongs to both input answers at the two records. A required pair has both values equal to the identity. Conversely permitted representatives at these two values agree on the group lattice, and the first power still has value the identity. This proves $X_0$. A finite lattice added by joins and meets to these group tests is handled by the extra finite implications as above. Full base separation is not used for $X_0$, and this argument does not deduce it from the singleton hypothesis. From the first polynomial step onward even $X_{\rm obs}$ is available.

## 8. What the result does and does not propagate

Polynomial closure alone is idempotent. The useful next step from a positive class $\mathcal P$ is $\operatorname{Pol}(\operatorname{co}\mathcal P)$. If $\mathcal P=\operatorname{Pol}(\mathcal B)$ for a Boolean lattice $\mathcal B$, then $\mathcal B\subseteq\operatorname{co}\mathcal P$, hence $\mathcal P\subseteq\operatorname{Pol}(\operatorname{co}\mathcal P)$. The latter lattice contains both orientations and thus their Boolean closure. Monotonicity and polynomial idempotence now give
$$
 \operatorname{Pol}(\operatorname{co}\mathcal P)
       =\operatorname{Pol}(\operatorname{Bool}\mathcal P).
$$
The same argument needs only $\mathcal P\subseteq\operatorname{Pol}(\operatorname{co}\mathcal P)$. In particular the symmetric theorem alone iterates for pure order and Boolean group bases. For initial non-Boolean lattices this inclusion needs a separate reason.

**A failed shortcut.** Take the finite quotienting lattice $\mathcal C$ generated by the two-sided quotients of the language $K$ avoiding $aa$ over $\{a,b\}$, and put $\mathcal P=\operatorname{Pol}(\mathcal C)$. Every test in $\mathcal C$ is preserved by inserting a $b$ anywhere, since this cannot create $aa$ even in fixed contexts. The same holds for $\mathcal P$, by absorbing the insertion into an adjacent unmarked interval of a chosen product. Let
$$
 H=(ab)^\omega,\qquad p=(ab)^{\omega-1},\qquad z=p\,aa\,p.
$$
For $n\ge2$, inserting $b$ at both consecutive-$a$ gaps in $(ab)^{n!-1}aa(ab)^{n!-1}$ gives $(ab)^{2n!}$. Thus $z\le_{\mathcal P}H$ and $HzH=z$. Insertion gives $H\le_{\operatorname{Pol}(\operatorname{co}\mathcal P)}z$, while $H$ passes $K$ and $z$ fails it. Hence $\mathcal P\not\subseteq\operatorname{Pol}(\operatorname{co}\mathcal P)$ even for this polynomially closed $\mathcal P$. This example is for a quotienting lattice on the fixed alphabet.

**The first Boolean jump with basic matching.** Suppose $\mathcal P$ is polynomially closed, has $X_0(\mathcal P)$, and admits CP's basic matching for the same $\pi$ and an auxiliary $\gamma$ included in $\mu$. In fact only its operation $J_{s,b}$ from “Recovering an already chosen pair” on the description system used by the names is needed. Then $X_{\rm obs}(\operatorname{Pol}(\operatorname{Bool}\mathcal P))$ follows directly. In §3 use (A) at this new class. The literals are isolated by $\operatorname{Bool}\mathcal P$ since $\mathcal P$ contains all subsequence tests. Thus the image and the target's nonempty answer suffice. In §4 take the semantic premise $H\equiv_{\mathcal P} Z$, which preserves the old tests and value. Use the old **incoming** operation for $z\le_{\mathcal P}h$, with $\gamma$-images $c,s$ for $z,h$. Apply $J_{s,scs}$ to the answer of this operation for the given external list. A required pair passes because $H\le_{\mathcal P}HZH$, with common value and images $s,scs$. For a permitted pair put $X=h^\omega$, $p=h^{\omega-1}$ and $y=pzX$. We have $y\le_{\mathcal P}X$, $XyX=y$, and $\pi(y)=\pi(phX)=\pi(X)$ since $\pi(z)=\pi(h)$. The filter at the returned value $\pi(X)$ therefore gives $X\le_{\mathcal P}y$ for this very pair. Insertion over $\operatorname{Bool}\mathcal P$ and the same flanks prove permitted soundness. The two new operations in §5 and the decision argument are unchanged. This applies in particular to the presentations above after one polynomial step from a finite lattice or its join under unions and intersections with Boolean group tests, using CP's corresponding matching calculation. Subsequent steps have Boolean predecessors.

This gives no $X(\operatorname{Bool}\mathcal V)$ theorem. Requiring both directions with the same endpoints is stronger than choosing an orientation for a single call. In particular the proof provides no decision algorithm for the intervening Boolean levels.

**Why both ports do not require reverse cuts.** In the draft's terminology, (I) asks separately for either orientation of the one comparison used by a burst. A test for a whole row of incoming witnesses would need additional structure. Even the straightforward reversal of the cut proof fails. At $\mathcal P=\Sigma_1[<]$, $a\le_{\operatorname{co}\mathcal P}\varepsilon$ prevents transferring a marked $a$. Ordinary cuts are a distinct issue. At $\mathcal P=\Sigma_2[<]$ take $H=(ab)^\omega$ and $z=HbbH$. Both support every finite binary subsequence. Thus $H$ and $z$ agree on $\operatorname{Bool}(\Sigma_1[<])$, and insertion gives $H\le_{\mathcal P}HzH=z$. Transfer of the cut $z=(Hb)(bH)$ along the reversed comparison would give $H=pq$ with $p\le_{\mathcal P}Hb$ and $q\le_{\mathcal P}bH$. The language of words **not** ending in $b$ over the binary alphabet is $\{\varepsilon\}\cup A^*a\{\varepsilon\}$, in $\mathcal P$, and likewise for not starting in $b$. Thus $p$ ends in $b$ and $q$ starts in $b$, whereas $H$ has no factor $bb$. The contradiction concerns that reversal construction only. Section 5 always applies the forward cut rule to (A), choosing its source according to the requested orientation.

**Relation to Burst and Lift.** In [the old draft](../../src/main-flawed.tex), lines 948–1013 and 1216–1441, the difficult choice is a simultaneous realization at a repeatable record. Here the call (I) names the incident word with all current tests present. The shifted flank argument in §4 makes it a safe burst. The old extension from letters to products is reflected in §2. The stopping and completeness work still comes from CP's rank and finite-observation argument. The hypothesis is more demanding than ordinary pair computation. It neither repairs the draft's stabilization inference nor establishes its claimed complexity.
