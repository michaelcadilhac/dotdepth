# Computable projections and the burst of a finite set of middles

## The proposed statement

For pure order, take all values $\pi$ below to be the unique element of the one-element monoid. Every projection in this version is simply a subset of a finite product of finite monoids. In particular, no approximation of one set by two others occurs in the statement **or in the construction**.

The property I recommend is the following.

> With respect to a family of closed multiplicative relations on the free profinite monoid, **closed generation and the relation of $\mathcal V$-pairs are computable on finite projections**.

The definitions below specify precisely which relations and projections are meant. The theorem is
$$
 X(\mathcal V)\ \Longrightarrow\
 X(\operatorname{co}\mathcal V),\qquad X(\operatorname{Pol}\mathcal V),
 \qquad\text{decidable $\mathcal V$-separation}.
$$
The polynomial step also gives covering for $\operatorname{Pol}\mathcal V$. The trivial class satisfies $X$. Only the idempotent part of the pair relation is needed as input for the polynomial step. This weaker form initializes the group examples.

The simplification rests on a change to the proof. An individual prescribed middle need not survive an independent choice of representatives followed by powering. A finite set of middles **giving the same enlargement** does survive, up to replacement by another finite set. This restores the original burst and gives exact projections of all the intermediate rows.

I use the elementary profinite facts and semantic saturation lemma in [the complete proof](positive-level-propagation-complete.md), abbreviated CP. The [earlier symmetric formulation](_archive/intrinsic-pol-propagation.md), abbreviated SP, gives the reduction of that lemma to an arbitrary quotienting lattice in §4. The extension with a patterned upper word is outside this statement.

## 1. Finite projections

Fix a finite alphabet, $K=\widehat{A^*}$ and a quotienting lattice $\mathcal V$. Write $\le$ for its comparison. Work uniformly at each finite morphism $\mu:A^*\to M$ recognizing the empty word and single letters separately. A fixed auxiliary finite coordinate may be included. Every input recognition can be refined accordingly. All relations in a calculation use the same $\mu$.

For a finite ordered monoid $L$ write $\mathcal D(L)$ for its downsets, including the empty one, with $FG=\downarrow\{fg:f\in F,g\in G\}$. A **closed relation** $B$ is a map $K\to\mathcal D(L)$ with each fibre $B_t=\{u:t\in B(u)\}$ closed. For the systems being generated or compared require $1\in B(\varepsilon)$ and a morphism $d:L\to M$, constant on comparable records, with $B_t\subseteq\widehat\mu^{-1}(d(t))$. Write
$$
\begin{array}{ll}
 B(uv)\subseteq B(u)B(v) &\text{for the cut property},\\
 B(uv)=B(u)B(v) &\text{for multiplicativity}.
\end{array}
$$
The opposite inclusion alone is closure under products. A multiplicative relation need not have $B(\varepsilon)=\downarrow 1$. Write $\langle B\rangle$ for the least closed product-closed relation containing $B$ on the same ordered monoid. Equivalently take limits of finite products at records whose product dominates the demand. The cut property passes to this construction by CP, “Cuts and closure”.

