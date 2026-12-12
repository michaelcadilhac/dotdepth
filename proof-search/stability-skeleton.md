# The two least stable objects

Mathematical skeleton for a new proof of separation in the alternation hierarchy

## 1. Question and main statements

Fix a finite alphabet $A$, a surjective monoid morphism $\mu:A^*\to M$ onto a finite monoid and a quotienting lattice $\mathcal V$ of regular languages (both constants, finite unions and intersections, and two-sided word quotients). Put $\mathcal W=\operatorname{Pol}(\mathcal V)$, the finite unions of marked products $L_0a_1L_1\cdots a_k L_k$ with each $L_i\in\mathcal V$.

Work in the free profinite monoid $K$ on $A$. We use the same letter for a morphism and its continuous extension and identify regular languages with their clopen extensions when discussing $K$. Write $u\leq_{\mathcal U}v$ when every language in $\mathcal U$ containing $u$ contains $v$. Put
\[
 D(u)=\{\mu(v):u\leq_{\mathcal W}v\},\qquad
 \mathcal T=\{(\mu(u),F):u\in K,\ F\subseteq D(u)\}.
\]
The same $u$ must serve every member of $F$. The quantifiers are $\exists u\,\forall m\in F\,\exists v_m$. Singleton $F$ gives directed pairs. By compact separation, the preimages of $s,m$ are $\mathcal W$-separable exactly when $(s,\{m\})\notin\mathcal T$.

**Why a common source?** For scattered subwords take the joint syntactic morphism for $\{aba\}$ and $\{bab\}$ onto its image. The words $aa$ and $bb$ share the dead image $s$, since neither is a factor of either target. Each target has a singleton preimage. Both directed pairs from $s$ hold, witnessed separately by $aa$ and $bb$. The common subwords $\varepsilon,a,b,ab,ba$ are all factors of a target and none has image $s$. A profinite source below a length-three word is finite, since the length-at-least-four test excludes every infinite word. Thus the two-element support fails.

**At a word.** Allow a family of subsets $F\subseteq M$ at each $u$. Start with $\{\mu(u)\}$, allow subsets, products at concatenated words and limits, and impose stability
\[
 h^2=h,\quad F^2=F\text{ available at }h,\quad h\leq_{\mathcal V}z
 \quad\Longrightarrow\quad F\cup F\{\mu(z)\}F\text{ available at }h.
\]
Products of subsets of $M$ are setwise. Write $P$ for the least such closed relation. The first theorem identifies it.
\[
 \boxed{P(u)=2^{D(u)}\quad\text{at every }u.} \tag{1}
\]

**At a finite state.** A refinement is a surjective morphism $\lambda:A^*\to N$ to a finite monoid with $\mu=p\lambda$. A directed pair for $\lambda$ is $(\lambda(h),\lambda(z))$ for some $h\leq_{\mathcal V}z$. At present we work on the given alphabet. Let $S^\lambda$ be the least family of sets satisfying
\[
 p(x)\in S_x,\qquad S_xS_y\subseteq S_{xy},\qquad
 S_e\{p(y)\}S_e\subseteq S_e
 \quad(e^2=e,\ (e,y)\text{ a directed pair}).
\]
These conditions define a stable relational expansion. Intersect solutions pointwise to obtain the least one. The second theorem is
\[
 \boxed{D(u)=\bigcap_{\lambda} S^\lambda_{\lambda(u)}.} \tag{2}
\]
More precisely, given any finite observation $\beta:A^*\to H$, some $\lambda$ refining $(\mu,\beta)$ satisfies
\[
 \forall u\ \exists h\quad
 (\mu,\beta)(h)=(\mu,\beta)(u),\qquad
 D(u)\subseteq S^\lambda_{\lambda(u)}\subseteq D(h). \tag{3}
\]
This persists under further refinement. With $\beta$ trivial it gives exactly $\mathcal T$ by reading all subsets at every state. It need not give equality at each word. The choice of refinement may depend on $\beta$.

**Effective result.** Over the trivial base compute $\mathcal T$ for $\Sigma_j[<]$ at every $j>0$, and construct one correct stable expansion and one finite family of tests giving separators for all separable pairs recognized by $\mu$. The extension in §8 treats other bases. The semantic theorems for a single step require no decidability assumption.

## 2. What must be kept together?

