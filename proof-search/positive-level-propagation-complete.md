# One step of polynomial closure, with proofs

We prove a uniform step for deciding separation and covering at the **positive half levels** of a concatenation hierarchy. At each step we also construct the operation needed at the next step. The initial operation is a calculation on finite graphs. In particular the construction applies to pure order, finite quotienting lattices and, under a stated separation hypothesis, bases of group languages. It requires no decision algorithm for the intervening Boolean levels and gives no such conclusion about them.

The point of the step is to preserve comparisons **at one and the same first word**. Suppose an idempotent profinite word $H$ has upper words $v_r,v_{r'}$ for a comparison $\le_{\mathcal W}$. If we can insert a word $z$, we obtain

$$
 H\le_{\mathcal W}HzH\le_{\mathcal W}v_r z v_{r'} .
$$

The second comparison uses both upper words of this $H$. At the next level the construction will have to ask for

$$
 z\le_P h,\qquad h\le_{\mathcal W}v_r,\qquad h\le_{\mathcal W}v_{r'} ,
 \qquad \mathcal W=\operatorname{Pol}(\operatorname{Bool}(P)).
$$

The upper word of the lower comparison is itself the common first word of the other two. We will see why the computation can keep the value of $z$ alone, provided it can ask for all these comparisons together.

The [short statement](_archive/pdf/positive-level-propagation-fresh.tex) and the [local manuscript](../src/main-flawed.tex) provide the notation. All the propagation arguments are given below. The principal steps are [the basic theorem](#the-basic-one-step-theorem), [the extension](#allowing-a-condition-on-one-upper-word), [semantic saturation](#semantic-saturation), [computing the first step](#computing-the-first-step), [computing a higher step](#computing-a-higher-step) and [the decisions and corollaries](#decisions-and-corollaries).

## Words, languages and comparisons

Fix a finite alphabet $A$. A **quotienting lattice** of regular languages contains $\emptyset,A^*$ and is closed under finite unions, finite intersections and left and right quotients by words. For a class $\mathcal D$, let $\operatorname{Pol}(\mathcal D)$ consist of finite unions of products

$$
 K_0a_1K_1\cdots a_m K_m,\qquad K_i\in\mathcal D,\quad a_i\in A,\quad m\ge0 .
$$

A factorization in such a product specifies the displayed occurrences of the letters. Write $\operatorname{Bool}(\mathcal D)$ for closure under finite unions, intersections and complement in $A^*$.

### Limits and finite observations

A finite morphism means a monoid morphism $\mu:A^*\to M$ into a finite monoid. Use one representative of every such morphism up to renaming. There are countably many, by finite tables and letter images. A profinite word in $\widehat{A^*}$ is a simultaneous limit of finite words under these morphisms. In each coordinate the images are eventually constant. Equal tuples represent the same word. Write $\widehat\mu$ for the extended coordinate. The finite words embed, since every singleton is regular and recognized by a finite morphism. Products are coordinatewise and continuous. Write $\varepsilon$ for the empty word.

For a subset $X$ of words or tuples let $\operatorname{Lim}(X)$ be the set of limits of sequences in $X$, including constant sequences. A set is **closed** if it contains these limits. If $x_n\in\operatorname{Lim}(X)$ tends to $x$, choose $y_n\in X$ agreeing with $x_n$ on the first $n$ coordinates, or all if fewer. Then $y_n\to x$. This proves closedness of $\operatorname{Lim}(X)$. Every sequence of profinite words has a convergent subsequence by successive extraction and diagonalization on the finite coordinates. The limiting tuple is represented by finite words by the same approximation argument. These facts apply to finite tuples of words and to projections onto any chosen coordinates. In particular a projection of a closed set of such tuples is closed, by taking a convergent subsequence of witnesses.

Specifying finitely many coordinates gives a basic open neighbourhood. It is also closed, hence **clopen**, since disagreement in at least one of these coordinates gives an open complement. These sets form a countable basis. Closed subsets are compact. Indeed refine an open cover to a countable cover by basic sets. If no finite initial segment covers, points outside successive initial segments have a convergent subsequence with limit outside every basic set of the cover, a contradiction. Conversely a point in the topological closure can be approximated by matching the first $n$ coordinates, so this agrees with the sequential definition.

For regular $K=\mu^{-1}(E)$,

$$
 u\in\operatorname{Lim}(K)\quad\Longleftrightarrow\quad\widehat\mu(u)\in E .
$$

Indeed any sequence of finite words tending to $u$ eventually has its image. We interpret a regular test on a profinite word by this rule. Finite Boolean operations on regular tests commute with taking their limits, by one common recognizing morphism. For a fixed finite product of languages its limits are exactly products of limits of the factors. One direction follows by simultaneous approximation, the other by choosing factorizations and extracting convergent subsequences of all factors. The same argument works for subsets of profinite words and for tuples. The empty product is the singleton consisting of the unit.

The powers of any element of a finite monoid are eventually periodic, since once two powers agree their respective successors agree. Thus for every profinite word $h$ the limits

$$
 H=h^\omega=\lim_n h^{n!},\qquad p=h^{\omega-1}=\lim_n h^{n!-1}
$$

exist. Every eventual period divides $n!$ for large $n$. It follows in each finite coordinate that $H^2=H$, $ph=hp=H$ and $Hp=pH=p$. These powers commute with projection and are continuous, since a resulting finite coordinate depends only on the original coordinate.

Define

$$
 u\le_{\mathcal D}v\quad\Longleftrightarrow\quad
 \forall K\in\mathcal D\
 (u\in\operatorname{Lim}(K)\ \Rightarrow\ v\in\operatorname{Lim}(K)).
$$

Call $v$ an **upper word** of $u$ for this comparison. Write $\equiv_{\mathcal D}$ for mutual comparison. This is agreement on $\mathcal D$, equivalently on $\operatorname{Bool}(\mathcal D)$. Comparisons are reflexive, transitive and closed under simultaneous limits by eventual membership in each test. For a class closed under quotients, $u\le_{\mathcal D}v$ implies $xuy\le_{\mathcal D}xvy$. Indeed for $K\in\mathcal D$ choose finite words $a,b$ having the images of $x,y$ under a morphism recognizing $K$. Testing $xuy$ in $K$ is testing $u$ in the quotient $\{w:awb\in K\}$. Apply the comparison and reverse the translation. Replacing each factor in turn proves multiplicativity.

### Two pairs can lose the first word

For finite $\mu:A^*\to M$ a **record** $(s,F)$, $F\subseteq M$, at $u$ requires

$$
 \widehat\mu(u)=s,\qquad
 \forall r\in F\ \exists v_r\in\widehat{A^*}\
  (u\le_{\mathcal W} v_r\ \land\ \widehat\mu(v_r)=r).
$$

For $\mathcal W=\operatorname{Pol}(\{\emptyset,A^*\})$ the finite comparison is the subsequence relation. The nonempty products test subsequences, including the entire first word. On $\{a,b,x,y\}$ identify $ab$ with $ba$ in every context and collapse all words of length greater than three to zero. The resulting quotient is finite. The fibre of $s=\mu(ab)$ is $\{ab,ba\}$, and those of $r=\mu(axb)$ and $r'=\mu(bya)$ are singletons. These finite sets acquire no new elements on taking limits. We have $ab\le_{\mathcal W}axb$ and $ba\le_{\mathcal W}bya$, but neither first word works for both. Thus the two pairs $(s,r),(s,r')$ do not give the record $(s,\{r,r'\})$. This example needs no idempotence.

Order these records by $(s,F)\le(t,G)$ when $s=t$ and $F\subseteq G$. The stronger requirement is on the right. Multiply by $(s,F)(t,G)=(st,FG)$, where $FG=\{fg:f\in F,g\in G\}$. The unit is $(1_M,\{1_M\})$. Products of witnesses suffice by multiplicativity. A word with an idempotent record retains it through positive powers and their limits, by simultaneous extraction of upper words for the finitely many requests.

### Polynomial closure and insertion

**Closure properties.** If $\mathcal D$ is a quotienting lattice then $\operatorname{Pol}(\mathcal D)$ is a quotienting lattice. It contains $\mathcal D$ by $m=0$. For the quotient of a displayed product by an initial letter, take the union of removing it from $K_0$ by quotient and, if $m\ge1$, $\varepsilon\in K_0$ and the letter equals $a_1$, keeping the suffix beginning at $K_1$. The other end is symmetric. Iterate and distribute over unions.

To intersect two products, consider all orders of their two lists of displayed occurrences, allowing coincidences of equal letters from opposite lists. In a word realizing one order, the combined list cuts the word into factors. For each such factor $u$ allow all replacements $v$ satisfying

$$
 xuy\in K\ \Rightarrow\ xvy\in K\qquad(x,y\in A^*)
$$

for every intervening or outside language $K$ of the two original products. This is a finite intersection of quotients because only the two context images in a finite recognizing monoid matter. The resulting language belongs to $\mathcal D$ and contains $u$. The replacements preserve both factorizations one at a time, even after other replacements, because all contexts were allowed. There are finitely many combined orders and finitely many choices of the sets of quotients used. The union of these products is exactly the intersection. Distribute over finite unions.

Expanding products and distributing over unions gives $\operatorname{Pol}(\operatorname{Pol}(\mathcal D))=\operatorname{Pol}(\mathcal D)$. This class is closed under ordinary concatenation too. For $K,L$ in it use the union of $K a(a^{-1}L)$ over $a\in A$, adding $K$ if $\varepsilon\in L$. Boolean closure preserves quotient closure since quotients distribute over Boolean operations.

**Insertion lemma.** For $H^2=H$ and a quotienting lattice $\mathcal D$,

$$
 H\le_{\mathcal D}HzH\quad\Longleftrightarrow\quad
 H\le_{\operatorname{Pol}(\mathcal D)}HzH .
$$

The reverse implication uses inclusion. For the forward one take a polynomial containing $H$ in its limits and one product $L=K_0a_1\cdots a_mK_m$ of its finite union with the same property. If $H=\varepsilon$ then $m=0$ and the hypothesis suffices. Otherwise take one finite morphism $\alpha$ recognizing $L$, all the $K_i$ and $\{\varepsilon\}$. Choose finite $h,w$ with the images of $H,z$. Then $h\ne\varepsilon$ and $\alpha(h)$ is idempotent. We have a factorization

$$
 h^{m+3}=x_0a_1x_1\cdots a_m x_m,\qquad x_i\in K_i .
$$

At most $m$ copies of $h$ contain a displayed occurrence. One of the $m+1$ interior copies therefore lies entirely inside some $x_j=p h q$. The quotient $T=\{v:pvq\in K_j\}$ belongs to $\mathcal D$ and is recognized by $\alpha$. From $h\in T$ get $H\in\operatorname{Lim}(T)$, hence $HzH\in\operatorname{Lim}(T)$ and $hwh\in T$. Replacing that copy by $hwh$ leaves the resulting word in $L$. If it was copy $i$, the new word is $h^i w h^{m+4-i}$, of image $\widehat\alpha(HzH)$. This proves the claim. In particular $H\le_{\mathcal D}z$ suffices since $H=HHH\le_{\mathcal D}HzH$.

### Cuts of profinite words

**Common refinement.** Two finite factorizations of one profinite word admit a single factorization refining both. Around each given factor take the regular language of finite words agreeing with it on the first $n$ finite morphisms. The two concatenations of these neighbourhoods have the prescribed word in their limits. Their intersection therefore contains a finite word. Choose its two factorizations and order the cuts including ties. Along a subsequence fix this order, then take simultaneous limits of the pieces. Their blocks agree with the prescribed factors in every finite coordinate. A single letter cannot split nontrivially, by its singleton test. Empty pieces may be inserted at tied cuts.

**Transfer to the same upper word.** If $\mathcal D$ is a lattice containing $A^*$ and closed under concatenation and $x_1\cdots x_n\le_{\mathcal D}v$ for $n\ge1$, then $v=v_1\cdots v_n$ with $x_i\le_{\mathcal D}v_i$. List the regular tests of $\mathcal D$ (repeat a finite list). Intersect the tests among the first $k$ containing each $x_i$, using $A^*$ for an empty intersection. Their concatenation contains the source in its limits, hence also $v$. Factor this same $v$ accordingly. A convergent subsequence of the factorizations as $k$ grows gives all comparisons. Throughout the proof a cut is transferred to a particular upper word, so any further factorization of it can be refined at the same time.

## The basic one-step theorem

Let $\mathcal C$ be a quotienting lattice. Put

$$
 P=\operatorname{Pol}(\mathcal C),\qquad
 V_1=P,\qquad P_j=\operatorname{Pol}(V_j),\qquad
 V_{j+1}=\operatorname{Bool}(P_j)\quad(j\ge1).
$$

Thus $P_1=P$, $P_2=\operatorname{Pol}(\operatorname{Bool}(P))$ and all these classes are quotienting lattices. Write $\le_j$ for $\le_{P_j}$. Starting at $P$ allows its languages to distinguish words from the outset and leaves the positive levels unchanged.

### Effective matching

Choose a tuple $\pi(u)=(\widehat\nu(u))_\nu$ of finite morphism values and write $Q=\pi(\widehat{A^*})$, possibly infinite. Use coordinatewise products, limits and idempotent powers. In the basic theorem all fibres of each $\nu$ belong to $P$. Consequently $u\le_P v$ implies $\pi(u)=\pi(v)$. Also fix a finite morphism $\gamma:A^*\to S$. Neither observation need determine the other.

The following operation on closed $X,Y\subseteq Q$ is specified for every $s,t\in S$ with $s^2=s$. Consider actual pairs

$$
 H^2=H,\quad\widehat\gamma(H)=s,\quad\widehat\gamma(z)=t,\quad
 \pi(H)=e\in X,\quad\pi(z)=q\in Y .
$$

The closed set $\mathsf{Match}_{s,t}(X,Y)\subseteq X$ has two guarantees.

1. Include $e$ for **every** such pair with $H\le_P z$.
2. Every returned $e$ is idempotent. There exists **one** $q\in Y$ such that **every** such pair at $e,q$ satisfies $H\le_P HzH$.

Even in the basic case the second condition gives $e=eqe$ for an actual pair, which need not force $q=e$. Also $H\le_P HzH$ need not imply $H\le_P z$. For the trivial base take $H=a^\omega,z=\varepsilon$ and test for an $a$. The universal condition lets us use particular witnesses that already satisfy other requirements. The guarantees concern arbitrary closed inputs. Values need not be realizable at prescribed finite images. The existential partner must still belong to $Y$, while the universal assertion ranges over actual pairs only.

Require finite descriptions of closed sets supporting the following computations.

- Start with $\{\pi(w)\}$ for finite $w$.
- On a finite directed graph with specified initial and final vertices and described sets on edges, take the limits of products along all finite accepting paths. On each traversal choose independently from the edge set. A path of length zero at an initial and final vertex contributes $1_Q$. A graph without an accepting path gives $\emptyset$. Parallel edges give finite union and consecutive edges give product, since fixed products of closed sets are closed.
- Compute $\mathsf{Match}$ on described inputs and decide emptiness of described sets.

Call this **effective matching**. No enumeration of $Q$ or arbitrary point membership operation is required. If $A$ varies require uniform algorithms and $\gamma$ computable from $A$. For regular $K$ the graph operation gives

$$
 [K]_\pi=\{\pi(u):u\in\operatorname{Lim}(K)\}
$$

by putting $\{\pi(a)\}$ on edges reading $a$ in a finite automaton. Project a convergent sequence for one inclusion and extract a convergent subsequence of the path words for the other.

### Recovering an already chosen pair

Fix $s^2=s$ and $b=sbs$. On pairs $H^2=H$, $y=HyH$ with images $s,b$ under $\widehat\gamma$ and $\pi(H)=\pi(y)=e$, **one** instance of $H\le_P y$ forces every such pair to pass. Indeed apply the guarantees to $\mathsf{Match}_{s,b}(\{e\},\{e\})$. The first guarantee forces inclusion, and the only possible partner is $e$, so the second gives $H\le_P HyH=y$ for every pair. The singletons used here are mathematical sets, with no effectiveness assumption. This transfer also works in the extension below.

With fibres in $P$ compute, for any described $X$,

$$
 J_{s,b}(X)=\mathsf{Match}_{s,b}(X,[\gamma^{-1}(b)]_\pi).
$$

On each of the indicated pairs at $e\in X$, membership of $e$ in $J_{s,b}(X)$ is equivalent to $H\le_P y$. Necessity of inclusion follows from the first guarantee. Conversely the partner has an actual representative $w$ at $b$. Then $H\le_P HwH$ gives $\pi(HwH)=e$ by the fibre hypothesis, and $HwH$ has image $sbs=b$. Transfer at the single value now gives the desired comparison. Where there is no such pair we need only closedness and inclusion in the idempotents of $X$.

For later use, even without invariance under one-way comparison the exact idempotent filter is

$$
 E(X)=\bigcup_{s^2=s}\mathsf{Match}_{s,s}(X,X)=\{e\in X:e^2=e\}.
$$

Indeed power a representative of an idempotent $e$ to obtain an idempotent word of value $e$, and use it on both sides. The other inclusion is the second guarantee.

### Rows of witnesses and the operation passed forward

Fix a finite morphism $\mu:A^*\to M$ containing $\gamma$ as a coordinate and recognizing $\{\varepsilon\}$ and every $\{a\}$, $a\in A$. Take products of morphisms to achieve this. Use the same $\mu$ throughout a computation.

A finite ordered monoid $L$ has a partial order compatible with multiplication on both sides. Its elements are records with a morphism $d:L\to M$ constant on comparable elements. In the example $(s,F)$ we use $d(s,F)=s$. A **system of rows** $B$ gives closed sets $B_t\subseteq\widehat\mu^{-1}(d(t))$ for $t\in L$ with $\varepsilon\in B_{1_L}$. The row $B_t$ contains words meeting at least $t$, so we require **weakening**, $B_q\subseteq B_p$ if $p\le q$. Use the next two properties where stated.

- $B$ **admits cuts** if $vw\in B_t$ implies $v\in B_p$, $w\in B_q$ for some $pq\ge t$.
- $B$ is **closed under products** if $B_pB_q\subseteq B_{pq}$, where $XY=\{xy:x\in X,y\in Y\}$.

Form the **closed products**

$$
 [B]_t=\operatorname{Lim}\left(\bigcup_{n\ge0}\ \bigcup_{t_1\cdots t_n\ge t}
 B_{t_1}\cdots B_{t_n}\right).
$$

The empty product has word $\varepsilon$ and record $1_L$. For example take $L=M$ ordered by equality, $d$ the identity, and place the letters and $\varepsilon$ in their image rows. Then $[B]_t=\widehat\mu^{-1}(t)$, by approximation. We want to ask which words in such a product row have all the prescribed upper words.

A **program after $k$ steps**, also called an order-$k$ program, **describes $B$ within $U$** if $B\subseteq U$ row by row, $U$ is closed under products, and it meets the following specification. It takes $t\in L$ and a finite list of $m\ge0$ additional comparisons from one word. For each $a=1,\ldots,m$ supply

- an index $1\le i_a\le k$, a finite ordered monoid $N_a$ with its morphism to $M$ as above and a record $r_a\in N_a$,
- an order-$(i_a-1)$ program describing $R_a$ within $S_a$ on $N_a$. Require $R_a$ to admit cuts and be closed under products.

Thus $S_a$ is closed under products as well. At $k=0$ the list is empty. The order limits the additional comparisons a target program must accept. A record at its input may already encode comparisons from later steps. For example the order-zero target for $z\le_P h$ can require the record of the two $P_2$ comparisons at $h$ in the introduction.

Put $\mathbf R=(R_1,\ldots,R_m)$, and similarly $\mathbf S$. With the inputs fixed, write

$$
 T(B,\mathbf R)=
 \{\pi(u):u\in B_t,\ \forall a\ \exists v_a\in(R_a)_{r_a}\ (u\le_{i_a}v_a)\}.
$$

The program must terminate and return a finite description of a closed set $X$ with

$$
 \boxed{T(B,\mathbf R)\subseteq X\subseteq T(U,\mathbf S).}
$$

We call these the required and permitted bounds. Every returned value has a single permitted first witness for the entire list. The two bounds leave room for a safe insertion $H\le_P HzH$ even when $H\le_P z$ fails. The infinite rows specify the guarantee. Only finite data and programs are inputs. All witness conditions here are closed by simultaneous subsequence extraction.

The **closed-product operation at order $k$** takes such a program with $B$ admitting cuts and constructs an order-$k$ program describing $[B]$ within $U$, uniformly in $\mu,L,d$. Indeed $[B]\subseteq U$ by products, weakening and limits. The output still has to accept arbitrary allowed comparison lists. Computing the answer only for the empty list would lose our ability to use it as the first word of a later comparison.

For regular $K,L_1,\ldots,L_m$ with $m\ge1$, a $\mathcal D$-**cover** consists of finitely many $C_j\in\mathcal D$ with $K\subseteq\bigcup_j C_j$ and for each $j$ some $i$ such that $C_j\cap L_i=\emptyset$. For $m=1$ this is separation when the class is closed under finite unions.

**Theorem 1 (one-step propagation).** Suppose $P$ admits effective matching with fibres in $P$. Given the matching data, $k\ge0$ and the closed-product operation at order $k$, one can construct that operation at order $k+1$, decide covering and separation for $\mathcal W=P_{k+1}=\operatorname{Pol}(V_{k+1})$, and compute for every allowed $\mu:A^*\to M$, $s\in M$ and $F\subseteq M$ the exact closed set

$$
 \{\pi(u):\widehat\mu(u)=s,\quad
 \forall r\in F\ \exists v_r\in\widehat{A^*}\
  (u\le_{k+1}v_r\ \land\ \widehat\mu(v_r)=r)\}. \tag{1}
$$

The class $\mathcal W$ is a quotienting lattice.

## Allowing a condition on one upper word

We give the more general statement before the proof so that the common construction is proved once. For Theorem 1 take only the free interval described below. All clauses about bounds and displayed letters then disappear. We also give the direct calculation using $J$ in that case.

Allow all coordinate fibres of $\pi$ to belong to $\operatorname{Bool}(P)$. Agreement on $P$ still implies equality of tuples. One comparison need not. Over $\{a\}$ with trivial base, $\varepsilon\le_P a$, yet the tuple may record the occurrence of $a$, even after taking idempotent powers. At the second step the program for $z\le_P h$ returns the value of $z$ and we need the power of the **same** $h$ that carries its upper words. From step three on, the preceding comparison already implies agreement on $\operatorname{Bool}(P)$.

### Patterns and selection

Fix a finite list of shapes $I_0a_1I_1\cdots a_d I_d$, $d\ge0$. Each $a_i$ is a letter. Each interval is free ($A^*$), or has its own nonnegative integer bound $k$ and fixed letter costs in $\mathbb N\cup\{\infty\}$, allowing zero. In the latter case $I(k)$ consists of words of total cost at most $k$, with $\infty$ absorbing under addition. A free interval charges zero. At any fixed bound the test is regular by counting up to the bound and using one more state for overflow. Use limits on profinite words, including for the zero-cost test $I(0)$.

Include all contiguous fragments $I_i a_{i+1}\cdots a_j I_j$ with $0\le i\le j\le d$, retaining both end intervals, and the free interval on its own. A **pattern** $D$ is a shape with numerical bounds supplied. For instance over $\{a,b\}$ with costs one for $a$ and infinity for $b$, the pattern $A^*bI(k)bA^*$ asks for two consecutive occurrences of $b$ with at most $k$ letters between them.

In a program designate **at most one** comparison, of index $i_a=1$, and give its shape with bounds left variable. Require its upper word $v_a\in\operatorname{Lim}(D)$ in **both** witness bounds. All comparisons still start at one word. The output is one finite description of a family of closed sets valid for every tuple of bounds. A set at fixed bounds is called a section. With no distinguished comparison use a fixed description as before. At order zero the list is still empty.

For $s^2=s,t\in S$ and $e\in Q$ specify a finite list $T_{s,t}(e)$ of patterns, possibly empty, whose bounds may depend on $e$. For all $h,z$ with $\widehat\gamma(h)=s$, $\widehat\gamma(z)=t$, $\pi(z)=e$, require

$$
\begin{aligned}
 h^2=h,\quad h\equiv_P z
 &\ \Longrightarrow\quad h\in\operatorname{Lim}(D)\text{ for some }D\in T_{s,t}(e),\\
 z\le_P h,\quad h\in\operatorname{Lim}(D)\text{ for some }D\in T_{s,t}(e)
 &\ \Longrightarrow\quad \pi(h^\omega)=e^\omega .
\end{aligned} \tag{2}
$$

The second implication need not give $\pi(h)=e$. The test is imposed on $h$ while the selecting value comes from $z$. Given an answer family for each shape, with section $X_D$ at $D$, compute the fixed description

$$
 \operatorname{Lim}\{e:\exists D\in T_{s,t}(e),\ e\in X_D\}. \tag{3}
$$

This is a uniform operation on descriptions. We do not enumerate all tuples or all numerical bounds.

### Matching a middle given in blocks

Keep the unrestricted $\mathsf{Match}$ with both guarantees, paths and emptiness on fixed descriptions. The pattern on an upper word may, in a first-step insertion, have all its displayed occurrences inside a new middle. For instance we could handle $A^*bI(k)bA^*$ by asking for separate words in $A^*$, $bI(k)b$ and $A^*$, or use one row for the whole pattern. The choice tells us where to cut a required middle and which particular permitted words must fit back together.

For each shape with at least one displayed letter fix once a partition of its list of intervals and letters into nonempty consecutive blocks. It is chosen **before the bounds, input sets and witnesses**. Write $L_1,\ldots,L_r$ for the block languages at the given bounds. Supply fixed closed sets $X,Y_1,\ldots,Y_r\subseteq Q$, an image $s^2=s$ under $\gamma$ and images $m_i$ under $\mu$. Every value of $Y_i$ must be realized at $m_i$. Consider

$$
 H^2=H,\quad\widehat\gamma(H)=s,\quad \pi(H)=e\in X,\qquad
 w=w_1\cdots w_r,\quad\widehat\mu(w_i)=m_i,\quad\pi(w_i)=q_i\in Y_i .
$$

Require a closed subset of $X$, computable as a family in the bounds, with these two guarantees.

1. Include $e$ for every such choice with $H\le_P w$, all $w_i\in\operatorname{Lim}(L_i)$, and $H$ of cost zero in both outer intervals.
2. Each returned $e$ is idempotent. There is one choice of the $q_i\in Y_i$ such that **every** realization above at $e,q_1,\ldots,q_r$ has each $w_i\in\operatorname{Lim}(L_i)$ and satisfies $H\le_P HwH$.

### Remaining algorithms on families

- **One bounded interval.** At prescribed $\gamma$-images the two tuples must determine the truth of the conjunction $z\le_P h$ and $h\in\operatorname{Lim}(I(k))$. From two fixed described sets of values realizable at their respective images, compute the family of first values having some partner passing this test. This is a condition on all representatives at the chosen tuples and images.
- **Combining answers.** Allow constant families, finite unions, and taking limits section by section. At a cut in a free interval multiply the two answers. At a cut in an interval of bound $k$ take the union of their products over nonnegative bounds $i,j$ on its parts with $i+j\le k$. Leave uncut bounds unchanged. Compute the resulting family with the bounds still variable. Also test a literal letter against a pattern as a function of the bounds, giving its singleton tuple or the empty set. Use the fixed descriptions produced by the operations throughout. Only fixed sets need paths and emptiness.
- **Ends of a patterned insertion.** One may require $\mu$ to recognize the zero-cost test of each bounded end. Alternatively, for any end lacking this test, allow the first set $X$ in that insertion alone to be restricted by the preceding single-interval calculation at bound zero, with a supplied fixed partner set and image. Both inputs to that calculation must be realizable at their prescribed images. Apply the filters successively when necessary. Both guarantees use the restricted $X$. These tests may be given as part of that one call. No general conversion of a section at specified bounds into a fixed description is assumed.

Repeated cuts use the binary rule successively. Ordinary answers use fixed descriptions. The unrestricted free interval is simply an ordinary comparison. Regularity for each individual budget would not supply these uniform algorithms.

**Theorem 2 (one step with a condition on one upper word).** With the preceding data and algorithms, including (2), (3) and the fixed partitions, the conclusions of Theorem 1 hold with the extended programs at every order, including in the supplied closed-product operation. Require uniformity for all $\mu$ allowed by the chosen convention on zero-cost tests. No extra shared matching algorithm is required. In the basic case take $T_{s,t}(e)$ to consist of the free interval alone. The implications follow from invariance under $\le_P$, and selection returns the original closed set.

## Exact records inside the proof

The public convention is always “at least this record”. During the finite saturation argument we need to know which record was actually multiplied. We spell out the conversion.

Allow internal required systems $B$ without weakening, still with closed rows and the unit. Denote the closed products with record product **equal** to $t$ by $[B]_{\rm ex,t}$, or $([B]_{\rm ex})_t$. Keep the permitted system $U$ weakened and closed under products. For the exact convention the first word is required in $B_t$ and a comparison target requested at $r$ may lie in any required row of record at least $r$. Write

$$
 (\downarrow B)_t=\bigcup_{p\ge t}B_p .
$$

Cuts and products, when present, pass to these finite unions by transitivity and monotonicity. We have

$$
 \downarrow([B]_{\rm ex})=[\downarrow B].
$$

Each product with weakened factors lifts to a product of stronger records. Along a convergent sequence we may fix the resulting final record on a subsequence since it has finitely many possibilities. Conversely use the original factors. This includes the empty product.

An exact program gives a public one on $\downarrow B$ by union over source records $p\ge t$. The permitted outputs stay in $U_t$ by weakening. A public program on $\downarrow B$ within $U$ gives the exact bounds for $B$ within $U$ since $B_t\subseteq(\downarrow B)_t$. Translate target programs recursively at their strictly earlier orders. An exact target becomes its weakening and a public target viewed as exact already includes all stronger rows. This works at each section of a family. Thus a supplied public operation gives the exact operation by weakening the input and retaining the exact lower bound on output. Conversely apply the exact operation to an already weakened input and take the union over stronger output records. All operations can therefore be proved at the exact convention. In particular we never use a rank inequality for an arbitrarily weakened output.

**Cuts and closure.** If a system admitting cuts is closed under products, its rowwise closure still admits cuts, even if its original rows were not closed. For $xy$ in the closure of row $t$, approximate $x,y$ by their neighbourhoods given by the first $n$ finite morphisms. The concatenation of these regular neighbourhoods contains $xy$ in its limits. Choose a word of the original row in this test, factor it in the two limiting neighbourhoods and cut its record. On a subsequence fix both records. The factors converge to $x,y$. This proves the assertion. If $B$ itself admits cuts, its finite products admit cuts by common refinement with the specified cut, cutting one factor and retaining the others. At the empty product a factorization of $\varepsilon$ has both factors $\varepsilon$. Consequently $[B]_{\rm ex}$ admits cuts. It is closed under products by simultaneous approximation.

## Semantic saturation

Fix $j\ge1$. Recall that $V_1=P$, that $V_j=\operatorname{Bool}(P_{j-1})$ for $j>1$, and that $P_j=\operatorname{Pol}(V_j)$. We first work with actual profinite words and exact records. The question is which comparisons can appear at a limit of products of unbounded length. The following construction accounts for all of them while preserving the tests in $V_j$.

### Attaching the ordinary comparisons

Let $B$ be a system of closed exact rows on a finite ordered monoid $L$, containing the unit pair and admitting cuts. Fix finitely many level-$j$ targets $R_a$ on finite ordered monoids $L_a$. Each contains its unit pair, has closed rows, admits cuts and is closed under products. All use the same finite observation $\widehat\mu$ as above. In this section a pair $(x,l)\in B$ means $x\in B_l$. Products of pairs multiply both entries in order.

For $X\subseteq L_a$ write $\downarrow X=\{p:\exists q\in X,\ p\le q\}$ and abbreviate $\downarrow\{r\}$ to $\downarrow r$. A set $F=\downarrow F$ is a downset. Downsets, including the empty one, form a finite ordered monoid under inclusion and the product

$$
 FG=\downarrow\{fg:f\in F,\ g\in G\}.
$$

Indeed weakening either factor only weakens its product, so intermediate downward closures do not affect the final downward closure. The unit is $\downarrow 1$.

Put

$$
 D_a(x)=\downarrow\{r:\exists y\in(R_a)_r,\ x\le_j y\},
 \qquad D(x)=(D_a(x))_a.
$$

At a prescribed $r$ the condition $r\in D_a(x)$ is closed. In a convergent sequence of witnesses fix a dominating target record on a subsequence and take a limit of its upper words. Closedness of the target row and of comparison gives the desired witness. Also

$$
                       D(xy)=D(x)D(y).
$$

For one inclusion concatenate upper witnesses and use target products. For the other, transfer the cut $xy$ to the particular upper witness, then cut its required target row. The two resulting records have product at least the original one.

Write $A(B)$ for the system consisting of

$$
              (x,(l,F)),\qquad (x,l)\in B,\qquad F\subseteq D(x),
$$

where $F$ is a tuple of downsets and inclusion is componentwise. Its record monoid $N$ is the product of $L$ with the downset monoids, ordered and multiplied componentwise. The recorded $\widehat\mu$-image comes from $l$. This system has closed rows, contains the unit pair and admits cuts. Indeed after cutting the old row, attach the full tuples on the two factors. Their product dominates the tuple to be cut. If the old system is closed under products, so is its decoration. For this last assertion on the permitted side, concatenation of upper witnesses suffices even when permitted targets do not admit cuts.

### The insertion rule and its bound

Start with $Q_0=[A(B)]_{\rm ex}$. At round $n$ take a pair $(H,t)\in Q_n$ with

$$
 H^2=H,\qquad t=(l,F),\qquad t^2=t .
$$

Choose $a,r$ and $Z\in(R_a)_r$ such that

$$
 \begin{cases}
 H\le_P Z & (j=1),\\
 H\equiv_{P_{j-1}} Z & (j>1).
 \end{cases}
$$

Here $\equiv$ means comparison in both directions. Add $(H,g)$ where $g$ has all the entries of $t$ except that

$$
                  F_a\ \text{is replaced by}\ F_a\cup F_a(\downarrow r)F_a .
$$

Let $F_{\rm new}$ be the set of pairs added from $Q_n$ by this rule, before forming products. Define

$$
           Q_{n+1}=[\,Q_n\cup Q_n F_{\rm new} Q_n\,]_{\rm ex}.
$$

The two outside factors ensure cuts of the generators. They do not change the closed product, since $Q_n$ contains the unit pair and is closed under products.

**Semantic saturation lemma.** Put $b=\max_{t\in N}(|N|-|NtN|)$. Every $Q_n$ admits cuts and is contained in $A([B]_{\rm ex})$. The sequence is constant from round $b$ onwards. For every $(x,l)\in[B]_{\rm ex}$ there is a pair

$$
 (x',(l,F))\in Q_b,\qquad D(x)\subseteq F,\qquad x'\equiv_{V_j}x .
$$

In particular $\pi(x')=\pi(x)$ when each coordinate fibre belongs to $\operatorname{Bool}(P)$. At $j=1$ this follows from agreement on $P$, which implies agreement on its Boolean closure. At higher levels $\operatorname{Bool}(P)\subseteq V_j$. Any comparison at a strictly lower level thus remains true with the very same upper witness, including a condition imposed on that witness. The conclusion does not require $x'=x$.

**Soundness and cuts.** Both premises on $H,Z$ give $H\le_{V_j} Z$. Thus $H=HHH\le_{V_j}HZH$ and the insertion lemma gives $H\le_j HZH$. For $f,f'\in F_a$ substitute their upper witnesses for the two outside copies. Their product with $Z$ has a target record at least $frf'$. This proves soundness of the addition. Since $A([B]_{\rm ex})$ is closed under products and limits, induction gives the asserted containment.

The set $F_{\rm new}$ is compact. For fixed $t,a,r$ its words are projections of closed conditions on $H,Z$ in a compact product, and there are finitely many choices. All generator rows in the display defining $Q_{n+1}$ are therefore closed. The identity $F^2=F$ gives $tg=gt=g$ by the displayed rule. To cut $H$ at its new record, refine the cut with $H=HH$. If the cut lies in the first copy, cut that copy in $Q_n$ at its old record $t$, keeping the second copy at $g$. The resulting record product dominates $tg=g$. A cut in the other copy uses $gt=g$. At their boundary one may take either convention. With the two old outside factors in place the resulting pieces belong to $Q_n$ or $Q_n F_{\rm new} Q_n$, since products of old pairs are old. Cuts in an outside factor work by the same product closure. This proves the cut property of the generators. It passes to finite products by refining with the factor boundaries, and to their closure by approximating a prescribed cut in shrinking recognizable neighbourhoods of its two factors. More explicitly, the product of two such neighbourhoods is the closure of the concatenation of their regular languages, by compactness and simultaneous approximation. It is open as well as closed. Thus an approximating product can be chosen in it at the same exact record. Cut that product and fix both resulting records on a subsequence. The factor limits realize the desired cut. This also applies to $Q_0$.

**Stabilization on actual words.** Write $\delta(t)=|N|-|NtN|$. A product has rank $\delta$ at least that of each factor, since its two-sided ideal is contained in each factor's ideal. A strict addition $g>t$ has strictly larger rank. Indeed $tg=gt=g$ gives $NgN\subseteq NtN$. If $t=agb$ for some $a,b\in N$, then

$$
 |tN|\le |gN|,\qquad gN\subseteq tN,
$$

so $gN=tN$. Left multiplication by $g$ maps $tN$ onto itself since $gt=g$. It increases every point weakly, because $g\ge t=t^2$. Such a permutation of a finite partially ordered set fixes every point, by following its cycles. This contradicts $gt=g>t$.

Induct on $n$ to show that $(x,t)\in Q_n$ implies $(x,t)\in Q_{\delta(t)}$. The initial assertion follows from monotonicity of the rounds. Approximate a pair in $Q_{n+1}$ by products of old and newly added pairs with exact product record $t$. Every factor has rank at most $\delta(t)$. The old factors satisfy the induction hypothesis. For a strict new factor $(H,g)$ from $(H,u)$, its premise with the same word already holds at round $\delta(u)$, and the same middle is available there. Thus $(H,g)$ occurs by round $\delta(u)+1\le\delta(g)$. An unchanged addition is old. Products and limits in $Q_{\delta(t)}$ finish the induction. This is where exact internal products matter. A weakened output record need not have rank at least that of every factor.

Consequently $Q_b$ contains every round. Write $\mathcal S=Q_b$. It is the least closed submonoid containing $A(B)$ and closed under the insertion rule, by induction on the rounds. This proves stabilization without an equality test on programs or on compact sets.

### Approximating the saturated rows by finite observations

It remains to prove coverage. First fix a finite list of tests in $V_j$. We describe a finite morphism $\rho$ recording those tests. We use the same notation for finite morphisms and their extensions in this part of the proof.

At $j=1$ include all two-sided quotients of the listed languages by finite words. This is a finite list since each regular language has a finite recognizing morphism. The truth vectors on this list form a monoid under concatenation of representatives, ordered by inclusion of the true entries. Indeed the list is stable under further quotients, so equality is a congruence and inclusion is preserved in every context. All tests belong to $P$. At $j>1$ perform the same construction in $V_j$ with equality as order. The fibres then belong to $V_j$ by Boolean closure. At either level we may refine by further finite lists, retaining every previous entry. Projection to a coarser observation preserves multiplication and order. For every resulting observation $\eta$ we have

$$
                 w\le_j Y\quad\Longrightarrow\quad
                 \eta(w)\preceq\eta(Y).
$$

At level one this is preservation of each listed test. At higher levels it follows from $V_j\subseteq P_j$ and closure of $V_j$ under complement.

**Finite approximation lemma.** There exists such a refinement $\eta$ of $\rho$ and a submonoid $\mathcal E\subseteq\operatorname{im}(\eta)\times N$ with the following properties.

1. If $(h,t)\in \mathcal S$, then $(\eta(h),t)\in \mathcal E$.
2. If $(p,t)\in \mathcal E$, there is an actual $(h,t)\in \mathcal S$ whose $\rho$-image is the projection of $p$ to $\rho$.
3. If $(p,t)\in \mathcal E$ is idempotent, $Y\in(R_a)_r$ and $p\preceq\eta(Y)$, then $(p,g)\in \mathcal E$ for the enlargement of $t$ at $a,r$ above.

The third property need not hold for the image of $\mathcal S$ under a preassigned finite observation. Equality at that observation alone need not supply an actual comparison. We therefore use different precisions for different ranks.

**Proof.** Choose observations $\theta_d$ for $d=b,b-1,\ldots,0$. Each refines $\rho$ and all those already chosen. For a record $t$ of rank $d$, its allowed set $\mathcal U_t$ is the union of the $\theta_d$-cells meeting $\mathcal S_t=\{h:(h,t)\in \mathcal S\}$. At rank $d$ consider every idempotent $t$ of that rank and every strict enlargement $t\mapsto g$ at $a,r$. The cells defining $\mathcal U_g$ have already been fixed. For each $\theta_{\delta(g)}$-cell $C$ disjoint from $\mathcal S_g$, consider the compact product

$$
       \{H\in \mathcal S_t\cap C:H^2=H\}\ \times\ (R_a)_r .
$$

No pair there satisfies the insertion premise, since it would put its first word in $\mathcal S_g\cap C$. At level one each pair therefore fails a $P$-test true at $H$ and false at the middle. At higher levels the two words differ on some $P_{j-1}$-test, hence on a $V_j$-test. These failures give open rectangles covering the compact product. Take a finite subcover, using no tests for an empty product. Refine by all the resulting tests over the finitely many cells and strict enlargements of this rank. This defines $\theta_d$.

Take $\eta=\theta_0$. Put $(p,t)\in \mathcal E$ when the projection of $p$ to $\theta_{\delta(t)}$ is a cell meeting $\mathcal S_t$. Properties 1 and 2 follow immediately. The unit belongs to $\mathcal E$. For two allowed pairs choose representatives in their respective rows of $\mathcal S$ at the precisions specified by their records. The observation for the product record is coarser than or equal to both. Thus the product of the representatives lies in the required cell and in the product row of $\mathcal S$. This proves product closure.

For property 3 let $d=\delta(t)$ and take $h\in \mathcal S_t$ matching $p$ at $\theta_d$. Then $H=h^\omega$ is in $\mathcal S_t$ since $t^2=t$, and remains in the same cell since $p^2=p$. The claim is immediate for an unchanged enlargement. For a strict one, if $(p,g)$ were disallowed then $H$ would be in one of the failed cells $C$ considered above. The pair $H,Y$ would fail a test selected at rank $d$, contrary to $p\preceq\eta(Y)$ and the agreement of $H,p$ at $\theta_d$. This proves the lemma. These observations are only existence witnesses in the proof.

### Bounded factorizations and limits of products

We use **Simon's factorization forest theorem** in the following form. For a morphism from the nonempty words on a finite alphabet to a finite monoid $T$, every nonempty word has an ordered factorization tree of height at most $3|T|$. The leaves are the letters in order and have height zero. Each internal node concatenates at least two nonempty consecutive factors. If it has at least three children, their images all equal one idempotent of $T$. Height counts edges on a longest root-to-leaf path. See Manfred Kufleitner, [*A Proof of the Factorization Forest Theorem*, Section 2](https://d-nb.info/1037111346/34).

We also need a bounded way to retain parts of a list of records in $N$. Let $m=2^{3|N|}+1$. Every list of $m$ records has a nonempty interval of idempotent product. Apply the theorem to the product morphism on the alphabet $N$. A binary tree of that height would have fewer than $m$ leaves, so a node has at least three children and any one of them gives such an interval.

In any list with at least $m$ records find such a block in its first $m$ positions, with product $t$. Retain the prefix up to and including this block. If a disjoint later block of length at most $m$ and product $t$ exists, retain one ending as far right as possible and call the intervening list a gap. Continue after the second block, or after the first if there was no second block. The remaining suffix no longer has a block of length at most $m$ with product $t$. Thus there are at most $|N|$ rounds. Retain the remaining suffix of length less than $m$. At most $2m|N|+m$ entries are retained. Each omitted nonempty gap has its own two disjoint retained blocks of the same idempotent product. An empty gap calls for no omission.

Fix the relation $\mathcal E$ above. Use as a finite alphabet the possible images

$$
                      (l,\eta(x)),\qquad (x,l)\in B,
$$

and the product morphism into $T=L\times\operatorname{im}(\eta)$. A product of generators has a factorization tree on this alphabet, which also specifies how to group the original generators. For each height bound $h$ and image $(l,p)$, let $K_h(l,p)$ be the closure of the words of nonempty products with that image admitting a tree of height at most $h$. We prove by induction on $h$ that

$$
 x\in K_h(l,p)\quad\Longrightarrow\quad
 \exists F\ \bigl((p,(l,F))\in \mathcal E\ \text{ and }\ D(x)\subseteq F\bigr).
$$

For a leaf the limit belongs to $B_l$ by closedness, so the full tuple can be attached and property 1 applies. For the induction step take products converging to $x$ and trees witnessing the bound. Pass to a subsequence of leaves, binary roots, or roots with at least three children. Treat leaves as before. For binary roots fix both child images and take convergent subsequences of both child words. The limits are in the corresponding sets at height $h-1$. Multiply the two allowed records given by induction and use $D(uv)=D(u)D(v)$.

In the remaining case all children have one common idempotent image, necessarily the root image $(l,p)$. Their words belong to the compact set $K=K_{h-1}(l,p)$. For each allowed record $t=(l,F)$ with $(p,t)\in \mathcal E$, the set

$$
                     \{u\in K:D(u)\subseteq F\}
$$

is relatively open. It excludes finitely many closed conditions $r\in D_a(u)$. These open sets cover $K$ by induction. Partition $K$ into finitely many relatively clopen pieces, each contained in one of these open sets. Indeed choose a basic clopen neighbourhood inside a suitable open set at each point, take a finite subcover and refine it by all membership patterns. Assign each piece one such allowed record. In particular, whenever child words carrying the same assigned record converge, that record still bounds the tuple of their limit, since the union of its pieces is closed.

Apply the bounded list construction to the assigned child records at each root. Along a subsequence fix the number and order of the retained positions and gap blocks, the retained records, and which gaps have at least one child. This means fixing the arrangement after each nonempty gap is replaced by one placeholder. The actual lengths of gaps need not be bounded. Take simultaneous limits of each retained child word and of the **whole product** in each nonempty gap. Concatenating this bounded list of limits gives exactly $x$ by continuity. Every nonempty gap limit $w$ has image $\eta(w)=p$ because every child has image $p=p^2$.

Consider a nonempty gap with limiting flanks $u,v$, the products of the retained words in its two bounding blocks. Both blocks have assigned product $t=(l,F)$ with $t^2=t$ and $(p,t)\in \mathcal E$. By the partition property and multiplication, $D(u),D(v)\subseteq F$. For every $a$ and every exact record $r$ with a witness $Y\in(R_a)_r$ above $w$ at level $j$, we have $p\preceq\eta(Y)$. Property 3 therefore allows at $p$ the enlargement of $t$ by $F_a(\downarrow r)F_a$. There are only finitely many such choices of $a,r$. Multiply their enlarged records, using $t$ if there are none. The resulting record is allowed at $p$ and dominates every individual enlargement. Indeed each factor dominates $t$, and replacing all the other factors by $t$ leaves that enlargement unchanged by $tg=gt=g$. Its old component is still $l=l^2$. Its tuple contains

$$
                 F D(w) F\ \supseteq\ D(u)D(w)D(v)=D(uwv).
$$

Here the products and inclusion of tuples are componentwise. Empty gaps are handled by ordinary multiplication of the retained words. In particular no value $p$ is attributed to an empty product. Multiplying the records of all the treated stretches and remaining retained children gives the induction assertion for $x$.

Every nonempty product has the uniform height bound from the theorem. The empty product may be represented by the unit generator. Hence for any $(x,l)\in[B]_{\rm ex}$ the induction applies at $(l,\eta(x))$, since a convergent sequence giving that exact row eventually has the same finite image as $x$. Property 2 gives a word in $\mathcal S$ with the same old record $l$, a tuple containing $D(x)$ and agreement with $x$ on the initially chosen finite list of $V_j$-tests.

Finally exhaust $V_j$ by increasing finite lists, possible since regular languages are countable. Take a convergent subsequence of the resulting words and fix their decorated record on a further subsequence. Closedness of $\mathcal S$ and eventual agreement on each test give the asserted pair $(x',(l,F))$. This proves the semantic saturation lemma.

## From rows to programs

We now prove the two theorems. We work in the exact convention internally. Every intermediate program has a specified required system and a permitted one. In a saturation at level $j$, use throughout the permitted system $A(U)$ formed with **permitted** targets. It is weakened, closed under products and closed under limits. Indeed, the extra downsets only ask for upper witnesses. Products concatenate their witnesses, weaker records drop requirements, and limits use simultaneous subsequences. No cuts of permitted targets are used.

### Initial operation and finite products

At order zero write $X_l$ for the input answer at $l$, so $\pi(B_l)\subseteq X_l\subseteq\pi(U_l)$. Use the graph on $L$ with edges $p\to pl$ carrying $X_l$, initial vertex $1_L$ and final vertex $t$ in the exact convention, or all vertices at least $t$ in the public one. An accepting path reads a product of records giving the requested output, including the empty product where appropriate. Actual required products project to path products, and their limits are included. Conversely realize every edge choice by a word of the associated permitted row. Their product is in $U_t$. For a convergent sequence of path products take a convergent subsequence of these product words. Its limit is in $U_t$ and has the returned tuple. This proves the initial operation.

**Why graph products alone do not settle comparisons.** For $A=\{a,b\}$ and the trivial base, let $x=(ab)^\omega$. Both $x$ and $xax$ pass every subsequence test, so they agree on $\operatorname{Bool}(P)$. Insertion gives $x\le_2 xax$. The second word contains the factor $aa$ and the first does not, as seen on their approximating powers. Choose $\mu$ recognizing $A^*aaA^*$. No finite comparison gives these two images. Indeed $\operatorname{Bool}(P)$ isolates a finite word by requiring it as a subsequence and forbidding every subsequence one letter longer. Finite comparisons at level two have identical sides, as do their limits. The new comparison arises at a limit of products of unbounded length.

**Finite combinations.** To describe a finite union of required rows within the same permitted system take the union of the answers. For a product of a fixed positive number of systems within a common permitted system, enumerate the exact products of source records giving the requested source record. For each comparison enumerate products of target records dominating its demand. On each piece ask jointly for all of its resulting comparisons, multiply the answers in order and take the finite union. For coverage transfer the given cuts to each actual upper word and cut its required target record. For soundness concatenate the permitted first words and the respective permitted upper words. Products and weakening give all the requested records. For a target used with no comparisons the union of its empty-list answers over records at least $r$ likewise gives the two bounds for an upper row at least $r$.

For a distinguished comparison distribute the displayed occurrences in their order across the upper pieces. Each piece gets one contiguous fragment, possibly one interval. By common refinement with the transferred cuts, these occurrences are those of the **same** upper word. A cut inside a bounded interval of bound $k$ distributes it into two bounds of sum at most $k$. To see this for profinite words, approximate the two factors simultaneously. Their products eventually satisfy the interval test. Fix both actual costs on a subsequence, possible since each is at most $k$. Conversely bounds adding to at most $k$ suffice by approximating within them. A free interval needs no cost calculation. The assumed family products and unions implement precisely these distributions. The number of displayed occurrences, rather than any numerical bound, determines the finite enumeration. Closing answers section by section preserves soundness by closedness of rows, regular tests at fixed bounds and comparisons.

These arguments also apply to an individual term describing a new pair at a specified record, before it has been joined with the old rows. Such a term need not contain a unit or admit cuts. Only the padded union to which a closed-product operation is applied must satisfy the full input hypotheses.

### Attaching more comparisons at one witness

The semantic construction of $A(B)$ also works for a list of ordinary comparisons at different indices. In each component use the indicated comparison to define $D_a$. The proof of $D_a(xy)=D_a(x)D_a(y)$ is unchanged, since transfer holds at every $P_i$. For a program on the decorated rows at $(l,F)$ append to the incoming list all the demands $r\in F_a$ with their respective target programs and indices, and evaluate at $l$. Both bounds are exactly the claimed ones on the decorated systems. When there are no attachments the empty tuple has its unique product. The order of a program can always be lowered by accepting only shorter ranges of **new** indices. Attachments already in the record are evaluated by the original program.

A useful consequence is the following way to retain comparisons through powers. At an actual idempotent source the full tuple $D(H)$ is idempotent by multiplicativity. Thus when a calculation needs to preserve an ordinary list through powering, enumerate idempotent tuples of downsets containing its demanded records and ask for all their members simultaneously. In the required case a full tuple works. In the permitted case an answer in an idempotent decorated record keeps that record through all positive powers and through their limits, by closed products. This uses only inclusion of the requested downsets in the available ones. It does not require that the full available tuple itself remain unchanged at a limit.

### A single interval and a middle in blocks

In the extension, for a distinguished comparison with no displayed letter, a free interval is an ordinary request. For a bounded interval ask the ordinary source calculation for the other requests at the same row. Independently obtain the empty-list target answers at the required or stronger records. Apply the one-interval algorithm with the two prescribed $\gamma$-images. All input values have representatives there by the permitted guarantees. Required witnesses pass the test. Every returned first value has an ordinary permitted witness, and the test at the chosen tuples and images works for that very witness and a permitted target representative. This gives the family for the extra comparison. It applies also to an ordinary calculation for a single addition.

For a middle subject to a pattern with displayed letters and target demand $r$, enumerate block records $r_1,\ldots,r_m$ with product at least $r$, using the fixed partition for that shape. Supply the empty-list answers at these records as the sets $Y_i$ and their recorded $\mu$-images as the $m_i$ in the block operation. Every tuple is realized at its indicated image. A required middle can be factored at the block boundaries by the product property of limits and its record cut accordingly. Conversely choose representatives from the permitted rows at the partner values. The universal guarantee makes these particular representatives fit their blocks and insert safely. Their product has a permitted record at least $r$. Take the union over the finite choices. If a specific exact middle record is available as input, it is one of the allowed records dominating its own demand.

### Literal programs

We prove here that the generators needed to obtain all word fibres have programs at **every** order. This will also be used during the second step, before the higher-order operation is available.

Take $L=M$ ordered by equality, with each of $\varepsilon$ and the letters in its own $\mu$-image row and all other required rows empty. Distinct literals have distinct images. Use all word fibres as permitted rows. The required system admits cuts because any factorization of a single letter has only that letter and empty factors. At a fixed literal every successful comparison uses the identical first word. We can test ordinary requests for nonemptiness independently, returning the empty answer if any fails. At most one remaining answer is a family in bounds. Use it, or the singleton tuple of the literal if none remains. An empty generator row always gives the empty answer. Here are the individual calculations.

- At level one from $\varepsilon$, for an unrestricted target use $\mathsf{Match}_{1_S,t}(\{1_Q\},Y)$, where $Y$ is its empty-list answer over records at least the requested one and $t$ its $\gamma$-image. This suffices since $\varepsilon w\varepsilon=w$. For a bounded interval use the interval calculation. For a pattern with displayed letters use the block calculation at the same first singleton. The empty word costs zero at both ends. If auxiliary end filters are used, $\varepsilon$ itself at the identity is a zero-cost partner. The two matching guarantees give coverage and soundness, including for an upper of $\varepsilon$ that contains displayed letters.
- At level one from a letter $a$, the upper words are precisely $uav$ with $\varepsilon\le_P u,v$. Indeed intersect the first $n$ tests of $P$ true at $\varepsilon$ into $J_n$, using $A^*$ for an empty intersection. Since $J_naJ_n\in P$ contains $a$, each upper factors in its limits. Taking convergent subsequences of both sides gives the asserted inequalities. Conversely use multiplication. Enumerate three target records with product dominating the demand. Check that the central one has image $\mu(a)$ and a nonempty fixed empty-list answer, which forces an actual permitted representative equal to $a$. Use the two empty-word calculations on the sides. For a distinguished comparison refine the pattern across $u,a,v$, testing the central letter at its fragment by the assumed letter test. The two outside fragments may also have displayed occurrences. Multiply answers with the prescribed split of bounds. The product of the three first tuples is $\pi(a)$. Required cuts and permitted products prove both bounds.
- At indices at least two the only upper of the literal is itself, by the singleton tests in $\operatorname{Bool}(P)$ given by subsequences of lengths one and two. Check the target image and nonemptiness of its fixed empty-list answer. The prescribed image isolates the literal. There is no distinguished comparison at these indices.

This uses only calls to supplied target programs on empty lists and the stated base operations. At order zero just return the literal tuples. Taking the closed products of these generators once the corresponding operation is available gives exact full image rows, since finite words are dense in each profinite fibre. In particular the order-one operation alone suffices to supply an order-one program on all words.

## Computing the first step

Suppose first that the list at order one is ordinary. Apply the semantic saturation lemma with $j=1$ and the requested targets. The empty list can use order zero directly. Construct an order-zero program for $A(B)$ within $A(U)$ by appending its requests to the input program. Form $Q_0$ by the given order-zero operation.

For an addition from an idempotent record $t=(l,F)$ of $Q_n$ at target $a$ and exact record $r$, take the old answer $X$ at $t$ and the empty-list answer $Y$ of $R_a$ at $r$. Use $\mathsf{Match}_{s,c}(X,Y)$ for their respective $\gamma$-images $s,c$. Here $s^2=s$ since $t^2=t$. Put the answer at the enlarged record $g$. Every required addition $H\le_P Z$ passes by the first guarantee. Conversely a returned $e$ has an old permitted witness $h$ at $t$. Power it to $H=h^\omega$. This keeps the record, the finite image and the value $e$ by idempotence. Choose the prescribed partner in $Y$ and a permitted word $z$ there. The second guarantee gives $H\le_P HzH$. Substitute upper words of $H$ at each $f,f'\in F_a$ for the outside copies. Their product with $z$ is at a permitted record at least $frf'$. Thus $H$ bears $g$, including all the old demands. Here independent choices work because the insertion premise needed for soundness is provided by matching itself.

Use the finite product and union rules for the old rows and the padded additions, then the order-zero operation on the resulting generators. The semantic lemma gives their cuts and a bound $b$ on the number of rounds. At $Q_b$ take the union of the answers at the original exact source record with each attached set containing the demanded record. Coverage follows from the lemma, including preservation of $\pi$ even for Boolean fibres. Soundness follows from the common permitted system. This proves the ordinary order-one calculation without any operation on patterned families of unbounded products.

### One distinguished comparison at the first step

We now prove the extension at order one. Fix an input program on $B$ within $U$ and seek answers on $[B]_{\rm ex}$ within $U$. Induct on the number $d$ of displayed occurrences on the distinguished upper. The case $d=0$ was proved by the single-interval calculation using the ordinary result. For $d>0$ enumerate products of between one and $2d+1$ pieces by the finite product rule. Distribute source records, target records, occurrences and bounds. Each piece uses one of the following calculations.

1. A piece with no displayed occurrence uses the $d=0$ calculation on the whole closed product.
2. A piece with displayed occurrences may use the supplied program on a single generator of $B$.
3. A piece with strictly between zero and $d$ displayed occurrences may use the induction hypothesis on the whole closed product.
4. A piece with all $d$ occurrences may use the special insertion proved next.

The finite-product rule concatenates the permitted witnesses. For coverage we must show that these pieces suffice even when a new upper word first becomes possible in a limit.

### The special insertion

The required situation for this piece is an idempotent $H$ at an idempotent source record $l$ of $[B]_{\rm ex}$ with actual upper words $U_0,Z',V_0$ under $\le_P$ in distinguished target rows at $f_L,r,f_R$ whose product dominates the demand. The word $Z'$ fits the fragment, the outside upper words cost zero at their respective ends, and $H$ meets the piece's ordinary requests. At a free end there is no condition. We explain both the calculation and why the required $H$ costs zero at the bounded ends as well.

Write $\operatorname{alph}(w)$ for the letters occurring in $w$, as detected by $A^*aA^*\in P$. This is a finite continuous observation, whether or not $\mu$ records it. Any letter of an idempotent word $H$ occurs at least $n$ times as a subsequence for every $n$, by $H=H^n$ and simultaneous approximation. Every upper of $H$ under $\le_P$ passes those same tests. Thus if any such upper fits a bounded interval, no letter of $H$ has positive or infinite cost there. A word all of whose occurring letters cost zero belongs to the zero-cost language, by approximation with the same set of letters.

Enumerate $l,f_L,r,f_R$ as above. In the ordinary closed-product call at $l$, ask for an idempotent tuple of downsets containing the piece's ordinary requests, by listing all members as explained earlier. For each free or recognized bounded end include the corresponding outside record in an idempotent downset of further requests on the distinguished target **without** the pattern, using a single downset for both when applicable. At a recognized bounded end require its row image to give cost zero. At an unrecognized bounded end use instead the permitted zero-budget filter on the first set of the block insertion, with the empty-list target answer at the chosen outside record and the prescribed image. Both sets supplied to that filter are realizable at their images. Use it twice if necessary.

Use this first set and the block calculation at $r$ for the middle, with the fragment's bounds still variable. An actual required insertion passes since the full supported downsets at $H$ are idempotent, the end tests hold and $H\le_P Z'$. For a returned $e$, power the permitted ordinary witness to an idempotent of the same value and record. Every attached demand survives this power. Each unrecognized end test supplies an upper word of cost zero at the desired permitted record, since the test depends only on the two tuples and $\gamma$-images, unchanged on the first side by powering. Thus the two outside upper words are available at this very idempotent. The permitted middle from the block computation inserts safely. Substitute the outside uppers. They add no cost at bounded ends, so the concatenation satisfies the pattern and its permitted target demand. This proves soundness of the special insertion.

### Why the bounded list covers every required answer

Fix the numerical bounds **only for this proof**. Refine the distinguished target records by a finite morphism recognizing every contiguous fragment at all choices of smaller or equal bounds. Use the product of their finitely many recognizing morphisms. A refined row $(r,c)$ contains the old row at $r$ intersected with the fibre at $c$. Use equality order on the extra coordinate. Cuts, products and the unit are preserved because the extra images multiply. Membership in each such fragment is determined by the extra image. Apply semantic saturation to the ordinary targets and this refined distinguished target, all without pattern restrictions. This uses no program for refined records and no algorithm depending on the numerical bounds.

We prove an assertion about words at decorated records in the construction, starting with $A(B)$ and including products, limits and additions. For a **listed** record in the distinguished downset whose extra image satisfies a fragment with all $d$ displayed occurrences at the remaining bounds, the actual source word factors into at most $2d+1$ pieces of the four kinds. For the semantic version of these kinds use actual required words, with kind 4 as specified above. The source records multiply exactly to its old record. The original target records of the pieces have product dominating the original component of the listed record. Their upper words meet the assigned fragments with the appropriate budget splits. We are free to distribute all ordinary requests afterwards, by multiplicativity of their full supported sets on this actual source. We never assume a listed downset is the full supported set.

A piece without occurrences may always use an actual source in $[B]_{\rm ex}$ with the indicated interval upper. Adjacent pieces without occurrences in the same interval combine into one such piece by concatenation of the actual words and multiplication of the records. After merging, there are at most $d$ pieces with occurrences and $d+1$ without. The assertion passes to limits. At fixed budgets there are finitely many choices of records, distributions and bounds. Take convergent subsequences of all the witnesses in the bounded list. Row membership, comparisons, prescribed regular tests, products and idempotence are closed conditions. At kind 4 keep the actual outside and middle words in this argument, without imposing equality to a full support set at the limit.

At a generator use kind 2. At a product choose contributing listed records whose product dominates the indicated record, and upper witnesses for those records. Their extra images multiply to the indicated image because that coordinate has equality order. The product of the witnesses therefore has a factorization in the fragment. Refine with the product cuts. If multiple factors carry occurrences, each such factor has fewer than $d$ and may use kind 3, using containment in $A([B]_{\rm ex})$. If just one factor has them all, use its previous decomposition at the resulting smaller or equal endpoint bounds. The extra image of that listed factor still recognizes its assigned fragment. Treat the other factors as kind 1 and merge as above. Empty products can instead use the unit generator.

An unchanged listed record at an addition keeps its decomposition, including when the ordinary requests grow. A new distinguished entry is dominated by a product of two old listed records with the chosen middle record between, including its refined coordinate. Take upper witnesses $U_1,V_1$ for the two old entries and the actual chosen middle $Z$. Then

$$
 H\le_P U_1,\quad H\le_P Z,\quad H\le_P V_1,\qquad H=HHH,\quad l=l^3 .
$$

The product $U_1 Z V_1$ has the specified pattern by its refined image. Split the occurrences over these words. If several factors carry them, use kind 3 on each positive piece. If they all lie in one old outside word, use its previous decomposition. Here the middle, when needed as a separate piece, has source $H$ in $[B]_{\rm ex,l}$ and is itself an upper of $H$.

It remains that all displayed occurrences lie in $Z$. Suppose the left interval is bounded by $k$. Then $U_1$ fits that interval. Transfer $H=H^{k+3}$ to this same $U_1$. Its $k+3$ upper factors have total cost at most $k$, so one of the $k+1$ interior factors has cost zero. Group the nonempty lists before and after it to obtain

$$
 U_1=U_- U_0 U_+,\qquad H\le_P U_-,U_0,U_+,
$$

where the three inequalities use idempotence and multiplication. Do the same on a bounded right end to obtain $V_1=V_-V_0V_+$. At a free end keep the original entire outside word as the central factor and omit its other two factors. No comparison with an omitted factor is needed. Use

$$
 Z'=U_+ Z V_-
$$

with missing factors omitted. It is above $H$ by multiplicativity. The central upper $U_0 Z' V_0$ uses kind 4, with $Z'$ satisfying the fragment for the budgets remaining after the separate pieces $U_-,V_+$. Those separate pieces, when present, have no occurrences and use kind 1. Cut the original target records and multiply the records of the regrouped factors. Their product still dominates the old target demand. The source consists of one to three copies of $H$ at $l$, whose product is again $H$ at $l$. Zero-cost central outside factors leave the middle's budgets unchanged. Merge adjacent zero-occurrence pieces. The $k+3$ cuts occur only in this existence proof, never in the symbolic algorithm.

Finally take any required answer with its given patterned upper. Its refined record is supported. The semantic lemma gives a word of the same tuple and old record at the last round with that refined record listed and all ordinary demands still supported. Apply the decomposition to this word, distribute the ordinary comparisons to its actual factors, and only then use the calculated answers on the pieces. The result includes the required tuple. This proves coverage, completing the induction at order one.

## Computing a higher step

Let $j=k+1\ge2$ and suppose we have the order-$(j-1)$ closed-product operation. The data also give the operation at order zero as proved above. When we need the order-one operation inside step two, it is precisely the supplied one. The construction for larger $j$ will not call any second-step operation on the same unresolved input.

Take an order-$j$ program on $B$ within $U$, where $B$ admits cuts. In a requested list separate all level-$j$ comparisons from the lower list. No top comparison carries a pattern since $j>1$. If there are none restrict the input program to order $j-1$ and use the supplied operation. Otherwise attach the top comparisons as in semantic saturation. The order-$(j-1)$ program on $A(B)$ appends all demands in the attached downsets to its incoming list for $B$. Use the supplied operation to construct $Q_0$ within $A(U)$. Each round must now produce an order-$(j-1)$ program for its additions within the same permitted system. We first handle an ordinary further list and then an external distinguished comparison.

### The lower comparison that performs an addition

Fix one term of the addition from $t=(l,F)$ with $t^2=t$ to $g$, using target $R=R_a$ at exact record $r$. We are given the previous program for $Q_n$. For a further ordinary list through level $j-1$, attach its targets to $Q_n$ using their own indices. Denote this required system by $W_0$ and its permitted counterpart by $W_0^+$. Both have products and $W_0$ has cuts, by the attachment argument. Guess an idempotent tuple $D_0$ of downsets containing all the further demands. Put $\lambda=(t,D_0)$, so $\lambda^2=\lambda$. Turn the attached program into an order-$(j-2)$ target by restricting the order of its additional inputs. The stored comparisons stay attached. At a required addition with first word $H$ satisfying the further list we can choose the full supported tuple at $H$, which is idempotent.

Write $R^+$ for the corresponding permitted middle system. Use the given order-$(j-1)$ program for $R$ within $R^+$ at $r$ to ask **one** comparison

$$
 z\in R_r,\qquad z\le_{j-1} h,\qquad h\in (W_0)_{\lambda'}\quad\text{for some }\lambda'\ge\lambda . \tag{4}
$$

On the permitted side we obtain $z\in R^+_r$ and $h\in(W_0^+)_{\lambda}$, using weakening. Denote their prescribed finite images under $\widehat\gamma$ by $c$ for $z$ and $s$ for $h$, with $s^2=s$. The answer records $\pi(z)$ alone. We must include the value of every required addition with actual witnesses $H,Z$, where $H^2=H$, $H$ is at the chosen old record and $H\equiv_{P_{j-1}}Z$. These words give (4) with $h=H,z=Z$. Their values agree and are idempotent. Conversely the output need only realize the enlarged record and the further requests together in the permitted system.

The following calculation isolates what suffices for soundness. Given permitted witnesses to (4), set

$$
 x=h^\omega,\qquad p=h^{\omega-1},\qquad y=pzx.
$$

We have $xy=yx=y$, $y\le_{j-1}phx=x$, and $\widehat\gamma(y)=scs$ since $\widehat\gamma(p)=s$. The power $p$ on the left removes **one** copy of $h$ when we replace $z$ by $h$. Both $p,x$ keep the selected idempotent permitted record $\lambda$ by products and limits of positive powers. If we establish

$$
 \pi(x)=\pi(z)=e,\qquad x\le_{j-1} y, \tag{5}
$$

then $x,y$ agree on $\operatorname{Bool}(P_{j-1})$. Insertion at $x$ gives $x\le_j xyx=y$. For every $f,f'\in F_a$ substitute the upper words available at $p,x$ for the outside factors of $pz x$. Their product with **this** $z$ gives an upper at a record at least $frf'$. The old requests and further tuple remain available at $x$, so $x$ simultaneously realizes the enlarged record and the entire further list, at the returned value $e$.

**From step three on.** If $j\ge3$, the comparison in (4) implies agreement on $\operatorname{Bool}(P_{j-2})$, which includes $\operatorname{Bool}(P)$. Thus $\pi(z)=\pi(h)$. Keep the idempotents of the answer $X$ by $E(X)$, or just $\mathsf{Match}_{s,s}(X,X)$ since $h^\omega$ realizes each such value at $s$. Then $\pi(x)=e$. The words $x=phx$ and $y=pzx$ agree on $\operatorname{Bool}(P_{j-2})$ by replacement in both directions. Insertion gives $x\le_{j-1}xyx=y$. This proves (5) and retains every required value.

**Step two with fibres in $P$.** Now (4) gives $\pi(h)=\pi(z)$ directly. Apply $J_{s,scs}$ to its answer. A returned value is idempotent, so $\pi(x)=\pi(p)=\pi(y)=e$. The test works on this very pair $x,y=xyx$ and gives $x\le_P y$, proving (5). Each required addition passes because $H\le_P Z$ implies $H\le_P HZH$ and $p=x=H$ when $h=H$. Notice the different finite images. Independent matching at the first step used $(s,c)$ for the two chosen words. Here we test the word with an outside factor on each side at $(s,scs)$.

### Step two with fibres in the Boolean closure

The comparison $z\le_P h$ no longer forces equal values. Moreover the argument for $J$ on arbitrary closed sets used precisely that invariance. We replace the shared calculation on the **actual joint comparisons** (4). We will use another pair only to prove the missing comparison for the original witnesses.

#### Two computations for a subset of the alphabet

For every $B'\subseteq A$ construct fixed closed sets $X_{B'}$ and $Y_{B'}$ as follows. Both start with a family of answers for each shape imposed on $h$ and then use selection (3) at **$(s,c)$**, the images of $h,z$.

1. For $X_{B'}$ use (4), retaining its records and requiring $B'\subseteq \operatorname{alph}(z)$.
2. For $Y_{B'}$ drop both record obligations, keep $z\le_P h$ with the same $\gamma$-images, and require $h\in\operatorname{Lim}((B')^*)$.

Here is how to enforce the letter conditions without supposing that the tuple or the given $\mu$ records the set of occurring letters.

For the first computation enumerate orders $b_1,\ldots,b_m$ of the distinct letters in $B'$. The condition means that for some order

$$
 z=z_0 b_1 z_1\cdots b_m z_m .
$$

Indeed approximate by finite words with all these letters, fix an order on a subsequence and take limits of the pieces. The converse follows from the occurrence tests. For $B'=\emptyset$ use the unsplit call. Otherwise enumerate $2m+1$ records of the source system $R$ whose product dominates $r$, with the isolated positions having the prescribed letter images under $\mu$. Those images force the actual letters. The required system $R$ is a comparison target of the original query, so it has both cuts and products. Transfer this cut of $z$ to the **same** $h$ in (4). Cut the required $W_0$ record into records with product at least $\lambda$. Refine the factorization of $h$ with its pattern. Each source piece now calls the program of $R$ with one level-one comparison to a row of $W_0$ and at most one fragment on its upper word. The program of $W_0$ is available at order zero, with all the old requests still in the record.

Multiply the answers, splitting bounds by the family rule. Take finite unions over the orders, records and occurrence assignments. Required witnesses supply such a split. Permitted witnesses concatenate by products and weakening to give (4) on its permitted side and the required occurrences in $z$. Here domination of the source record suffices for soundness because $R^+$ is weakened. For coverage the cuts are made on an actual word of $R_r$. Apply selection only **after recombining** the tuples for the whole first word. The pattern is on $h$ and the isolated letters constrain only $z$.

For the second computation use the already supplied order-one closed-product operation on the literal generators. This gives the exact program for all words at each $\mu$-image. Give it a level-one target with discrete records in $M$ and equal required and permitted rows

$$
 \operatorname{Lim}((B')^*)\cap\widehat\mu^{-1}(m),\qquad m\in M.
$$

These rows have the unit and products and admit cuts, since a factor of a word using only letters in $B'$ has the same restriction. Their order-zero program is given by regular paths for $(B')^*\cap\mu^{-1}(m)$. Impose each shape on this target. Take the finite union over source and target images projecting to $c,s$, respectively. This uses no step-two closed-product operation.

In either computation every value in the union selected in (3), before taking its closure, has permitted witnesses satisfying the power equation in (2). At a limit take a common convergent subsequence of the witnesses. The patterns may vary and need not persist, but all row conditions, comparisons, images, letter conditions and the power equation persist. In particular at each idempotent value $q$ of either set there are witnesses $z_q\le_P h_q$ with

$$
 \pi(z_q)=\pi(h_q^\omega)=q,\qquad
 \widehat\gamma(z_q)=c,\qquad\widehat\gamma(h_q)=s .
$$

Use the witnesses for each set separately, even if the values coincide.

#### The value of the shifted middle

For either such pair set $x_q=h_q^\omega$, $p_q=h_q^{\omega-1}$ and $y_q=p_q z_q x_q$. The identities above give $y_q\le_P x_q$ and $x_qy_q=y_qx_q=y_q$. In fact

$$
 \pi(y_q)=\pi(p_q)q^2=\pi(p_q)=q .
$$

The middle equality uses $p_q x_q=p_q$. For the last, the powers satisfy $y_q^{n+1}\le_P y_q^n$ for $n\ge1$, by replacing the last factor by $x_q$. Every $P$-test stabilizes on these powers, and so does every finite Boolean combination. Each finite coordinate has finitely many fibres in $\operatorname{Bool}(P)$, so the coordinate values of $\pi(p_q)^n=\pi(y_q)^n$ stabilize. In that coordinate multiply the eventual equality of the images of $p_q^n,p_q^{n+1}$ by the image of $h_q^n$. Since $p_q$ and $h_q$ commute, the resulting words are $x_q,p_q$, respectively. Thus their coordinate values agree, as claimed.

#### Ordinary matching suffices on these calls

For the selected old record and further tuple return the fixed closed set

$$
 \bigcup_{B'\subseteq A}
 \mathsf{Match}_{s,scs}\bigl(X_{B'},E(Y_{B'})\bigr). \tag{6}
$$

For coverage take $B'=\operatorname{alph}(H)=\operatorname{alph}(Z)$, equal by mutual comparison. The intended pair puts $e$ in both sets by the first implication in (2). Its value is idempotent. The pair $H,HZH$ at images $s,scs$ and common value $e$ is mandatory for ordinary matching since $H\le_P Z$.

For soundness take a returned $e$ and one partner $q\in E(Y_{B'})$. Use the witnesses of $X_{B'}$ at $e$, writing $x=x_e$, and those of $Y_{B'}$ at $q$. They give

$$
 \operatorname{alph}(x_q)\subseteq B'\subseteq \operatorname{alph}(z_e)\subseteq \operatorname{alph}(x),\qquad
 x\le_P x y_q x\le_P a:=x x_q x .
$$

The last content inclusion uses $z_e\le_P h_e$ and $\operatorname{alph}(h_e)=\operatorname{alph}(x_e)$. The comparisons follow from ordinary safety at $x,y_q$ and $y_q\le_P x_q$.

Apply the first implication of (2) at $(s,s)$ to $x,x$. Take a selected pattern containing $x$, with $d$ displayed occurrences. We claim it also contains $a$. If $x=\varepsilon$, content inclusion forces $x_q=\varepsilon$. Otherwise refine $x=x^{d+1}$ with the chosen occurrences. At least one complete copy lies in an interval. If the interval is bounded then every letter of $x$ costs zero there by the repeated-letter argument. The same is true of every letter of $x_q$. A free interval has no restriction. Replace the copy by $x x_q x$ inside that interval. This preserves the pattern, and the resulting whole word is $a$ by idempotence, also for $d=0$.

Both $x,a$ have image $s$. Since $x\le_P a$, the second implication of (2) now gives $\pi(a^\omega)=e$. As $ax=a$, replacing $x$ by $a$ in $a^n x$ gives $a^n\le_P a^{n+1}$. Every coordinate on these powers again stabilizes. For $f=\pi(a)$ we get $f f^\omega=f^\omega=e$ by stabilization, whereas $fe=f$ by $ax=a$. Hence $f=e$. The shifted-middle equality is essential here, since it gives

$$
 \pi(x y_q x)=e q e=\pi(x x_q x)=e.
$$

We have not inferred equality of values merely from an inequality between two words with Boolean fibres.

The passing pair $x,x y_q x$ now has common value $e$ and images $s,scs$. Transfer at a single value, proved from ordinary matching, gives $x\le_P y_e$ because $x y_e x=y_e$ at these same images and value. This proves (5). The permitted record witnesses used on the outside are those at $p_e,x_e$ and the actual inserted middle is the original $z_e$. The auxiliary pair only established the comparison. Thus (6) eliminates a separate matching assumption on precisely the calls the proof needs.

### One external condition at a higher addition

Take the union of the preceding ordinary answers over all eligible idempotent tuples. This handles ordinary further lists. For a distinguished further comparison with no displayed letter use the single-interval rule on this ordinary calculation. It remains to handle a pattern with $d>0$ displayed occurrences when computing an addition from $t$ to $g$.

Let $H$ be a required idempotent of the addition with this particular patterned upper. Transfer $H=H^{d+3}$ to that upper word and refine with its pattern. At least one of the $d+1$ interior factors has no displayed occurrence. Group all earlier and all later factors. The resulting three source factors are each $H$. Use the old record $t$ on both outside factors and the new $g$ on the middle one. Their product is $tgt=g$. Distribute every additional comparison over these three factors by the finite product rule, retaining only distributions without displayed occurrences in the central fragment. Use the previous $Q_n$ program on each outside piece. In the center use the ordinary calculation of this addition with the free or bounded single-interval rule.

The actual transferred cuts prove coverage, since the outside copies of $H$ are at $t$ and the middle copy is at $g$. Conversely the three permitted witnesses may differ. Their product lies at $g$ in the permitted system and the concatenated upper witnesses give every comparison with its assigned pattern. Each outside call uses at most one distinguished comparison. The central calculation handles its interval without adding an external pattern to the ordinary addition. Thus its internal step-two call can still impose the one condition on $h$.

### Completing the induction and termination

For each round take the finite union of the old system and the terms with an old factor on both sides of an addition. Build its program by the finite product rules. For any one comparison list the split on each piece has at most one distinguished comparison, so the preceding constructions apply. By the semantic lemma these generators admit cuts. Apply the given order-$(j-1)$ operation, still within $A(U)$, to get the program for $Q_{n+1}$.

At round $b$ query the remaining lower list on the exact old source record and every tuple of attached sets containing the original top demands. Take the union. For coverage, apply semantic saturation to an actual required witness. The replacement word has the same tuple, has all top demands listed, and agrees on $V_j$ with the original. Since all lower tests belong to $V_j$, the same lower upper words still work, with their pattern if any. For soundness each answer comes from one word in the permitted decorated system with all further comparisons. This gives the two bounds simultaneously. Translate back to the public convention.

The construction is finite at the level of programs. For a fixed list all record monoids, choices of downsets, distributions of occurrences and choices of alphabet subsets are finite. At a round the previous program is already total. Appending requests to it and restricting its additional input order gives a total target for the supplied middle program. In particular this target never calls the round being built. A lower-order closed-product constructor receives only total programs satisfying its hypotheses. At the first step the only recursive calls within the same order on a closed product decrease the number of displayed occurrences. Other calls use supplied programs or the ordinary calculation already proved. Numerical bounds are variables in family operations, never loop bounds for constructing a program. The fixed refinements, finite observations in the forest argument, and cuts depending on a numerical bound are used only for mathematical coverage. The number of saturation rounds is bounded on actual words by the finite record monoid. No equality test on programs or on represented closed sets is used.

This proves the claimed passage from the supplied operation to the next one under each theorem's hypotheses.

## Decisions and corollaries

### Exact values and the covering criterion

Use the literal programs with the supplied order-$k$ and the newly constructed order-$(k+1)$ operations. The closed products give programs at these orders on all words with their $\mu$-images, with identical required and permitted rows. At the source query image $s$ at order $k+1$. For every $r\in F$ give it the comparison of index $k+1$ to the full target program of order $k$ at $r$. The two bounds coincide and yield exactly (1), including when $F$ is empty. There are no further program inputs needed to obtain these full rows.

For any lattice $\mathcal D$ of regular languages containing $\emptyset,A^*$, covering of regular $K$ against $L_1,\ldots,L_m$ fails exactly when

$$
 \exists u\in\operatorname{Lim}(K)\quad
 \forall i\ \exists v_i\in\operatorname{Lim}(L_i)\quad u\le_{\mathcal D}v_i . \tag{7}
$$

Indeed, in a proposed cover some covering language contains $u$ in its limits and therefore every $v_i$. This contradicts its disjointness from one $L_i$ by preservation of finite Boolean operations on regular tests. Conversely suppose there is no cover. List the languages in $\mathcal D$, repeating if finite. For $w\in K$ intersect those among the first $n$ that contain $w$ into $J_n(w)$, using $A^*$ for an empty intersection. There is $u_n\in K$ with $J_n(u_n)$ meeting every $L_i$. Otherwise the finitely many distinct $J_n(w)$ would form a cover. Choose $v_{i,n}\in J_n(u_n)\cap L_i$ for each $i$. A common convergent subsequence gives (7), since every fixed test occurs eventually among the first $n$ and membership in it stabilizes on each sequence.

Choose $\mu$ also recognizing $K=\mu^{-1}(D)$ and $L_i=\mu^{-1}(D_i)$. For $\mathcal D=P_{k+1}$, condition (7) is equivalent to nonemptiness of (1) for some $s\in D$ and $F=\{r_1,\ldots,r_m\}$ with $r_i\in D_i$. Repeated images can use the same upper witness. All choices are finite and only fixed descriptions need emptiness. For one obstacle this decides separation. This finishes both one-step theorems.

### Iteration

Use the hierarchy

$$
 \mathsf{ch}_0(\mathcal C)=\mathcal C,\qquad
 \mathsf{ch}_{k+1/2}(\mathcal C)=\operatorname{Pol}(\mathsf{ch}_k(\mathcal C)),\qquad
 \mathsf{ch}_{k+1}(\mathcal C)=\operatorname{Bool}(\mathsf{ch}_{k+1/2}(\mathcal C)).
$$

**Corollary (positive half levels).** Under the hypotheses of either theorem, covering, separation and membership are decidable for $\mathsf{ch}_{k+1/2}(\mathcal C)$ uniformly in $k\ge0$.

**Proof.** Start with the order-zero graph calculation. The first application decides the questions for $\operatorname{Pol}(P)=P=\mathsf{ch}_{1/2}(\mathcal C)$ and supplies the operation at order one. The next $V$ is $\operatorname{Bool}(P)=\mathsf{ch}_1(\mathcal C)$. Inductively the positive class $P_{k+1}$ is $\mathsf{ch}_{k+1/2}(\mathcal C)$ and the same base data and the operation just constructed allow another step. Finally a regular language $K$ belongs to a class if and only if a language of that class separates $K$ from $A^*\setminus K$, since such a separator must equal $K$. This proves the three decisions. No covering or separation procedure at an intervening full Boolean level was assumed.

### Pure order

**Corollary.** Separation, covering and membership are decidable for $\Sigma_i[<]$ uniformly in $i\ge1$.

**Proof.** Take $\mathcal C=\{\emptyset,A^*\}$ and $Q,S$ one-element monoids. The only coordinate fibre is $A^*$. For $H^2=H$ the comparison $H\le_{\mathcal C}HzH$ always holds, hence $H\le_P HzH$ by insertion. Return the unique value if both inputs contain it, and otherwise return the empty set. These are precisely the required choices since $H=z=\varepsilon$ witnesses the first case. For paths delete edges with empty sets and test for an accepting path, allowing an empty path. Emptiness is immediate. Theorem 1 applies.

Here $\Sigma_i[<]$ is the existential-first fragment of first-order word logic with order and letter predicates, with at most $i$ alternating quantifier blocks, and $\Pi_i[<]$ is its complement class. At zero both classes are $\{\emptyset,A^*\}$. On $A^*$, including the empty word, we take the convention of the following Pin–Weil characterization. We use the result of Jean-Éric Pin and Pascal Weil, *Polynomial closure and unambiguous product* (1997, [local bibliography](../src/bib.bib)), in the form stated in the [local manuscript](../src/main-flawed.tex) for $\Sigma_i$ and $\Pi_{i-1}$,

$$
 \Sigma_{i+1}[<]=\operatorname{Pol}(\Pi_i[<])\qquad(i\ge0).
$$

In particular $\Sigma_1[<]=P$. Each class in this recurrence is a quotienting lattice, by induction using the closure properties proved above and De Morgan's laws for the complement class. The next $\Sigma_{i+1}$ contains $\Pi_i$ by using zero displayed letters and $\Sigma_i$ by monotonicity in the index. For the latter, start with $\Sigma_0\subseteq\Sigma_1$, take the dual classes on both sides of the inclusion and then take polynomial closure to advance the inclusion by one index. Thus it contains $\operatorname{Bool}(\Sigma_i)$ by finite unions and intersections. It is polynomially closed, so $\operatorname{Pol}(\operatorname{Bool}(\Sigma_i))\subseteq\Sigma_{i+1}$. The converse follows from $\Pi_i\subseteq\operatorname{Bool}(\Sigma_i)$ and the same characterization. Hence $\Sigma_i[<]=\mathsf{ch}_{i-1/2}(\mathcal C)$. Apply the preceding corollary.

### Finite bases

**Corollary.** The positive half-level decisions hold uniformly for a finite quotienting lattice given by its regular languages $K_j$.

**Proof.** Take $Q$ trivial and $\gamma$ the product of recognizing morphisms for the $K_j$, with image $S$. Write $K_j=\gamma^{-1}(E_j)$. For $s^2=s$ keep the unique value exactly when both inputs contain it and

$$
                   s\in E_j\ \Longrightarrow\ sts\in E_j
                   \quad\text{for every }j .
$$

Indeed this is $H\le_{\mathcal C}HzH$ on the prescribed images, equivalently $H\le_P HzH$ by insertion. It is necessary if $H\le_P z$ and suffices for all actual pairs in the safety condition. Paths and emptiness use the preceding trivial-tuple calculation. Apply Theorem 1 and iteration.

### Group languages

A group is a monoid in which every $x$ has an inverse $y$ with $xy=yx=1$. A group language is recognized by a finite group. Let $\mathcal G$ be a quotienting lattice of group languages closed under complement. Write $\mathcal G^+=\operatorname{Bool}(\mathcal G\cup\{\{\varepsilon\}\})$.

**Corollary (group bases).** Suppose it is decidable whether $\{\varepsilon\}$ is $\mathcal G$-separable from a given regular language. Then separation, covering and membership are decidable at every positive half level over $\mathcal G$ and $\mathcal G^+$, uniformly in the level. The same holds over the closure of $\mathcal G$ and any given finite quotienting lattice together under finite unions and intersections. In particular the result applies to all group languages.

**Proof.** For $K\in\mathcal G$ identify finite words $u,v$ when $xuy\in K$ iff $xvy\in K$ for all finite contexts $x,y$. This respects concatenation by absorbing extra factors into the contexts. A morphism recognizing $K$ in a finite group identifies only words identified by this relation. Its image is a group, since the inverse of each element is a positive power. Its quotient by the induced identification is again a finite group. There are only finitely many distinct tests $\{w:xwy\in K\}$ since only the two context images matter. Each equivalence class specifies membership or nonmembership in each test, so belongs to $\mathcal G$ by quotients and Boolean operations.

Use the maps to these finite quotient groups as the coordinates of $\pi$. On profinite words $\pi(u)=\pi(v)$ iff $u,v$ agree on every language of $\mathcal G$, since each coordinate recognizes its $K$ and each fibre belongs to $\mathcal G$. The coordinates need not be enumerated by the algorithm below. An idempotent in a group is the identity, by multiplying $x^2=x$ by its inverse. Thus $\pi(H)=1_Q$ when $H^2=H$. If also $\pi(z)=1_Q$, then $H,HzH$ agree on $\mathcal G$.

For $\mathcal C=\mathcal G$ take $S$ trivial. For a finite enrichment take its $\gamma,E_j$ as in the finite case. The combined lattice is quotienting since quotients distribute over the generating operations. At the preceding common identity value, $H\le_{\mathcal C}HzH$ holds exactly when $s\in E_j$ implies $sts\in E_j$ for every $j$. The implication on generators suffices by unions and intersections. By insertion the same test gives $H\le_P HzH$. Every coordinate fibre belongs to $\mathcal C\subseteq P$. Adjoining the four languages $\emptyset,\{\varepsilon\},A^*\setminus\{\varepsilon\},A^*$ gives $\mathcal G^+$ by De Morgan's laws. They form a finite quotienting lattice.

Represent a constructed set by $[K]_\pi$ for regular $K$, starting with singleton languages. To compute paths, replace each edge by an automaton for its language, joining its entry and exit to the endpoints by transitions reading no letter. The resulting regular language consists of finite concatenations along accepting paths. Every such word gives a path product. Conversely a finite product of chosen edge values is a limit of values of concatenated words by simultaneous approximation on that path. Taking limits twice adds nothing, so this representation gives exactly the required closed set, including the empty path when allowed.

For matching return $[\{\varepsilon\}]_\pi$ if $1_Q\in X$, $1_Q\in Y$ and each $E_j$ containing $s$ contains $sts$, with no finite tests for $\mathcal G$ alone. Otherwise return $\emptyset$. A mandatory pair $H\le_P z$ has both values equal to $1_Q$ and gives $H\le_P HzH$, hence passes the finite tests. For a returned value choose $q=1_Q$. Every actual pair there passes the insertion comparison by the calculation just given. If prescribed images have no such representatives there is no universal pair to test. At any realized safe insertion $1_Q q1_Q=1_Q$ also forces $q=1_Q$.

Finally $[K]_\pi$ is empty exactly when $K$ is empty. To test $1_Q\in[K]_\pi$ use (7) over $\mathcal G$ with first language $\{\varepsilon\}$ and obstacle $K$. Separation fails iff some $v\in\operatorname{Lim}(K)$ satisfies $\varepsilon\le_{\mathcal G}v$. Complement closure makes this agreement on $\mathcal G$, equivalently $\pi(v)=\pi(\varepsilon)=1_Q$. Thus the stated decision hypothesis supplies exactly the test needed. Theorem 1 and iteration prove the corollary. For the class of all group languages we use Place and Zeitoun, [*Group Separation Strikes Back*](https://www.labri.fr/perso/tplace/Files/groups.pdf) (LICS 2023), only for decidability of separation by that class, in particular the singleton-versus-regular case.

## What the proof uses

The finite ordered records let a single upper word carry earlier requirements. The semantic argument handles limits of unbounded products by inserting a middle between repeatable parts and proves a finite bound for actual rounds. Only the proof uses the auxiliary finite observations in the factorization forest. The programs compute projected sets while preserving all further comparisons at one witness. Ordinary matching handles an independent middle directly. For an already constrained middle it yields the shared comparison on arbitrary described sets in the basic case, and on the specific joint calls by (6) in the extension. The latter argument makes no assertion of a general shared filter on arbitrary Boolean-fibre inputs.

The [short TeX statement](_archive/pdf/positive-level-propagation-fresh.tex), [semantic argument](_archive/semantic-core-of-propagation.md), [ordinary matching reduction](_archive/ordinary-matching-suffices.md) and [fixed-block calculation](_archive/upper-word-block-matching.md) document the development of these constructions. Earlier formulations use different row and matching conventions. The statements and proofs above use the public weakening convention, exact internal products and a single unrestricted matching operation throughout.

