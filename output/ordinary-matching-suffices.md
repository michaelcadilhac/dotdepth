# Ordinary matching suffices for positive-level propagation

This note proves the reduction used in *One step of polynomial closure*. It concerns the two matching operations in [the earlier proof](upper-word-certificates.md), with the [fixed cuts for a patterned middle](upper-word-block-matching.md). The underlying semantic saturation lemma is unchanged. We also justify the convention that a row includes all stronger records.

**Scope.** When the coordinate fibres belong to the first positive class, ordinary matching defines the shared test on all closed inputs and computes it on described ones. With fibres in its Boolean closure we replace the actual second-step use of that test. We obtain no general algorithm for shared matching on arbitrary sets in this latter case. We retain the uniform operations on patterns, including insertion with a fixed partition of the middle.

## Words, rows and calls

Write $W=\widehat{A^*}$ for the profinite words over a finite alphabet, $P=\operatorname{Pol}(\mathcal C)$ for a quotienting lattice $\mathcal C$, $P_1=P$ and $P_{j+1}=\operatorname{Pol}(\operatorname{Bool}(P_j))$. We write $u\le_D v$ when every language of $D$ containing $u$ in its closure also contains $v$ in its closure, and $\equiv_D$ for both directions. A regular language on profinite words means its closure. Write $\gamma$ for the given finite morphism, $\mu$ for a finite morphism including $\gamma$ and isolating $\varepsilon$ and each letter, and $\pi$ for the tuple of finite morphisms with fibres in $\operatorname{Bool}(P)$. We use the same symbols for the extensions to $W$ and put $Q=\pi(W)$. Finite images and tests pass to limits. Word tuples of any fixed finite length have convergent subsequences. In particular comparisons and all fixed regular conditions are closed.

Call $\pi(w)$ the profile of $w$ and a set of possible profiles a trace. Write $\operatorname{Lim}$ for closure by limits of sequences. The fixed descriptions support finite-word singleton profiles, path products followed by closure, emptiness and ordinary matching. The path operation allows finite unions, finite products and the trace of any regular language. Recall three facts used below.

* Comparisons for quotienting classes are multiplicative, by taking quotients in finite contexts representing the desired profinite contexts. For $H^2=H$, $H\le_D HwH$ implies $H\le_{\operatorname{Pol}(D)}HwH$ for a quotienting lattice $D$. In a marked product containing $H$, write $H$ as a power with more copies than displayed letters. A whole unmarked copy can be replaced by $HwH$ in its intervening factor, by the quotient comparison. The converse follows by inclusion.
* Every $P_j$ is closed under concatenation. In a product of two languages split off the first letter of the second factor by quotient, and include the first language if the second contains $\varepsilon$. If $u_1\cdots u_n\le_{P_j}v$, there is a factorization of **that** $v$ as $v_1\cdots v_n$ with $u_i\le_{P_j}v_i$. Intersect finite lists of tests of each $u_i$, concatenate these intersections and extract a convergent subsequence of factorizations as the lists exhaust the tests.
* Two finite factorizations of one word have a common refinement. For each prescribed factor constrain a finite approximant by the first $n$ finite morphisms in an enumeration. The two concatenations of these regular constraints have a common limit word, hence their intersection contains a finite word. Order the two systems of cuts there, pass to a subsequence with fixed order, and take limits of the pieces. Single letters cannot split nontrivially. In particular a cut inside a cost interval of bound $k$ distributes it into two bounds $i+j\le k$, and conversely. At a free interval no budget needs splitting.

A row $B_t$ is a closed set of words of one prescribed $\mu$-image, indexed by a record $t$ in a finite ordered monoid. Comparable records have the same image. The unit row contains $\varepsilon$. Cuts of a required row mean that $uv\in B_t$ gives $u\in B_p,v\in B_q$ for some $pq\ge t$. Products mean $B_p B_q\subseteq B_{pq}$. A program for $B$ within $U$ returns closed sets of **first** profiles. The lower bound includes all profiles obtained in $B_t$ with the requested comparisons to the required target rows. Every answer has one witness in $U_t$ satisfying them all with permitted targets. Permitted systems admit products and weakening. Required comparison targets admit cuts and products. An order-$k$ program accepts comparisons at levels $i\le k$ with target programs of order $i-1$. At most one comparison at level one has a pattern on its upper word. Its answer is uniform in the numerical bounds.