The basic profinite facts needed below are compactness, the basis of finite morphism preimages, continuity of multiplication, and density of words. Finite observations are directed by joint refinement. For compact $X,Y$, one $\mathcal U$-language contains $X$ and misses $Y$ iff no $x\in X,y\in Y$ satisfy $x\leq_{\mathcal U}y$. Intersect finitely many distinguishing tests for each $x$, then take a finite union. The order respects multiplication by quotient closure.

Use three elementary polynomial facts. Polynomial closure is a quotienting lattice closed under ordinary and marked products. Transfer a cut $uv\leq_{\mathcal W}w$ to $w=xy$ with $u\leq_{\mathcal W}x,v\leq_{\mathcal W}y$ by compactness of cuts and concatenation of tests. Thus $D(uv)=D(u)D(v)$. Finally
\[
 h\leq_{\mathcal V}z\implies h^{\omega+1}\leq_{\mathcal W}h^\omega z h^\omega
\]
by replacing an unmarked copy in a sufficiently long power, with both flanks of idempotent image in a common recognizer for the product and factor quotients. Include the proof with finite representatives, including the empty word. Consequently $u\mapsto 2^{D(u)}$ satisfies word stability. Closedness follows by projecting each compact set of comparisons. This proves soundness in (1).

**Do not take unions during generation.** In the six-element monoid of matrix units with zero and identity put $f=e_{11},g=e_{22},j=e_{12}$. At $h=a^\omega$ with $a\mapsto j,b\mapsto e_{21}$ and trivial $\mathcal V$, the images $0,f,g,j$ all occur above $h$ (use $h,(ab)^\omega,(ba)^\omega,(ab)^\omega a$ and scattered subwords). The local family $2^{\{0,f\}}\cup 2^{\{0,g\}}$ is closed under products, weakening and every individual insertion since $fMf\subseteq\{0,f\}$ and likewise for $g$. Its union misses $fjg=j$. This is a local example, with no claim that this is the global least relation.

## 3. From finite states to words

A finite approximation to $P$ must still remember *families*. On $N$ perform exactly the word closure with $x$ in place of $u$, seed $\{p(x)\}$, no limits and the rule
\[
 F\mapsto F\cup F\{m\}F\quad\text{at } e^2=e,\quad F^2=F,\qquad
 m\in J_e=\{\mu(z):\lambda(h)=e,\ h\leq_{\mathcal V}z\}.
\]
Call the least resulting family at $x$ $P^\lambda(x)$. Availability of $F$ at $e$ and the comparison may initially use different representatives. This is precisely the information lost at this quotient. Every stable expansion $S$ gives an upper bound $P^\lambda(x)\subseteq 2^{S_x}$ by the triangle. No converse is required.

There is also a useful relaxation. Keep just a finite list of $\mathcal V$-tests and all their two-sided quotients, with truth morphism $\tau$. Require $\lambda$ to refine $\tau$. Replace the comparison in $J_e$ by $\tau(h)\leq\tau(z)$, obtaining $J_e^\tau$. Then $U_e=\{z:\tau(e)\leq\tau(z)\}$ belongs to $\mathcal V$, where $\tau(e)$ denotes the projection of $e$. It contains the entire preimage of $e$ and $\mu(U_e)=J_e^\tau$. The families can only grow. This version uses computable finite data even when the exact directed pairs of $\lambda$ are unavailable.

**Finite completeness lemma.** $D(u)\in P^\lambda(\lambda u)$ for every $\lambda,u$.

*Proof.* At any state $x$, call a language $L\in\mathcal W$ usable with $F\in P^\lambda(x)$ if $\mu(L)\subseteq F$. We construct a finite list covering all words of that state. Products of these languages work by multiplication. Choose $U_e\in\mathcal V$ containing $\lambda^{-1}(e)$ with $\mu(U_e)\subseteq J_e$ by compact separation. At an idempotent state, an idempotent $F$ admits the simultaneous update $F\cup FJ_eF$. Indeed each single update absorbs $F$ on both sides and dominates it. Their product dominates each, so weaken (keep $F$ if no update). Thus for two outside languages with the same such $F$, the language $L U_e L'$ is usable at $e$.

For the unit choose $U\in\mathcal V$ containing $\varepsilon$ with $\mu(U)\subseteq D(\varepsilon)$. Here $\varepsilon\leq_{\mathcal W}z$ iff $\varepsilon\leq_{\mathcal V}z$, by zero marks. Insert all these middle images at the unit starting from $\{1\}$. This covers $\varepsilon$, and $UaU$ covers each letter with the product of the two unit supports and $\{\mu(a)\}$.

