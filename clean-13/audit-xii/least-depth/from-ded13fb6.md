# Paperman XII · What changed in the proof of attainment

This comparison assumes access only to the earlier TeX. All line numbers refer to that file.

- Earlier MD5 `ded13fb6de6c324fe24a24ebb79c89a3`
- Revised MD5 `ba2e75dd5bbf35516644fc59a6a2317c`

**The revision trades a quadratic multiplicity bound for a shorter proof of independence of branches.** The earlier proof asks which continuation equations can be solved together. The revision asks when every tuple of permitted labels can be generated. At a difficult merge it obtains two flanks for every entry at once. An algebraic inequality justifies the doubling.

## What to keep from the earlier file

The main theorem, hypotheses, uniformity qualifications, normalization, branch semantics, basic merge and statement of attainment are the same. Keep the reduction at lines 136–141. For a tree $U$ with no root branch of type $S$, prove
$$
D_{U+nS}(u)=D_U(u)\times D_S(\uparrow_i u)^n\qquad(0\le n\le N),\qquad N=|K_S|.
$$
This includes repetitions. For $T=U+rS$ with $r<N$, apply the equality at $r$ and $r+1$. Deletion, the two splitting identities, the argument maximizing memberships across representatives of a block, and merging an arbitrary premise at an idempotent source (lines 143–160) are mathematically unchanged.

Change the cap at line 94. Input reduction still leaves at most $N$ copies. The earlier proof used at most $rN$ equations for $r$ requests and allowed $N^2$ copies in generation and the algorithm. The revision allows $C=N2^N$ copies per type per parent. This can enlarge the actual finite search. It is a sufficient cap, with no claim of necessity, no running-time comparison, and no assertion that the two generation relations agree on all auxiliary trees.

## What replaces lines 162–238

In the earlier proof a request $xp=y=xa\delta e$ splits into $xp=xa$ and $(xa\delta)q=y$ only when $y\notin xF$. Both requests stay in their parent's group. The pair condition forbids two contexts in one group from each reaching the other's target. Preserving it through cuts and splits keeps targets distinct within each group, hence $n\le rN$. The induction adds $rN-n$ to the unused multiplicities of the old types.

The revised proof can always ask for both flanks of every entry, including repeated flanks. This eliminates the equations, groups, pair condition and their preservation proofs. It also eliminates $R_\alpha$ and goodness for systems of equations from the attachment argument. Unions over finite classes still occur locally in the factorization proof. The new proof has three parts.

### 1. Separate factorization from the choice of an idempotent

Keep the pointwise transfer observation from lines 182–187 in general form. For a map $E$ into subsets of a finite set with memberships closed under limits, at each $x$ one has $E(y)\subseteq E(x)$ throughout its $\lambda_m$-class for every sufficiently large $m$. As before, $\lambda_m$ is the product of the first $m$ separating finite morphisms.

In the profinite factorization theorem at lines 200–224, keep $H,G$ and bounded decomposition depth. Replace the family $\mathcal F$ and its preorder by a given continuous finite morphism $\beta$ and a map $R$ to nonempty subsets of a finite monoid $K$, with closed memberships and $R(xy)=R(x)R(y)$. The binary case is unchanged. The other decomposition is
$$
v=azb,\qquad \beta(a)=\beta(z)=\beta(b)\text{ idempotent},\qquad
R(v)\subseteq R(dzd)\quad\text{for some }d\in\{a,b\}.
$$
Both ends have smaller depth. The theorem now supplies an idempotent **image**. The proof of simultaneous generation finds an actual idempotent later. The old theorem for arbitrary finite families of closed sets and its common upper bound are no longer stated.

Classical Simon and the finite chains remain. At a child $y$ use the chain of unions of $R(t)$ over the successive $\lambda_j$-classes of $y$. If $y_n\to a$, pointwise transfer puts $R(a)$ in every sufficiently late chain. Partition the children into as few consecutive pieces as possible with matching chains at the ends. Two pieces with the same end chain could be joined across all intervening pieces, so their number is bounded. In a long piece both limiting end values eventually belong to a common chain. The larger end value supplies $d$ by multiplicativity. This replaces the earlier last-occurrence cuts and removes the preliminary choice of a quotient giving common idempotent upper bounds.

### 2. Prove simultaneous generation independently of trees

For $1\le n\le C$ take $Q_n(x)\subseteq R(x)^n$ with closed memberships and $Q_n(x)Q_n(y)\subseteq Q_n(xy)$. At $h=h^2$, a tuple in $Q_{n+1}(h)$ may have two consecutive entries $a,b$ replaced by $amb$ for any $m\in R(h)$, giving a tuple in $Q_n(h)$.

If the following implication holds on $G$ for all $n$, it holds on $H$ for all $n$.
$$
\left[\ n2^{|Z|}\le C\quad\text{for every factorization }R(x)=XZY\ \right]
\quad\Longrightarrow\quad Q_n(x)=R(x)^n .
$$
Here $X,Z,Y$ are nonempty subsets of $K$, products are setwise, and the powers of sets are Cartesian.