### Why weakening the required rows changes no operation

In the earlier convention the first row was exact and a target at $r$ meant the union of rows at $r'\ge r$. Write $(\downarrow B)_t=\bigcup_{p\ge t}B_p$. Cuts and products pass to these finite unions by transitivity and monotonicity. In the new convention all rows admit weakening and the closed product at $t$ allows products of records at least $t$, including the empty product if $1\ge t$. Then
$$
 \downarrow[B]_{\rm exact}=[\downarrow B]_{\rm new}.
$$
Indeed, each product using weakened factors lifts to a product of stronger records. Along a convergent sequence we can fix that final stronger record on a subsequence. The reverse inclusion uses the original factors.

An old program gives a new one by union over exact first records $p\ge t$. Its permitted results stay in $U_t$. Conversely a new program for $\downarrow B$ within $U$ meets the old guarantees for $B$ within $U$. Replace old targets $R$ by $\downarrow R$, and view a new weakened target as its own old target. The corresponding program conversions recurse only to earlier target orders and preserve both bounds at every fixed budget. To implement the new closed-product operation on a weakened input, run the old operation and union its output rows. To implement the old operation, weaken the input, run the new operation and use the resulting lower bound, which contains every exact row by the displayed identity. In particular the initial graph in the new convention accepts every final record at least $t$.

This is a conversion at the program boundary. In a proof by ranks on actual products keep the exact internal records. Weakening an output need not preserve the rank inequality used for the actual product.

## What ordinary matching gives

For $s^2=s$ the closed set $M_{s,t}(X,Y)\subseteq X$ includes $\pi(H)$ whenever
$$
 H^2=H,\quad \gamma(H)=s,\quad\gamma(w)=t,\quad
 \pi(H)\in X,\quad\pi(w)\in Y,\qquad H\le_P w .
$$
Every returned $e$ is idempotent and has a partner $q\in Y$ for which **all** pairs at these images and profiles $e,q$ satisfy $H\le_P HwH$. The semantic conditions hold for all closed inputs, even when some profiles have no representatives at the specified images. Algorithms are required only on described inputs.

**Transfer at a single value.** Fix $e^2=e$ and $b=sbs$. Among pairs
$$
 H^2=H,\quad y=HyH,\quad \gamma(H)=s,\quad \gamma(y)=b,\quad
 \pi(H)=\pi(y)=e
$$
one passing pair $H\le_P y$ forces every such pair to pass. Apply the two guarantees to $M_{s,b}(\{e\},\{e\})$. The passing pair requires inclusion, and the only possible partner is $e$. This argument never computes a singleton at an arbitrary profinite value.

Also the exact idempotent filter on a described set is
$$
 E(X)=\bigcup_{s^2=s}M_{s,s}(X,X)=\{e\in X:e^2=e\}.
$$
For inclusion of an idempotent $e$, power any representative to an idempotent $H$ at $e$ and use $H\le_P H$ with $s=\gamma(H)$.

**Fibres in $P$.** Here $u\le_P v$ forces $\pi(u)=\pi(v)$. For arbitrary closed $X$ and $b=sbs$, form
$$
 J_{s,b}(X)=M_{s,b}(X,\pi(\operatorname{Lim}(\gamma^{-1}(b)))).
$$
The second operand is computed by paths in a finite automaton. At each actual pair $H,y=HyH$ of images $s,b$ and common profile $e\in X$, with $H^2=H$, membership is equivalent to $H\le_P y$. Indeed the forward direction uses a representative $w$ at $b$ of the chosen partner. Then $H\le_P HwH$ gives $\pi(HwH)=e$, and $HwH$ has image $b$. Transfer at a single value applies. The reverse direction is mandatory inclusion. For the earlier shared operation at unrestricted images $s,t$ use $J_{s,sts}(X)$, testing the middle $HwH$ in place of $w$. Its inclusion follows from $H\le_P w$ and its safety gives precisely $H\le_P HwH$ at common profile.