With the relaxed comparison take $U=U_1$ instead. Its images can all be inserted at state $1$ because they belong to $J_1^\tau$. This version need not certify those images at the word $\varepsilon$.

Use finite Simon trees on the states of the letters. By induction on height, keep finite lists for each state, covering all products of that height or less. Binary nodes use concatenation. At a node with many children their common state is idempotent $e$. Each child is covered by a list member with support $F_i$. Here is the only unbounded-product argument.

* Divide the sequence into blocks of fixed length $r$ and a shorter tail. Choose $r>2^{3|2^M|}$, so every full block has an interval whose product of supports is idempotent. Indeed apply finite Simon to the supports. A tree of height at most $3|2^M|$ with this many leaves cannot be binary. Color each block by one such product $F$ and mark its interval.
* Take the first remaining block and the last remaining block of its color. If they coincide, concatenate that block. Otherwise keep the prefix before the first marked interval and the suffix after the last one. For the two marked intervals use the product languages and put $U_e$ between them. The intervening nonempty product has state $e$. For an empty intervening product just concatenate the two intervals. Omit empty prefixes and suffixes. In every case the result is usable at $e$.
* Discard the consumed blocks and repeat. Each pass eliminates a color. At most $|2^M|$ passes and the bounded tail suffice, so finitely many languages suffice at this height.

Simon's uniform height bound now gives finite lists. Their clopen unions cover the corresponding profinite preimages by density. Any covering language containing $u$ contains its upper words. Weaken its support to $D(u)$. This proves the lemma without a bound on saturation rounds. In the relaxed case we can list all languages used, or any finite superset within $\mathcal W$. Each pass uses at most $2r$ old list members and one middle language, and the tail uses fewer than $r$ members. Iterate this finite recipe for $3|N|$ heights, retaining earlier languages.

## 4. Why the finite approximations converge

**Uniform algebraic bound.** A round adjoins all single insertions and closes under products, subsets and, on words, limits. Round zero is the closed multiplicative seed with weakening. In the finite monoid $E=2^M$, let $d(F)$ be the largest number of strict enlargements along a path ending at $F$ using arbitrary two-sided products and steps $F\mapsto G=F\cup FJF>F$ at $F^2=F$. Put $b=\max d$. Products cannot increase $|FE|$. For an enlargement $FG=GF=G$, and multiplication by $G$ maps $FE$ onto $GE\subseteq FE$, increasing each element weakly and $F$ strictly. Equality would give a permutation, impossible. Thus $d$ exists and is computable by contracting zero-weight cycles.

At either a word or a state, every generated $F$ is contained in some $F'$ available by round $d(F')$. Induct on rounds. For products multiply the larger supports, since depth of a product dominates that of each factor. For limits pass to a constant larger support on a subsequence. For an insertion at an idempotent, power the larger support to its idempotent power, still containing the old idempotent $F$, still at the same source and available by its depth. Apply the same middle there. Either nothing changes or depth increases strictly. This proves the invariant through weakening as well. In particular both constructions stop by $b$.

**Fixed-round convergence.** At every round $n$ the word relation is the intersection of the pulled-back finite relations for all refinements. They decrease under refinement since comparisons and all operations project. This is clear at the seed. For a new generator at a fixed word $u$, availability in every refinement forces $u^2=u$ and forces the comparison source to equal $u$ in the limit. Indeed pass to a cofinal sequence of joint morphisms, fix the finite choices along a subsequence, and take a convergent subsequence of comparison witnesses. All previous cells then agree. The old support belongs at $u$ by induction. The reverse inclusion is projection.

To justify this argument through product generation, fix any coarse observation $\beta$ and use refinements also recording it. The image of closed generation is finite generation of the image followed by weakening. The compact generating sets pulled back to words decrease, so their finite images stabilize at the image of their intersection. Consequently the generated images agree eventually too. Here the pullback of a generated finite table need not itself be generated by the pulled-back generators. Only equality of the images at $\beta$ is used. Vary $\beta$ to determine the closed word relation.

The same convergence holds for the relaxation if we exhaust **both** all finite observations and all $\mathcal V$-tests, by taking successive joint refinements. Each individual comparison test then holds in the limit. For a fixed finite observation the possible projected insertion premises (old value, middle, observed source) also eventually coincide with the genuine ones. Indeed take the same subsequence argument before product generation, retaining the middle and the old value.

