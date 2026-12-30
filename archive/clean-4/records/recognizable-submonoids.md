# Recognizable stable submonoids

Proposal for [Sections 2.2 and 4](../main.tex) of clean-4. The manuscript is unchanged by this proposal. We use its notation. Fix finite monoids $L,H$, the same closed relation $S$ on $H$, the quotienting lattice $\mathcal V$ and the set coordinate throughout all rounds of Lemma 17. Stability refers to Definition 14 for these data. Here $E=2^H$ has setwise multiplication.

## What the finite image should preserve

A subset of $\widehat{A^*}$ is **recognizable** if it is the inverse image of a subset of a finite monoid under a continuous morphism. For a finite monoid $T$, a relation $R\subseteq\widehat{A^*}\times T$ is recognizable if a finite morphism $\alpha$ on words determines $R(u)$ from $\hat\alpha(u)$. Equivalently one recognizes its graph by $(u,t)\mapsto(\hat\alpha(u),t)$. Indeed any continuous morphism on the product is determined by its restrictions to the two factors. A continuous morphism into a finite monoid is determined by its restriction to finite words.

The following fact lets us use the same finite-image argument twice.

**Lemma.** Given a finite morphism $\alpha$ and finitely many closed sets of profinite words, there is a finite morphism $\beta$ refining $\alpha$ with the following property. For each preimage $P$ of a single element under $\hat\beta$, there is a profinite word $v$ with the common $\hat\alpha$-image of $P$ which belongs to **every one of the closed sets meeting $P$**.

Here and below we take the image as codomain. A refinement records the old image as well as the new one. The word $v$ can lie outside $P$.

**Proof.** Join $\alpha$ to successively more of the finite morphisms in an enumeration. If the conclusion always fails, choose a bad preimage at each stage. Pass to a subsequence on which its $\hat\alpha$-image and the list of sets it meets are fixed. Take one word from each such intersection. By sequential compactness pass to a further subsequence on which all the chosen words converge. For each fixed finite morphism, all the chosen words at stage $n$ have the same image once $n$ is large enough. Hence the limits are one and the same word. It has the required $\hat\alpha$-image and belongs to every set on the list by closedness. This contradicts the choice of the preimages. An empty list cannot fail. $\square$

In particular disjoint closed sets can be separated by a finite morphism. Applying this to a single point and a disjoint closed set gives the familiar description of a closed set as the intersection of its recognizable supersets.

## Lemma 17

**Finite approximation.** Every closed submonoid stable under insertion is the intersection of the recognizable submonoids containing it that are stable under insertion.

**Bound.** For an arbitrary closed submonoid $Q_0$ of $\widehat{A^*}\times L\times E$, with $E=2^H$, the least closed stable submonoid containing $Q_0$ is obtained after $b=|E|-1$ rounds.

The approximation statement alone supplies no bound. Here is one proof of both assertions, separating the uses of finiteness and compactness.

For $F\in E$ define its rank by $d(F)=|E|-|FE|$. We have $0\le d(F)\le b$ and $d(XFY)\ge d(F)$ since $(XFY)E\subseteq X(FE)$. Each strict insertion into an idempotent $F$ gives an idempotent $G$ with $GF=FG=G$. Thus $GE\subseteq FE$, and $F$ cannot belong to $GE$ since that would give $GF=F$. Hence $d(G)>d(F)$.

**The bound.** Put $Q_{i+1}=\Phi(Q_i,S)$. Every pair in $Q_{i+1}\setminus Q_i$ has set coordinate of rank at least $i+1$. Indeed a strict insertion raises the rank. For $i>0$ an insertion whose premise was already in $Q_{i-1}$ has its conclusion in $Q_i$, since the same middle word and value still qualify. Thus by induction each insertion producing a pair outside $Q_i$ has the claimed rank. A product outside $Q_i$ has a factor outside it, and a convergent sequence with limit outside $Q_i$ is eventually outside it, with eventually constant set coordinate. This proves the claim for the whole round. Hence $Q_{b+1}=Q_b$. Leastness follows by induction on rounds.

**Finite approximation.** Let $Q$ be closed and stable. Fix a finite morphism $\alpha_b$. We construct a recognizable stable submonoid $R$ containing $Q$ with **the same image as $Q$ under** $(u,t)\mapsto(\hat\alpha_b(u),t)$. The recognizer of $R$ may be finer than $\alpha_b$.