## The actual second-step call with Boolean fibres

At a second-step addition, fix an idempotent old record with its attached ordinary requirements and a middle record $r$. Denote the required old system by $W_0$ and its selected record by $l=l^2$. Denote the required middle target by $R$. Write $W_0^+,R^+$ for their permitted systems. The intended move has
$$
 H^2=H,\quad H\in (W_0)_l,\quad Z\in R_r,\quad H\equiv_P Z,\quad
 \gamma(H)=s=s^2,\quad\gamma(Z)=t .
$$
It must retain $e=\pi(H)=\pi(Z)$. The program of $R$ has order one. It can ask for $z\le_P h$ with $h$ in the indicated old row, supplied as an order-zero target. Both required systems here admit cuts and products. In particular the middle is a **target** of the original comparison, not an arbitrary set of generators. Attaching the old ordinary demands preserves these properties. At a word, the downward closed set of supported upper records multiplies exactly under concatenation, by cut transfer and by concatenating witnesses. For several demands use these sets componentwise. At $H^2=H$ the full tuple is idempotent. Its members may all be requested from the old program before restricting that program to order zero.

Use a finite list of shapes $D=I_0a_1I_1\cdots a_dI_d$, where each interval is free or has additive nonnegative integral letter costs (possibly infinite) and a finite bound. Include all contiguous fragments retaining end intervals and the free interval on its own. The selector $T_{s,t}(e)$ specifies a finite list of patterns with numerical bounds. For **every** $H^2=H,\ H\equiv_P Z$ at images $s,t$ and common profile $e$, some selected pattern contains $H$, independently of any row conditions. Whenever $z\le_P h$ at images $t,s$ and $h$ satisfies a pattern selected at $\pi(z)$, we have
$$
                    \pi(h^\omega)=\pi(z)^\omega .
$$
Selection computes the closure of the union of the answers for the patterns selected at each returned source profile. Only the power equation and the closed joint witness conditions must survive that closure.

### Computing two traces for each alphabet subset

Let $c(w)$ be the letters of $w$, detected by the tests $A^*aA^*$ in $P$. This is a finite continuous observation used in the proof. We do **not** assume that $\mu$ or $\pi$ records it. For every $B\subseteq A$ construct two fixed closed sets.

1. In $X_B$ keep the original joint call $z\in R_r,\ z\le_P h,\ h\in(W_0)_l$ at images $t,s$, and require $B\subseteq c(z)$. For each shape compute the answer with that pattern imposed on $h$. Then apply selection and closure at $s,t$.
2. In $Y_B$ drop both record obligations, keep $z\le_P h$ and the same images, and require $h\in\operatorname{Lim}(B^*)$. Again use selection and closure at $s,t$.

For the first construction enumerate orders $b_1,\ldots,b_m$ of the distinct letters in $B$. The condition is exactly the existence of one cut
$$
                  z=z_0 b_1 z_1\cdots b_m z_m .
$$
For a profinite word this follows by approximating with finite words, fixing an order on a subsequence and taking limits of the intervening words. Enumerate $2m+1$ source records with product at least $r$, requiring the prescribed letter image on each isolated position. The image forces the actual letter. Transfer the cuts to the same $h$, split its old record into records with product at least $l$, and refine with the displayed letters of its selected pattern. A subcall to the program of $R$ for each source piece now has a single comparison to a row of $W_0$ and at most one contiguous fragment on its upper word. Empty pieces and fragments with no displayed letters are allowed. For $B=\emptyset$ use the unsplit call.