Apply convergence at the common bound $b$ to the finite completeness lemma. This proves (1). The domination invariant and soundness give the sharper bound $d(D(u))$ for the full support. No such claim is made for arbitrary subsets.

## 5. Exact finite observations and a stopping criterion

By finite completeness every stable expansion is complete. To prove (3), for each $h$ choose one $\mathcal W$-language $L_h$ containing $h$ with $\mu(L_h)=D(h)$ by compact separation. Take a finite subcover of the clopens $L_h\cap(\mu,\beta)^{-1}((\mu,\beta)(h))$. Use only the languages $L_h$ and their two-sided quotients as tests. Their truth vectors give a finite morphism $q$ ordered by inclusion of true tests. Put $\lambda=(\mu,\beta,q)$ onto its image, and write $q_x$ for the last coordinate. Define
\[
 \rho_q(x)=\{p(y):q_x\leq q_y\}.
\]
For **any** finite quotient-closed list of $\mathcal W$-tests this contains $p(x)$, respects products and satisfies the triangle. For a directed pair $(e,y)$ with $e^2=e$, polynomial insertion gives $q_e\leq q_eq_yq_e$, even if the source word is not idempotent. Increase both outside values to obtain the triangle.

For the chosen list and $u$ covered at $h$,
\[
 D(u)\subseteq S^\lambda_{\lambda(u)}
 \subseteq \rho_q(\lambda(u))\subseteq\mu(L_h)=D(h).
\]
The last inclusion uses the test true at $u$. Further refinements pull back stable expansions, so the least sets only shrink. This proves (3). Varying $\beta$ and using closedness of $\{h:m\in D(h)\}$ gives (2).

**Limit of this assertion.** Let $\mu$ record unary parity and $\mathcal W=\Sigma_2[<]$. For every finite refinement choose $n>0$ with $e=\lambda(a^n)$ idempotent. Then $n$ is even. Every $\Pi_1$-test true at $a^n$ is true at $a$ by downward closure under scattered subwords. Thus $(e,\lambda(a))$ is directed, forcing odd parity into $S^\lambda_e$. One insertion also puts the support of both parities in $P^\lambda(e)$. Yet $D(a^n)$ contains only even parity, since a $\Sigma_2$-test isolates $a^n$. No single finite refinement is exact at every word.

**Effective selection.** Given $\mathcal T$ and an enumeration of $\mathcal W$, enumerate increasing finite lists with quotient closure. Set $\beta$ trivial. Stop when $(p(x),\rho_q(x))\in\mathcal T$ for every $x$. The preceding argument guarantees termination. Correctness means that for each $x$ some $h$ of image $p(x)$ realizes the whole set. Completeness applies to every representative. For $X=\mu^{-1}(I)$ take $U_I=q^{-1}(\uparrow q(X))$. This is a union of intersections of tests and contains $X$. Its image is the union of $\rho_q(x)$ for $p(x)\in I$. Any $\mathcal W$-superset of $X$ contains the sources certifying these sets and their upper witnesses, so contains their images in its image. This proves simultaneous separation and membership once $\mathcal T$ is computable. No least language is claimed.

## 6. Why the computation needs more than morphisms

For the trivial base put $\mathcal P_1=\operatorname{Pol}(\{\emptyset,A^*\})$, $\mathcal V_1=\{\emptyset,A^*\}$ and $\mathcal V_i=\operatorname{co}\mathcal P_{i-1}$, $\mathcal P_i=\operatorname{Pol}(\mathcal V_i)$ for $i>1$. Take the old value $t=(s,F)$ and a proposed middle $m$. Writing $Q$ for the relation produced so far, the test we will justify in §7 is
\[
 \exists h,z\quad t\in Q(h),\quad \mu(z)=m,\quad h\leq_{\mathcal V_i}z.
\]
The comparison for a new insertion at level $i>1$ asks whether some $h$ already carrying the entire old information has a lower successor $z$ of prescribed image. Reversing it asks which **old information** occurs above $z$ at level $i-1$. An intermediate relation may have many values at one word. A morphism alone cannot be substituted for it.