For each $t\in L\times E$ and $m\in H$ consider the closed sets
$$
 \{u:t\in Q(u)\},\qquad
 \{h:h^2=h,\ \exists z\ (h\le_{\mathcal V}z,\ m\in S(z))\}.
$$
The latter are compact projections by closedness of the preorder and the graph of $S$. Starting with $\alpha_b$, choose $\alpha_i$ by the lemma as a refinement of $\alpha_{i+1}$ for these sets, working backwards to $i=0$. Put
$$
 t\in R_i(u)\ \Longleftrightarrow\
 \exists v\quad \hat\alpha_i(v)=\hat\alpha_i(u),\quad t\in Q(v).
$$
Each $R_i$ is the inverse image of the image of a submonoid, and
$Q\subseteq R_0\subseteq\cdots\subseteq R_b$.

Every insertion from $R_i$ at $h$ lands in $R_{i+1}$ at $h$ for $i<b$. Indeed, if $t$ is present and $m$ is permitted there, the $\hat\alpha_i$-preimage of $\hat\alpha_i(h)$ meets both closed sets displayed above. The lemma gives **one** idempotent word $v$ with the same $\hat\alpha_{i+1}$-image as $h$, carrying $t$ in $Q$ and permitting $m$. The value $t$ itself is idempotent by the premise of insertion. Stability of $Q$ gives $t[\{m\}]\in Q(v)$, as required.

Now take $(l,F)$ at $u$ from $R_{d(F)}(u)$. This defines $R$ recognizable by $\alpha_0$ since this morphism refines all the others. It contains $Q$ and so contains the unit. For a product with set coordinate $FG$, both factors are available in $R_{d(FG)}$ by the rank inequality. A strict insertion from $F$ to $G$ lands in $R_{d(F)+1}\subseteq R_{d(G)}$. Thus $R$ is a stable submonoid. The inclusions $Q\subseteq R\subseteq R_b$ give the promised image equality.

Given $(u,t)\notin Q$, choose $\alpha_b$ separating $u$ from the closed set $\{v:t\in Q(v)\}$. The constructed $R$ excludes $(u,t)$. This proves finite approximation. $\square$

One can instead prove the two assertions together. In the approximation argument use $Q_i$ in place of $Q$ in the definition of $R_i$ and in its first closed set. An insertion then takes $Q_i$ into $Q_{i+1}$. The inclusions $R_i\subseteq R_{i+1}$ follow from refinement and $Q_i\subseteq Q_{i+1}$. Thus we obtain a recognizable stable submonoid containing $Q_0$ and contained in the inverse image of the image of $Q_b$. Every point outside $Q_b$ can be excluded by choosing $\alpha_b$ to separate it from $Q_b$ on its fixed value coordinate. Conversely every recognizable stable submonoid containing $Q_0$ is closed and contains all $Q_i$ by induction. Hence $Q_b$ is the intersection of all such submonoids and is itself stable. It is least among closed stable extensions by the same induction. Taking $Q_0$ already stable gives finite approximation. The separate proof makes it apparent that the round bound uses no approximation.

## The further simplification in Theorem 16

It suffices to prove the first assertion for **recognizable** $Q$. Indeed, if it fails at $u,l$, all the finitely many triples $(u,l,G)$ with $G\supseteq D(u)$ are outside $Q$. By finite approximation we can exclude them all from a single recognizable stable submonoid containing $Q$, taking a finite intersection. This submonoid still satisfies the assumption on the generators. The first assertion would give a contradiction. Only after returning to the original $Q$ do we use soundness to conclude equality.

Let $\alpha$ recognize $Q$. Apply the lemma from the preliminaries to
$$
 \{h:h^2=h\},\qquad
 B_l=\{u:(u,l)\in B\}\ (l\in L),\qquad
 \{u:m\in D(u)\}\ (m\in H).
$$
These sets are closed by continuity, compactness of $B$ and closedness of membership in the support. Let $\beta:A^*\to N$ be the resulting refinement and put $P_x=\hat\beta^{-1}(x)$. For each $x\in N$ take the word $v_x$ supplied by the lemma. Then
$$
 Q(w)=Q(v_x),\qquad D(w)\subseteq D(v_x)\qquad(w\in P_x).
$$
Two consequences replace both neighborhood arguments.

* If $P_x$ meets $B_l$, then $(v_x,l)\in B$. Thus $(l,D(v_x))\in Q(w)$ throughout $P_x$. This gives a bound on the full supports of the entire preimage at a generator.
* If $e^2=e$, then $P_e$ contains an idempotent word, by taking an idempotent power. Hence $v_e$ is idempotent. Insertion at this one word can account for every middle value arising anywhere in $P_e$.