**Why the quantifier over all factorizations matters.** The bound passes to every factor of $x$ by absorbing the outer context into $X,Y$. Moreover if $FBF\nsubseteq F$, every $F=XZY$ gives
$$
F\cup FBF=X(Z\cup ZYBXZ)Y,\qquad Z\subsetneq Z\cup ZYBXZ.
$$
The strict increase in the middle pays for replacing $n$ by $2n$. It would not suffice to count only the elements of $R(x)$, since multiplication by the outer context can hide an increase.

**Proof.** Descend on $n$, simultaneously for every admissible $x$. Fix such an $x$. The factorization with middle $R(x)$ gives $2n\le C$. Fix $\alpha=\lambda_m$ by pointwise transfer at $x$ for $R,Q_n$. For every factor $v$ of $x$ seek **one** $w$ with
$$
\alpha(w)=\alpha(v),\qquad R(v)^n\subseteq Q_n(w).
$$
At $v=x$ transfer gives the conclusion. In the old proof the witness could depend on the requested system of equations.

Suppose a factor lacks a witness. For each $j\ge m$ use factorization with $\beta=\lambda_j$ and take a failing factor $v$ of least depth for that $j$. The witness condition always uses the same $\alpha$. Generators witness themselves. A binary product would inherit a witness by multiplying the two smaller witnesses. Thus $v=azb$. The distinguished end $d$ has a witness by minimality. Since $\alpha(d)=\alpha(v)$, necessarily $R(v)\nsubseteq R(d)$.

Let the chosen $d$ tend to $h$ on a subsequence. Agreement of $d,z$ with the same idempotent image at every fixed precision eventually gives $z\to h$ and $h^2=h$. Fix **one sufficiently late choice**. Put $F=R(d)$ and $B=R(h)$. Pointwise transfer at $h$ gives $F,R(z)\subseteq B=BB$ and $Q_{2n}(d)\subseteq Q_{2n}(h)$. We also have $\alpha(h)=\alpha(v)$. Hence $R(v)\subseteq FBF$ and $FBF\nsubseteq F$.

Write $x=\ell vr$. Transfer at $x$ gives
$$
R(x)\subseteq R(\ell)(F\cup FBF)R(r)\subseteq R(\ell hr)\subseteq R(x).
$$
Thus each factorization $F=XZY$ yields an exact factorization of $R(x)$ with a strictly larger middle. Consequently $(2n)2^{|Z|}\le C$. Descent at $2n$ gives $F^{2n}=Q_{2n}(d)\subseteq Q_{2n}(h)$. Merging the pairs at $h$ gives $R(v)^n\subseteq (FBF)^n\subseteq Q_n(h)$, contradicting failure. No convergence of the witnesses for $d$ is required.

### 3. Apply the lemma to trees

The graph used at old line 225 remains. Put
$$
\begin{aligned}
H&=\{(v,s):s\in D_U(v)\}, & K&=K_S,\\
R(v,s)&=D_S(\uparrow_i v), &
Q_n(v,s)&=\{\mathbf m:(s,\mathbf m)\in D_{U+nS}(v)\}.
\end{aligned}
$$
The old labelling $s$ stays fixed. Splitting gives multiplicativity of $R$, and deletion, products, limits and the derived merge give the remaining hypotheses. Check the generators by induction on unused multiplicities of old types. At the unit merge $2n$ unit flanks around the requested entries. Letters follow by splitting. At an old merge the premise uses one more old copy, so append the new entries there and repeat the old merge. The word and permitted set remain unchanged. Since $|Z|\le N$, the cap $N2^N$ suffices for $n\le N$.

## What changes downstream

Sections 4–6 keep the same tests, tree maps, rank decrease, ordinary decision, unbounded traversals, compression and general decision. They use the larger multiplicity bound. Section 4 makes explicit the language inclusion $L_t(F)\subseteq L_t(E_{n-1})$ when the members of $F$ pass on $F$. Section 6 reuses it for termination. The common-root proof treats one branch before repeating the construction, explicitly including different branches with the same image. These are local clarifications. The separation and covering results and the varying-base qualifications are unchanged.

## Economy and length

| Measure | Earlier | Revised | Change |
|---|---:|---:|---:|
| Whole note, TeXcount text words | 5,021 | 4,578 | −443 (8.8%) |
| §3, TeXcount text words | 1,548 | 1,255 | −293 (18.9%) |
| §3 after merging at an idempotent, text words | 1,068 | 793 | −275 (25.7%) |
| §3 inline formulas | 223 | 201 | −22 |
| §3 displays | 10 | 11 | +1 |
| PDF pages | 9 | 9 | 0 |

The last text comparison starts at line 162 in each file and ends immediately before §4. It includes the revised application to trees. About two thirds of the whole note’s net text reduction occurs in §3. Counts locate the saving but cannot separate the effect of changed mathematics from tighter prose.

The gain is a single algebraic statement about generating all tuples, with the work of bounding multiplicities separated from the tree induction. The costs are the exponential cap, the numerical hypothesis over every setwise factorization, and the need to distinguish the fixed witness precision from the varying decomposition precision. The earlier proof is preferable if the quadratic cap matters. Its factorization theorem also applies more broadly, to arbitrary finite families of sets closed under limits. Neither advantage is needed for the stated decidability results.