Use finite ordered monoids of values. A relation $R$ gives a downset $R(u)$ with closed graph. Write $[B]$ for closed multiplicative generation with weakening. A relation $S$ on $D$ used to supply upper values satisfies $1\in S(\varepsilon)$ and $S(uv)=S(u)S(v)$, where from here on the product in a downset monoid is $FG=\downarrow\{fg:f\in F,g\in G\}$. Put $E=\mathcal D(D)$ with unit $\downarrow1$. Define
\[
 D_{\mathcal W}^S(u)=\bigcup_{u\leq_{\mathcal W}v} S(v),\qquad
 (R\uparrow_{\mathcal W} S)(u)=
 \{(l,F):l\in R(u),\ F\in E,\ F\subseteq D_{\mathcal W}^S(u)\}.
\]
Cut transfer shows that the full supports multiply exactly. Their membership sets are closed by compactness. The new coordinate keeps the old $l$ at the very same $u$.

**The same characterization with a parameter.** This is a semantic lemma. We do not assume an algorithm for supplying its decorated generators. The two identities below explain how to obtain them from letters and from a preceding insertion. Let $B$ be a closed weakened relation on $L$ with $1\in B(\varepsilon)$. Start with $[B\uparrow_{\mathcal W}S]$. Perform the word rounds on $t=(l,F)=t^2$ at $h^2=h$ using $m\in S(z)$, $h\leq_{\mathcal V}z$. Replace $t$ by
$g_m(t)=(l,F\cup F(\downarrow m)F)$, then generate and weaken. Denote one round by $\Phi_i(Q,S)$ when working at level $i$. At $b=b(E)$ the result is exactly $[B]\uparrow_{\mathcal W}S$.

Here are the changes needed for the proof of §§2–4.

* The finite source is now $(\lambda u,l)$ with $\lambda$ arbitrary. Use the projection of the word seed, including $l$. Set $J_e=\bigcup_{\lambda h=e,\ h\leq_{\mathcal V}z} S(z)$. Replace $\mu(U)$ in the forest by $S[U]=\bigcup_{v\in U}S(v)$. Compact separation works since $S$ has closed graph. Products satisfy $S[UV]=S[U]S[V]$.
* Cover each compact set of generators of fixed $(e,l)$ by finitely many $\mathcal W$-languages containing a respective generator $u$ with $S[U]=D_{\mathcal W}^S(u)$. These bounds are in the projected seed. Simon now uses $(e,l)$ and the block argument uses $E$. After finite products pass to limits with fixed finite values, then weaken $l$. No cut assumption on $B$ is needed.
* The bound uses only the new coordinate. In domination, power the **entire** larger value. In convergence use arbitrary source observations, keeping $l$ among the finite values. Soundness uses that the old coordinate stays in $[B]$ and the new one is supported. For the full pair $(l,D_{\mathcal W}^S(u))$ any larger available set must coincide with the full one, and a larger old coordinate can be weakened.
* The proof also works from any sound closed multiplicative seed inside $[B]\uparrow_{\mathcal W}S$ that supplies the full supports of the generators **by the terminal round**. Indeed finite completeness needs only that the terminal finite families contain these starting bounds, which follows by projection. The algebraic bound and fixed-round convergence do not assume full initial supports.

**Starting from letters.** Write $I(\alpha)(u)=\downarrow\alpha(u)$ for a finite ordered morphism. The input to the computation is a morphism followed by finitely many rounds. Each round specifies a level, the set coordinate to enlarge and the construction of its second argument by the same means. The chosen coordinate is required to be supported above its word for that argument and level. Precisely, after permuting coordinates, $Q$ has values in $L\times\mathcal D(D)$, $S$ in $D$, and $(l,F)\in Q(u)$ requires $F\subseteq D^S_{\mathcal P_i}(u)$. The round $\Phi_i(Q,S)$ generates from all of $Q$ and all its insertions, leaving $l$ unchanged at insertion. All relations so constructed admit cuts. To check this for an insertion at $h=uv=hh$, cut one copy and keep the updated value on the other using $tg_m(t)=g_m(t)t=g_m(t)$. Extend to products and limits by openness of multiplication and the fact that a cut of a finite product falls in a factor. Prove both by finite-word approximation. For a construction $T$ starting at $\tau$, $T(a)=T(\varepsilon)(\downarrow\tau(a))T(\varepsilon)$ because a letter is isolated and cannot be an inserted idempotent.