Multiply the returned first profiles, splitting bounds inside cut intervals by existential sums and using ordinary products at free cuts. Take finite unions over the orders, records and distributions of displayed letters. No enumeration depends on the size of a bound. Required witnesses supply such a split by cuts. Conversely permitted witnesses concatenate into $R^+_r,(W_0^+)_l$ by products and weakening, and satisfy $B\subseteq c(z)$. This restriction survives selection closure. In this whole calculation the pattern is on $h$, whereas the extra displayed letters $b_i$ constrain $z$ only by its finite row images.

For the second construction use the **already supplied** order-one closed-product operation on literal generators to give the exact full source rows of each $\mu$-image. Its order-zero target has rows $\operatorname{Lim}(B^*)\cap\mu^{-1}(m)$, with discrete records $m$. These admit cuts and products and have exact descriptions by regular paths. Take the finite union over the $\mu$-images giving $t,s$. This construction requires no call to the second-step operation being built. The literal programs are detailed below.

In both sets, before selection closure, every answer has joint permitted witnesses satisfying the power equation. At any limit take a simultaneous convergent subsequence of these words. The comparisons, row conditions, images and letter conditions persist. The power equation persists because the idempotent power in every finite coordinate is determined by that coordinate. The individual selected patterns may vary and need not witness the limit. Thus at each idempotent value $q$ of either set there are witnesses $z_q\le_P h_q$ with
$$
             \pi(z_q)=\pi(h_q^\omega)=q,\qquad
             \gamma(z_q)=t,\quad\gamma(h_q)=s .
$$
Use the witnesses of the indicated set separately even if the two values coincide.

### The shifted middle

For any such witnesses put
$$
 x_q=h_q^\omega,\qquad p_q=h_q^{\omega-1},\qquad y_q=p_q z_q x_q .
$$
Here $h^{\omega-1}=\lim_n h^{n!-1}$. Eventual periodicity in finite monoids gives $p_q h_q=x_q$ and $x_q p_q=p_q x_q=p_q$. Consequently
$$
 y_q\le_P x_q,\qquad x_q y_q=y_q x_q=y_q,\qquad
 \gamma(x_q)=\gamma(p_q)=s,\qquad \gamma(y_q)=sts.
$$
In fact $\pi(y_q)=\pi(p_q)q^2=\pi(p_q)=q$. To prove the last equality, $y_q^{n+1}\le_P y_q^n$ for $n\ge1$ since $y_q\le_P x_q$ and $y_q x_q=y_q$. Each $P$-test therefore stabilizes along the powers, as does each Boolean combination of finitely many tests. Every coordinate has finitely many fibres in $\operatorname{Bool}(P)$, so the coordinate values of $\pi(p_q)^n$ stabilize. In that coordinate multiply the eventual equality for $p_q^n,p_q^{n+1}$ by the image of $h_q^n$. The two sides are the images of $x_q,p_q$. This proves the claim.

For witnesses from $X_B$ both $p_q,x_q$ retain the old permitted record and every attached demand. Positive powers preserve the selected idempotent tuple by products, and the rows are closed. No such record is needed on the witnesses from $Y_B$.

### The replacement for the shared call

Return the fixed closed set
$$
                \bigcup_{B\subseteq A} M_{s,sts}\bigl(X_B,E(Y_B)\bigr).
$$
For coverage take $B=c(H)=c(Z)$, by mutual comparison. The same intended pair puts $e$ in both traces by the coverage clause of selection. The pair $H,HZH$ at images $s,sts$ and common value $e$ is mandatory for ordinary matching.

For soundness fix a returned $e$ and its partner $q$ in $E(Y_B)$. Use the witnesses from $X_B$ at $e$, writing $x=x_e$, and the auxiliary witnesses from $Y_B$ at $q$. Then
$$
 c(x_q)\subseteq B\subseteq c(z_e)\subseteq c(x),\qquad
 x\le_P x y_q x\le_P a:=x x_q x .
$$
The last content inclusion follows from $z_e\le_P h_e$ and $c(h_e)=c(x_e)$. The comparisons follow from ordinary safety and $y_q\le_P x_q$.