Use a family $\mathcal F$ of closed multiplicative relations $D:K\to\mathcal D(N)$ with $1\in D(\varepsilon)$, now **without** the coordinate restriction $d$. They are constant on $\mathcal V$-equivalence classes. The family contains the constant one-element relation and is closed under finite products over the common word,
$$
                      (D\mathbin{\times_K}D')(u)=D(u)\times D'(u).
$$
These are again multiplicative relations. Their codes include the finite ordered monoid. The product on codes and the values at letters and $\varepsilon$ are computable. This is an indexed family of mathematical relations. It need not decide membership at an arbitrary profinite word.

For pure order the finite projections and pair table are
$$
\begin{split}
  \operatorname{pr}_D(B)&=\bigcup_{u\in K} B(u)\times D(u),\\
  \operatorname{Pairs}_{\mathcal V}(B,R)&=\bigcup_{u\le v}B(u)\times R(v).
\end{split} \tag{1}
$$
These are the ordinary relational compositions through the word coordinate. In particular the table in the second line in the draft’s positive-variety setting specializes to its pairs on the image monoid by using the graph of $\widehat\mu$.

For the more general form fix a tuple $\pi$ of finite morphism coordinates with image $Q$, invariant along $\le$. At each entry of (1) record the closed set of possible $\pi(u)$ instead of the bit. Thus $\operatorname{pr}_D(B)_{t,i}=\pi(B_t\cap D_i)$ and the second table records $\pi(u)=\pi(v)$ at a comparable pair with the two specified records. Require descriptions supporting the empty set, singletons of finite words' values, union, product, emptiness and $E(Y)=\{q\in Y:q^2=q\}$. No intersection of arbitrary described subsets of $Q$ will be used.

A relation is presented by its projection function $D\mapsto\operatorname{pr}_D(B)$ on this family. Use indices of total computable functions on valid codes. Computability in (2) is uniform on these promised presentations. A parameter of a derived relation can contain such an index, as will be necessary in (4). The argument also relativizes if all representations, parameter codes and operations allow the same oracle parameters. No equivalence of arbitrary index and oracle computation is being assumed. A code can describe several relations with identical accessible data. The required formulas must hold for every admissible interpretation, without choosing an interpretation by examining a code. No assertion concerns all closed sets with a bare topological representation.

**Definition.** $X(\mathcal V)$ means that a family as above gives computable functions
$$
\begin{array}{rl}
 \mathrm{Gen}:&\operatorname{pr}(B)\longmapsto\operatorname{pr}(\langle B\rangle)
                      \quad\text{for $B$ admitting cuts},\\[2pt]
 \mathrm{Pair}:&(\operatorname{pr}(B),\operatorname{pr}(R))
               \longmapsto\operatorname{Pairs}_{\mathcal V}(B,R)
                      \quad\text{for multiplicative $B,R$}.
\end{array} \tag{2}
$$
Here $\operatorname{pr}$ denotes the whole projection function. The weak input variant $X_e$ requires the second function only after applying $E$ entrywise. It still takes both arbitrary multiplicative inputs. It places no idempotence requirement on their records.

In particular (2) names two familiar operations, a generated submonoid with closure and a relation of pairs. It makes no reference to a hierarchy or a future preorder. The auxiliary family remains a representation of closed relations. A presentation is not assumed to supply all accessible data about arbitrary compact subsets.

## 2. Immediate consequences and elementary operations

Complement preserves the family and reverses the pair table by transposition. With values this uses $\pi(u)=\pi(v)$ on each comparison. The projection function of the graph of the literals is computable by the literal values. Its closed generation is the graph $G_\mu$ of $\widehat\mu$, by density, giving exact full fibres. By (1) and CP (7), the full pair table of $G_\mu,G_\mu$ decides separation. The same holds if $\mu$ was refined, by finite unions of accepting fibres.

Projections commute with finite unions. For a product of two closed sets $C,C'$ and entry $i$,
$$
 \pi(CC'\cap D_i)=
 \bigcup_{jk\ge i}\pi(C\cap D_j)\,\pi(C'\cap D_k).
$$
This is just multiplicativity of $D$. It extends to finite products and to record products by taking unions over record splittings. Requiring a finite set of entries at the same word uses repeated copies of $D$ in a fibre product, including the empty list.

For $D$ with monoid $N$, put
$$
 (B[D])_{(t,F)}=\{u\in B_t:F\subseteq D(u)\},\qquad F\in\mathcal D(N).
$$
Its projection function is computable by the preceding product over the common word. Cuts transfer by using the whole $D$-value on each factor. Multiplicativity transfers by concatenation as well. This replaces the operation of attaching an arbitrary list of further comparisons.

## 3. The family after polynomial closure

Put $\mathcal W=\operatorname{Pol}(\mathcal V)$. For each multiplicative $R$ with a computable old projection function form its composition with the preorder,
$$
               D_R(u)=\bigcup_{u\le_{\mathcal W}v} R(v). \tag{3}
$$
Use as $\mathcal F'$ all finite products of old relations and these compositions. A code displays one old factor (possibly trivial) and a finite list of old presentations for the new factors. This is a constructive specification of the product decomposition used below.

Relation (3) is closed by compactness, constant on $\mathcal W$-equivalence classes and multiplicative. One inclusion uses products. For the other, transfer the specified source cut to the same upper word using closure of $\mathcal W$ under concatenation, then cut its $R$-record. Old factors retain the invariance because $\mathcal V\subseteq\mathcal W$.

At $\varepsilon$, use the entry $(\mu(\varepsilon),r)$ of the old pair table on $G_\mu,R$. The value on this entry, if present, is the unit, so the restricted table suffices. Insertion at the unit gives $\varepsilon\le_{\mathcal W}v$ iff $\varepsilon\le v$. At a letter $a$ the upper words are exactly $uav$ with $\varepsilon\le_{\mathcal W}u,v$ by CP, “Literal programs”. Thus
$$
                         D_R(a)=D_R(\varepsilon)R(a)D_R(\varepsilon).
$$
Compute $R(a)$ from row nonemptiness and the isolated image $\mu(a)$. This proves literal computability.

**The new pair operation is a projection.** For any two multiplicative relations presented over $\mathcal F'$, restrict the second projection function to $\mathcal F$ to form (3). Then
$$
 \boxed{\operatorname{Pairs}_{\mathcal W}(B,R)=\operatorname{pr}_{D_R}(B).} \tag{4}
$$
The restriction retains the actual relation $R$. This gives the full table even starting from $X_e$. Transposition gives the other direction. No separate proof for a second direction or for output observations at a powered word is needed. In particular the regular cone from SP (R) is simply $D_{G_\mu}$. Finite fibre products of it compute every common-first star on regular images and hence covering once generation is proved.

## 4. Generation and the burst lemma

Take any $B$ admitting cuts with a computable $\mathcal F'$-projection function. To evaluate a projection of $\langle B\rangle$, write the given factorization of its parameter as an old relation $D$ and finitely many $D_{R_a}$. Store the latter in the finite decorated record $t=(l,(F_a)_a)$ as in §2. Denote the decorated system by $A(B)$ and its monoid by $N$. Its old projection function is computable using the given new projection function. If there are no new factors apply old generation directly.

**Public rounds.** All rows in the computation are weakened, and every projection computed is exact. Start with $P_0=\langle A(B)\rangle$. At round $n$ write $P=P_n$. At an idempotent $t$, choose a component $a$ and abbreviate $F=F_a$. For a finite downset $J$ of the target monoid put
$$
              g=t[a,J],\qquad g_a=F\cup FJF
$$
with the other coordinates unchanged. Use only strict enlargements. The semantic generator at fixed $t,a,g$ is the following **union**:
$$
 C_{t,a,g}=\bigcup_{J:\ t[a,J]=g}
 \{H\in P_t:H^2=H,\ \forall j\in J\ \exists Z_j\in (R_a)_j,\ H\le Z_j\}. \tag{5}
$$
The comparison is for $\mathcal V$. Strictness forces $J\ne\emptyset$. Place these generators at $g$, call their collection $C$, and take
$$
                  P_{n+1}=\langle\,\downarrow(P\cup P C P)\,\rangle. \tag{6}
$$
Here $\downarrow$ weakens the records. The outer copies of $P$ allow cuts. The union in (5) is essential. We do not compute the projection of each intersection for a prescribed $J$.

**Exact burst formula.** To compute the entry $i$ of the old projection at $D:K\to\mathcal D(L)$, enumerate $I\in\mathcal D(L)$ with $I^2=I$ and $i\in I$. Set
$$
 Y_{I,j}=E\left(\operatorname{Pairs}_{\mathcal V}
           (P[D],R_a)_{(t,I),j}\right).
$$
Then, taking each finite product in an arbitrary fixed order,
$$
 \boxed{\displaystyle
 \pi(C_{t,a,g}\cap D_i)=
       \bigcup_{\substack{I^2=I,\ i\in I\\t[a,J]=g}}
                       E\left(\prod_{j\in J}Y_{I,j}\right).} \tag{7}
$$
For one-point values this is a finite disjunction of conjunctions of ordinary pair entries.

For inclusion into the right side use $I=D(H)$, which is idempotent. Each chosen middle contributes the same idempotent $\pi(H)$, and its nonempty product still gives this value.

Conversely choose $h_j$ carrying $t,I$ and $z_j\in(R_a)_j$ with $h_j\le z_j$ realizing the chosen entry of $Y_{I,j}$. These choices are independent. Use the burst
$$
                  c=\prod_{j\in J} h_j^{\omega+1},\qquad X=c^\omega.
$$
Each block has the selected idempotent value. The outer filter makes the value of $c$ idempotent as well, hence $\pi(X)=\pi(c)$ is exactly the requested output. No two selected values have to coincide. Both $X$ and every nonempty product of the blocks carry $t,I$ by multiplicativity, idempotence of the records and closedness.

For a chosen $j$, write $c=A h_j^{\omega+1} B'$ and split
$$
 X=(c^{\omega-1}A h_j^\omega)\, h_j\, (h_j^\omega B' c^\omega)
          =L_j h_j T_j. \tag{8}
$$
Indeed $c^{\omega-1}cc^\omega=c^\omega$. Both flanks still carry $t,I$, including at an end block. By the semantic soundness $P\subseteq A(\langle B\rangle)$ proved just below, for any $f,f'\in F$ there are upper words $u_f,v_{f'}$ of the two flanks under $\le_{\mathcal W}$ with the indicated $R_a$ records. Since $\le_{\mathcal W}$ implies $\le$,
$$
                    X\le u_f z_j v_{f'} .
$$
The right word carries $fjf'$. Consequently this *same idempotent* $X$ realizes every middle record in $J'=FJF$ by weakening. Finally
$$
             F\cup FJ'F=F\cup F^2 J F^2=F\cup FJF.
$$
So $X$ belongs to (5) at exactly the requested output $g$, using $J'$ instead of $J$, and $i\in D(X)$. This proves (7). The original $\omega+1$ block is literal here. It is the change of middle records that makes the exact formula possible.

### What is being generated, and why it stops

Here is a comparison with CP's **exact-record** rounds $Q_n$, using the premise $H\le Z$ for a single middle and the target comparison $\le_{\mathcal W}$. Exact records here means that the product of the internal records must equal the output record. This is distinct from exact computation of a projection in (1).

One has
$$
                       P_n=\downarrow Q_n. \tag{9}
$$
The elementary identity $\langle\downarrow B\rangle=\downarrow[B]_{\rm ex}$ holds by lifting each factor to a dominating record and fixing the final product record on a subsequence. This proves (9) at zero. Every old single addition is covered by a public batch $\downarrow j$ since the target rows are weakened. A non-strict addition changes nothing. Products, limits and weakening give one inclusion at the next round.

Conversely take a batch (5) in the public round. Lift $H$ at $t$ to an exact old record $u\ge t$ by induction. Since $H^2=H$, the same word is in the exact old row $v=u^\omega\ge t^\omega=t$ by products, and $v$ is idempotent. For each $j\in J$ add its single enlargement $v_j$ at this very $H$ in the exact next round. We have $vv_j=v_jv=v_j$ and $v_j\ge v$. Thus their product dominates every $v_j$ by replacing all other factors by $v$. Its word is still $H$. Its record therefore dominates the proposed $g$, by monotonicity and the union defining $FJF$. This gives the converse inclusion after products and limits. It proves (9) without using the rank of a weakened record.

For clarity, semantic soundness used in (8) also follows directly by induction. At $H$ in (5) insertion gives $H\le_{\mathcal W} H Z_j H$. Use the upper words of $H$ for $f,f'\in F$ on the two sides to obtain all entries of $FJF$. Products, limits and weakening preserve the resulting decoration. Thus the proof of (7) uses the old round's semantic soundness only.

The generator family in (6) has closed rows by compactness of (5) and finiteness of the choices. It admits cuts. For a cut of the new $H$ refine with $H=HH$, cut one copy at the old record $t$ and keep the other at $g$. This works since $tg=gt=g$ by $F^2=F$. The padded old factors keep both pieces in the family. Cuts of an old factor use its old cut and product laws. This is CP's generator argument unchanged. Formula (7), finite products and unions now give the exact old projection function for the generators. Use the old $\mathrm{Gen}$ to obtain the exact function for the next round.

CP, “Semantic saturation”, with the ordered finite quotient observations of SP §4, applies to $Q_n$. In brief, for a failed insertion one separates $H$ from the middle by a $\mathcal V$-language true at $H$ and false at the middle. Finite lists with their two-sided quotients give the ordered observations used at successive ranks. The forest argument uses only the forward order preservation of these observations by $\mathcal W$ and the cut law for (3). Thus with
$$
                      b=\max_{t\in N}(|N|-|NtN|)
$$
the exact sequence is stationary from $b$ on. Moreover, each $x$ in an exact old product row at $l$ has a replacement $x'\equiv_{\mathcal V}x$ in $Q_b$ at $(l,(F_a)_a)$ with all $D_{R_a}(x)\subseteq F_a$. This is the only deep lemma imported here. In a paper the finite approximation and retained-block proofs in CP should be included.

For the requested public row, lift first to a dominating exact old product record as in (9). The replacement preserves $\pi(x)$ and the old $D(x)$, and lists all required new entries. Conversely soundness makes every listed entry true at an actual word of that public product row. Consequently taking the union of the old projections at the last round over decorated records covering the desired new entries gives **exactly** the requested projection of $\langle B\rangle$. This proves the new $\mathrm{Gen}$ and completes
$$
 X_e(\mathcal V)\ \Longrightarrow\
 X(\operatorname{Pol}\mathcal V)
 \quad\text{and covering for }\operatorname{Pol}\mathcal V .
$$
All loops in the reduction use finite tables. The calls to old generation and old pairs use functions at already completed rounds. The only further parameters of new compositions are old presentations. Formula (4) is therefore well founded.

## 5. Initialization and iteration

For the trivial lattice use the constant one-element parameter and one-point values. The projection of $B$ is its set of nonempty records. Generation is the downward closure of the finite submonoid generated by that set. Indeed each product of nonempty fibres is nonempty and a nonempty limit set has a nonempty approximating set. The pair table is the Cartesian product of the two finite supports. This gives $X$ directly. For a finite quotienting lattice include the recognizing coordinate $\gamma$. Intersect that Cartesian product with the finite comparison on the two prescribed images. This works because every test in the lattice is recognized by $\gamma$.

For a Boolean quotienting lattice of group languages use CP's group tuple and regular descriptions $[K]_\pi$, assuming singleton-versus-regular separation at the identity. The parameter family is again trivial. Generation is the path calculation of CP, “Group languages”, with edge labels the projected rows. For the idempotent part of the pair table return the singleton identity iff it lies in both projected rows. This is exact since the identity is the only idempotent in a group, and representatives there agree on the group languages. Add finite lattice tests by comparing the prescribed $\gamma$-images if required. This proves $X_e$ and yields full $X$ after one polynomial step. No computation of intersections of two arbitrary group-language projections was assumed or derived for the initial basis.

Complement and polynomial closure now give the pure-order recurrence, and iterate over Boolean bases by SP §8. Polynomial closure of the complement need not supply the Boolean jump for an arbitrary non-Boolean predecessor. The distinction and the example in SP §8 remain relevant. Nothing above asserts a Boolean-closure theorem.

### Optional first Boolean jump

Suppose $\mathcal P$ is polynomially closed, has $X_e$ and has CP's basic filter $J_{s,b}$ with the same descriptions and an auxiliary coordinate $\gamma$ included in $\mu$. Then the calculation also gives $X(\mathcal W)$ for $\mathcal W=\operatorname{Pol}(\operatorname{Bool}\mathcal P)$. Use the semantic premise $H\equiv_{\mathcal P}Z_j$ in (5) and in the exact comparison rounds. SP §8 explains the need for this variant and the literal case, where all literals are isolated by $\operatorname{Bool}\mathcal P$.

In (7) reverse the $\mathcal P$-pair, so $z_j\le_{\mathcal P}h_j$, and apply $J_{s,s c_j s}$ to each idempotent slice $Y_{I,j}$, where $\widehat\gamma(h_j)=s$, $\widehat\gamma(z_j)=c_j$. A required batch passes since $H\le_{\mathcal P}HZ_jH$ at the common value. Conversely set $x_j=h_j^\omega$ and $p_j=h_j^{\omega-1}$. The word $y_j=p_j z_j x_j$ satisfies $y_j\le_{\mathcal P}x_j$, $x_j y_j x_j=y_j$ and $\pi(y_j)=\pi(p_j h_j x_j)=\pi(x_j)$ by value invariance. Its $\gamma$-image is $s c_j s$. CP's filter at the selected idempotent value gives $x_j\le_{\mathcal P}y_j$ for these same words.

Use $c=\prod_j x_j$, $X=c^\omega$ and, for $c=A x_j B'$, take $L_j=c^{\omega-1}A p_j$, $T_j=x_j B'c^\omega$. Then
$$
 L_j z_j T_j=c^{\omega-1}A y_j B'c^\omega
       \equiv_{\mathcal P}c^{\omega-1}A x_j B'c^\omega=X .
$$
Every $\mathcal W$ upper of a flank agrees with it on $\mathcal P$. Replacing the flanks as before therefore gives the required equivalence for every middle in $FJF$. The same $g$ and the exact formula follow. All other arguments are unchanged. This covers the first jump for the finite and group-enriched examples using the matching in CP. It does not address the more general selection and patterned-upper hypotheses of CP's second theorem.

## 6. What has changed

**Genuine proof simplifications.**

1. The pair table includes both orientations by transpose and all ordinary regular pairs by specialization. Constructing the next table is the single identity (4). There is no second construction for incoming comparisons, no new idempotent comparison constructor to propagate and no separate clause for exact regular cones.
2. The synchronized product of relations handles all simultaneous observations. New observations are just compositions with the preorder. No case analysis on the depth of nested comparisons appears.
3. Most importantly, (5)–(8) compute the **exact** projections needed by generation. There are no required/permitted pairs of test maps, no distinct systems $B,U$ or $R,S$, and no transport of one-sided errors through the constructions. This is a consequence of batching, not a convention that silently requires stronger answers from the old procedure.
4. The proof still needs the semantic saturation lemma, including its rank and finite precision arguments. It also needs the distinction between a product record and its weakenings in that lemma. Exact projections do not make that distinction disappear.

**Comparison with the previous hypothesis.** This is a new sufficient invariant. The full pair function of (2) can handle two arbitrary presented multiplicative relations. A regular cone (SP (R)) only directly handles a regular image as the second argument. The proof does not identify these two capabilities. Conversely an exact projection function is required only on exact presentations here, whereas SP allows inputs specifying two different bounds. The two hypotheses should not be ordered by strength solely from the change of vocabulary.

There is a useful intermediate implication. If all old parameters in SP are exact multiplicative relations, and the representation computes their literal entries exactly, the same polynomial construction can start from SP's old operations alone. On an exact input $B$ its exact projections are an SP presentation of $B$ within $\langle B\rangle$, so old generation returns exact projections. At (7) use the old outgoing idempotent comparison on $P[D]$ and $R_a$ with each permitted system equal to its required system and ask the empty external list. Every required $H$ still contributes. Each returned value now has the form $\pi(h_j^\omega)$ for $h_j\le z_j$ with the stated records. Use $c=\prod h_j^\omega$ and the split $c^{\omega-1}A h_j^{\omega-1}\cdot h_j\cdot h_j^\omega B'c^\omega$. The two flanks have the old records and the proof goes through, even if $\pi(h_j)$ itself is not idempotent. The unit calculation also works because the isolated image forces $h=\varepsilon$. This bridge does not drop arbitrary inexact input parameters. A projection function on exact parameters need not supply answers to the other parameters of a pre-existing SP presentation.

**Insufficient data at a fixed representation.** Even the exact regular cone alone can lose the arbitrary second relation. For $\mathcal V=\Sigma_2[<]$ on $\{a,b\}$ let $\mu$ isolate $\varepsilon,a,b$ and collapse length at least two to a single zero $s$. The exact regular cone is $\{\widehat\mu(u)\}$ everywhere, since the four image languages belong to $\operatorname{Bool}(\Sigma_1[<])$. For $x=a$ or $b$, put a second record bit $1$ at $u$ precisely when it has arbitrarily many $x$'s as subsequences, and always allow bit $0$. Pair the bit with $\widehat\mu(u)$. With $0<1$ and bit multiplication OR these are two closed multiplicative relations $B^a,B^b$. Indeed unbounded occurrence in a concatenation is equivalent to unbounded occurrence in one factor, and each unbounded occurrence condition is an intersection of closed tests. The relations have identical projections against the regular cone and its finite products. For comparison take $R$ to be the graph of the refinement of $\mu$ recording whether an $a$ occurs. At entry $(s,1)$ for $B$ and $(s,\text{no }a)$ for $R$, the pair table for $B^a$ is false by the occurrence test. The table for $B^b$ is true using $b^\omega$ on both sides. This refutes the attempted formula using just these fixed regular projections. It does not refute the existence of a richer family for this class, nor does it prove a separation between the existential properties $X_{\rm obs}$ and $X$.

Even knowing the ordinary finite-morphism images of arbitrary closed sets is a different promise. For a machine $T$ take the unary singleton $\{a^{n!}\}$ if it first halts at stage $n\ge1$, and $\{a^\omega\}$ if it never halts. Its finite-morphism images are uniformly computable by simulating up to the computable factorial stabilization threshold for each finite image. Existence of a member above $a^\omega$ for the subsequence order would decide nonhalting. This last example is only about raw compact sets. It is not asserted to meet the cut and product conditions of (2).

## Editorial recommendation

State (1)–(2) first with finite Boolean tables. Use (4) to explain why the strengthened hypothesis propagates, then focus the proof on generation and the burst identity (7). Introduce the optional value coordinate when treating groups. The auxiliary family is a choice of representation, not an extra decidability assumption about all closed subsets of the free profinite monoid. The resulting proof uses both of the draft's central objects, its finite relation of pairs and its profinite burst, while replacing the faulty stopping argument by the semantic saturation lemma.