Write $I_0=D_{\mathcal W}^{T}(\varepsilon)$. At the unit the simultaneous update from $\downarrow1$ supplies $I_0$, using the zero-mark observation. Compact separation gives $U\in\mathcal V$ containing $\varepsilon$ with $T[U]=I_0$. The language $UaU$ and products give
$D_{\mathcal W}^{T}(a)=I_0T(a)I_0=I_0(\downarrow\tau(a))I_0$.
Thus the terminal construction from literal morphism values has the full generator supports required above. The same argument works with any $A_T(a)$ satisfying $T(a)=T(\varepsilon)A_T(a)T(\varepsilon)$ in place of the principal downset.

**Two identities.** Fix $T$ and $k$, abbreviate $R^T=R\uparrow_{\mathcal P_k}T$, and let $\Psi$ be $b(\mathcal D(D))$ rounds at $k$ with $T$ on the new coordinate ($D$ is the value monoid of $T$). Then
\[
 I(\alpha)^T=\Psi(I((\alpha,\downarrow\tau))),\qquad
 \Phi_i(Q,S)^T=\Psi(\Phi_i(Q^T,S)).
\]
For the first let $B$ be $I(\alpha)$ restricted to letters and the unit. Attach the initial principal downsets of $\tau$ and use the preceding paragraph. For the second identity take $B$ to consist of $Q$ and its new inserted generators with weakenings. Attaching the full new support at an idempotent word preserves idempotence by cut transfer. It commutes with inserting in the old coordinate, in both directions by weakening and projection. Apply the parameter theorem. This explains why the new block follows **each** old round. Neither identity inspects the contents of an intermediate relation.

## 7. Computing the occurrences

Compute $\{t:\exists u,\ t\in Q(u)\}$. Initial occurrences come from finite products of letter images and weakening. At each round add $g_m(t)$ for idempotent $t$ with strict update if
\[
 \exists h,z\quad t\in Q(h),\quad m\in S(z),\quad h\leq_{\mathcal V_i}z. \tag{4}
\]
Then multiply and weaken. Limits add no new finite value. At this stage $h$ need not be idempotent. To justify the test, factor $h^\omega=h^{\omega-1}h h^\omega$. The outer powers carry $t$ by idempotence. Raise them to witnesses of the two outside values of $F$, using soundness, and replace $h$ by $z$. This gives $\mathcal V_i$-upper witnesses of all $J=F(\downarrow m)F$ above $h^\omega$. The simultaneous update there gives the desired value since $FJF=J$. Actual insertions conversely satisfy (4).

At level one look up the two entries separately. At higher levels look up **one** occurrence $(m,\downarrow t)$ in $S\uparrow_{\mathcal P_{i-1}}Q$ using §6. All earlier information at the word is thus retained. The calculation of $\mathcal T$ starts with $(\mu,\{\mu\})$ (singleton coordinate), uses $b$ rounds with the graph of $\mu$, then forgets the word. Apply §5.

**Termination.** Erase initial morphisms and coordinate names. A list $P(i,S)$ can call $P$, $S$, or $S$ with copies of $(i-1,P)$ inserted anywhere in its outer list when $i>1$. Call $(i,S)$ safe if $S$ terminates even after inserting any safe outer rounds of smaller index. This defines safety by induction on $i$. If a list of safe outer rounds admits an infinite path, fix a bound on its outer indices and take a counterexample lexicographically minimal in outer counts from largest index down. The prefix $P$ terminates, even with arbitrary safe outer rounds of indices below $i-1$ added. Thus for $i>1$ the round $(i-1,P)$ is safe. Safety of $(i,S)$ excludes every remaining successor. Structural induction now makes every round safe. The actual call tree branches finitely, so it is finite.

**A direct construction of the expansion.** There is a second use of (4) that lets us construct the finite expansion without first computing $\mathcal T$. Use the relaxed finite families in §3 with cofinal $\lambda,\tau$ as in §4. If $b>0$, compute the finite families through round $b-1$. For every $e^2=e$, $F^2=F$ present there and $m\in J_e^\tau$ giving a strict insertion, require (4) with $Q$ the actual word construction through round $b-1$, $t=(p(e),F)$ and $S$ the graph of $\mu$. **Only the $\mu$-image must agree.** A positive answer realizes the enlarged value at $h^\omega$ since $p(e)$ is idempotent. Every earlier strict generator is among these tests by nesting. Thus every value in the projected terminal finite family has a common source by products and weakening. When $b=0$ no checks are needed. The test eventually passes by convergence of the projected premises in §4, since genuine premises have an idempotent source.