Apply coverage of $T_{s,s}(e)$ to the reflexive pair $x,x$. Fix one selected pattern containing $x$, with $d$ displayed letters. The same pattern contains $a$. Indeed, if $x=\varepsilon$ then $c(x_q)=\emptyset$ forces $x_q=\varepsilon$. Otherwise refine $x=x^{d+1}$ with the chosen factorization. Some whole copy lies in an unmarked interval. If bounded, every letter of this copy has cost zero there. An idempotent containing a letter passes every finite threshold on the number of its occurrences, by taking powers. A positive or infinite cost would violate the finite bound. The letters of $x_q$ thus have zero cost there as well. At a free interval no check is needed. Replace the copy by $x x_q x$ in that interval. The result is $a$ by idempotence, including when $d=0$.

Now $x\le_P a$, both images are $s$, and the pattern is selected at $\pi(x)=e$. Soundness of $T_{s,s}$ gives $\pi(a^\omega)=e$. Since $ax=a$, the powers satisfy $a^n\le_P a^{n+1}$, so their images again stabilize in every coordinate. For $f=\pi(a)$ this gives $f f^\omega=f^\omega=e$, whereas $fe=f$ by $ax=a$. Hence $f=e$. In particular
$$
              \pi(x y_q x)=e q e=\pi(x x_q x)=e.
$$
This equality uses the shifted-middle calculation. Equality of the endpoint profiles of an ordered interval alone would not suffice for Boolean fibres.

The passing pair $x,x y_q x$ is now at the common value $e$ and images $s,sts$. Transfer at a single value gives $x\le_P y_e$, since $x y_e x=y_e$ at these same images and profile. Together with $y_e\le_P x$ this gives agreement on $\operatorname{Bool}(P)$. Insertion yields $x\le_{P_2}y_e=p_e z_e x$. Substitute the old upper words of $p_e,x$ on either side of the **original** permitted middle $z_e$. The auxiliary middle has served only to prove the comparison. All old and new requests are therefore met at the single source $x$ of profile $e$.

## Remaining calls, literals and endpoints

At step one use ordinary independent matching on the outside and middle rows. Power a returned outside witness to an idempotent at the same profile and finite idempotent record. At $j\ge3$ the comparison $z\le_{P_{j-1}}h$ gives agreement on $\operatorname{Bool}(P_{j-2})$, hence equal profiles. Filter the source values by $E$. With $x=h^\omega,\ p=h^{\omega-1},\ y=pzx$, one has $y\le_{P_{j-1}}x$ and $x=phx$ agrees with $y$ on $\operatorname{Bool}(P_{j-2})$. Using $xyx=y$, insertion gives $x\le_{P_{j-1}}y$ and then $x\le_{P_j}y$. No shared call remains.

**Literal programs.** Use the discrete $\mu$-records of $\varepsilon$ and each letter, with those literals as required words and full image rows permitted. The generators admit cuts. At a fixed literal the comparisons can be tested independently, since each uses that same source. For ordinary comparisons use emptiness on fixed answers. The possible single patterned answer carries the numerical parameters.

* At level one from $\varepsilon$, use $M_{1,t}(\{1_Q\},Y)$ for a free target row of image $t$ under $\gamma$ and empty-list answer $Y$. Its safety gives $\varepsilon\le_P w$ since $\varepsilon w\varepsilon=w$. For a bounded single interval use the bounded comparison directly. For a pattern with displayed letters cut the required target at the fixed block boundaries, guessing records whose product dominates the demand, and use the patterned matching operation at $H=\varepsilon$. The first operand is $\{1_Q\}$ and the zero costs on both ends are automatic. If an end filter is needed, the singleton $\varepsilon$ itself is a zero-budget partner. Permitted block representatives concatenate by products and weakening. No claim that $\varepsilon$ has no patterned upper is needed.
* An upper of a letter $a$ is exactly $uav$ with $\varepsilon\le_P u,v$. Necessity follows by intersecting increasing finite lists of $P$-tests at $\varepsilon$ into $J$, applying $JaJ\in P$, and taking limits of the two outside factors. Sufficiency follows from multiplication. Split the target into three rows with dominating product, testing the central row at its isolated $\mu(a)$ by emptiness of its fixed answer. Refine the upper pattern along the three pieces. Test the literal at its own fragment, whether it carries a displayed letter or lies inside an interval. Use the preceding $\varepsilon$ rule on both sides, allowing any distribution of the remaining displayed letters. Products of answers have value $\pi(a)$ and the budget splits are exactly the allowed ones.
* At levels $i\ge2$, $\operatorname{Bool}(P)$ isolates $\varepsilon$ and each letter by scattered-subword tests of lengths one and two. The only upper is the literal itself. Test its image and the fixed empty-list answer in the requested target row. The closed products of the generators are precisely the full image rows.