The common first word matters in both conclusions. In the second, $v_e$ need not have image $e$ under $\hat\beta$. Its image under $\hat\alpha$ suffices.

### What the forest proof now needs to remember

One can describe the induction without a general construction of compact sets. At each fixed height of the forest in $N\times L$, each product $(u,l)$ below a node lies, in its word coordinate, in a product
$$
                 P_{x_1}\cdots P_{x_k}
$$
of **bounded length** depending only on the height and the finite monoids. On this entire product there is a single $F$ with $D(w)\subseteq F$ and $(l,F)\in Q(w)$. The product has the common $\hat\beta$-image of $u$.

At a leaf use $P_x$ as above. At a binary node concatenate the two lists of preimages and multiply the bounds, using $D(w w')=D(w)D(w')$ and closure of $Q$ under products.

For a node of higher arity the children all have the same idempotent pair $(e,l)$. Whenever we select two disjoint intervals of children with the same idempotent product $F$ of bounds, keep the two corresponding products of preimages. If there are children in between, replace their whole product by $P_e$. If the intervals are adjacent insert no preimage. In either case the common image stays $e$. The support is bounded by $FD(v_e)F$ in the first case and by $FF=F$ in the second. Both are contained in $F[D(v_e)]$. Multiplying along either interval puts $(l,F)$ in $Q(w)$ for some $w\in P_e$, hence in $Q(v_e)$. Each $m\in D(v_e)$ occurs above $v_e$ in $\mathcal W$ and therefore also in $\mathcal V\subseteq\mathcal W$. Since $v_e$ is idempotent, Lemma 15 and stability supply $(l,F[D(v_e)])$ at $v_e$ and therefore throughout $P_e$.

For the length bound, take $r=2^{3|E|}+1$ as in the manuscript. Among the first $r$ children of any remaining suffix of length at least $r$, a nonempty interval has idempotent product by the forest theorem in $E$. Pair it with the rightmost subsequent disjoint interval of length at most $r$ having that product, if one exists. Otherwise keep it alone. Keep the preceding children in either case and continue after the chosen interval or pair. That idempotent product cannot recur in a short interval of the remaining suffix. There are at most $|E|$ steps. Each retains at most $2r$ child lists and adds at most one preimage. Fewer than $r$ children remain. This propagates a uniform bound on length.

Simon's theorem with Kufleitner's height bound, as cited in Section 4.2, now gives only finitely many possible products of preimages. For $l\in[B](u)$ take a sequence of finite products of generators converging to $(u,l)$, using the generator $(\varepsilon,1)$ for the empty product. Pass to a subsequence on which $l$, the list of preimages and the bound are fixed. The product of those preimages is closed, so it contains $u$. This proves the first assertion.

It is important to keep products of preimages. Only $P_xP_y\subseteq P_{xy}$ is automatic. For parity on a unary alphabet, $P_1P_1$ omits the empty word while $P_0$ contains it.

## Elsewhere in the paper

For the passage from regular languages to recognizable sets, it suffices to prove that the closure of a regular language $\mu^{-1}(F)$ is $\hat\mu^{-1}(F)$, that such preimages are closed, and that their membership is eventually constant on any convergent sequence. Boolean operations follow by joining morphisms. Products of the closures agree with the closure of the product by continuity, compactness and density. Regular languages are closed under concatenation, so these products are recognizable as well.

Lemma 18 can therefore use that the intersection of two such products containing a profinite word contains a finite word, and that a sequence converging into one of these products is eventually in it. In Section 8, use “closure” for the extension of a regular language. The equivalence between recognizability and being both open and closed need never be stated. Sequential compactness and passage to limits still do real work. The recognizers in the approximation proof are existential. The finite recursion of Sections 5–6 is still needed for effectivity.

One can also dispense with open sets and neighborhoods throughout. Define closed sets by sequences. A countable cover of a closed set by recognizable sets has a finite subcover. Otherwise take a point missing the first $n$ sets for each $n$ and pass to a convergent subsequence. Its limit belongs to a covering set, contradicting eventual agreement in that set. Regular languages are countable. This suffices for Lemma 7 and the covering observation after it. In Lemma 8 apply the same argument to the complements of the individual requirements on pairs of factors, restricted to the closed set of cuts. A regular language witnessing failure of an inequality at a limit witnesses failure eventually along any sequence converging to that pair. No converse characterization of recognizable sets is required.