Take the test morphism $q$ of the finite forest list and all its quotients. At any word $u$ the list gives a covering language $L$ with $\mu(L)$ contained in a support in the terminal finite family at $\lambda(u)$. Thus $\rho_q$ on the **output** refinement $(\mu,q)$ is correct, because every representative higher in test order is in $L$. It is stable by §5. The auxiliary refinement $\lambda$ used for the forest can be discarded. This test uses comparisons against the preceding word relation, without presuming ordinary lower separation can decide them.

The usual marked-position argument identifies $\mathcal P_j$ with $\Sigma_j[<]$. Include the empty-word conventions and the ordered-sum proof. Apply separation to the complement for membership.

## 8. Extension and limits

Let $\mathcal G$ be a quotienting Boolean algebra of group languages with decidable separation of $\{\varepsilon\}$ from regular languages. Allow any effectively enumerable quotienting lattice $\mathcal C\supseteq\mathcal G$ with a supplied finite morphism $\delta$ and decidable relation $\preceq$ describing $\leq_{\mathcal C}$ by comparison of $\delta$-values on profinite words both agreeing with $\varepsilon$ on $\mathcal G$. This includes $\mathcal G$ and its join with a given finite quotienting lattice. For enumerability of $\mathcal G$, test whether a candidate's syntactic monoid is a group and whether its identity preimage contains a $\mathcal G$-language containing $\varepsilon$. The syntactic group of such a separator maps onto the candidate group by cancellation.

Use $\mathcal V_1=\mathcal C$, $\mathcal V_i=\operatorname{Lat}(\mathcal C\cup\operatorname{co}\mathcal P_{i-1})$, $\mathcal P_i=\operatorname{Pol}(\mathcal V_i)$ for $i>1$, with $\mathcal P_1=\operatorname{Pol}(\mathcal C)$. These are the positive half-levels since polynomial closure at the next step contains both the preceding level and its complement class. Keep the forward base comparison at the first non-Boolean jump.

For each value $r$ of a constructed relation $R$, compute a regular language $B_r$ with $\sigma(B_r)=\{\sigma(u):r\in R(u)\}$ for every syntactic morphism $\sigma$ of a language of $\mathcal G$. Nonemptiness decides occurrence. Failure of $\mathcal G$-separation of $\{\varepsilon\}$ from $B_r$ detects occurrence at a word agreeing with the unit, by compact separation. To retain a finite observation, attach it by equality to the starting morphism and copy all rounds. Idempotent sources give idempotent extra values, so projection and lifting are exact under products, weakening and limits.

Restrict (4) to $h,z$ agreeing with the unit on $\mathcal G$. Genuine insertions satisfy this and the power proof remains valid. At level one use two unit comparisons for $(t,d)$ and $(m,d')$ with $\delta$ attached and $d\preceq d'$. At higher levels again require $d\preceq d'$ and use one unit comparison for $((m,d'),\downarrow(t,d))$ in $S^\delta\uparrow_{\mathcal P_{i-1}}Q^\delta$, where the superscript here means attaching $\delta$ by equality. Agreement on $\mathcal G$ transfers to the upper word. The call shapes are unchanged.

Build the languages by paths on the value monoid, beginning at its unit, multiplying on the right by the original letter values on letter edges and by successful updates on empty edges. Accept at values dominating $r$. For each $\sigma$ these edges give exactly the projected products, since the new generators occur at idempotent words of group image $1$ and limits add no finite tuple. This proves the claimed equality by induction on the call tree. Use §5 unchanged. The direct construction of §7 also works with the restricted (4), since every genuine idempotent source and its comparable middle agree with the unit on $\mathcal G$.

For the forward comparison take pointwise ordered maps of $0<1<2$ fixing $0$, generated left to right by $a=022,b=001$, and adjoin preimages of their upsets to $\mathcal G$ by lattice closure. Then $\varepsilon\leq_{\mathcal C}a^\omega$ hence $z=b^\omega\leq_{\mathcal P_1}h=(a^\omega b)^\omega$ by insertion, products and powers. But $h$ maps to $011$, $z$ and $hzh$ to $000$. Dropping the forward comparison forces the latter value at the former by the triangle on any refinement, contradicting separation by the upset of $011$.

No transfer from ordinary separation alone for arbitrary lattices is asserted. The finite approximations supply a semantic characterization. Computing all directed pairs on arbitrary refinements is not required by this algorithm. The enumeration in §5 uses the exact projected answer and has no claimed size or running-time advantage.