**Bounded intervals and outside words.** For a comparison whose whole upper is in one bounded interval, run the ordinary source call for the other requests and use the target's empty-list answer. The bounded comparison operation at their prescribed images gives exactly the additional partner test, uniformly in the budget. It applies to any permitted representatives because the test depends only on the profiles and images. At a free interval keep the ordinary comparison.

At a first-step insertion with all displayed letters in the new middle, the actual upper is $UZV$ with $H\le_P U,Z,V$ and $H^2=H$. A bounded left interval containing $U$ forces every letter of $H$ to cost zero there, by the repeated-letter test above. For bound $k$, transfer $H=H^{k+3}$ to that same $U$. One of the $k+1$ interior factors has zero cost. Write $U=U_-U_0U_+$ with this factor at the center. All three are uppers of $H$. Do the same at a bounded right end, obtaining $V_-V_0V_+$. At a free end keep the original outside upper as the center and omit its other two pieces. The new middle $U_+ Z V_-$, omitting absent factors, is still above $H$ and is in a required target row by cuts and products. Leave $U_-,V_+$ as separate pieces without displayed letters. They merge with adjacent such pieces in the same interval, so the bound of $2d+1$ pieces for $d$ displayed letters is unchanged. The split into $k+3$ factors is used only for the coverage proof.

Guess outside records $f_L,f_R$ and a middle record $r$ with $f_L r f_R$ at least the requested record. For free ends and bounded ends where $\mu$ recognizes the zero-cost tests, request those outside records on the same source in the ordinary call, checking the zero flags at bounded ends. Include all ordinary demands in guessed idempotent downward closed sets of supported records, requesting every member. The full sets at an actual $H$ are such a choice. This preserves all demands through powering. For any unflagged bounded end supply its empty-list partner set and image in the filter at budget zero, applied successively on the first operand of the patterned insertion. Each filter is the bounded comparison above. After powering the outside source its profile and $\gamma$-image are unchanged, so these same partner requirements still hold for that very word.

Cut the middle target into the prescribed blocks, with product of records at least $r$. Ordinary row answers supply realizable profiles at the prescribed $\mu$-images. The patterned operation includes the idempotent value for any required comparison $H\le_P w$ with $H$ of zero cost at both ends and the blocks of $w$ meeting the pattern. For a returned idempotent it supplies block profiles for which every realization fits and satisfies $H\le_P HwH$. Thus whichever permitted block representatives are chosen, substituting the two outside uppers gives the requested record and adds zero cost at bounded ends. This calculation requires neither arbitrary specialization of a parameterized set nor content tests in $\mu$.

Finally, at a higher addition with an external patterned comparison having $d>0$ displayed letters, transfer $H^{d+3}$ to its particular upper. One interior factor carries no displayed letter. Use the preceding single-interval rule there over an **ordinary** addition and use the old program with a fragment on each side. For old record $t$ and enlarged record $g$ one has $tg=gt=g$, so the three records multiply to $g$. Concatenation proves permitted soundness. Thus the internal second-step selection never competes with an external pattern in a single subcall. All new enumeration is finite, all splits of variable budgets use the stipulated family operations, and the auxiliary order-one hull uses only the operation already supplied.
