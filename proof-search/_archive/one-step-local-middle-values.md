# Comparing the part of a middle that survives insertion

**Proposal for review, separate from the verified PDF.** A middle with projected value $q$ can change the projected value $e$ of an idempotent source only through $eqe$. This suggests a broader interface than exact equality $q=e$. Both the change of base and the relaxation of the expression operation matter.

## Intrinsic formulation

Put $P=\operatorname{Pol}(\mathcal C)$. One may work entirely with the first positive class $P$, assumed to be a polynomially closed quotienting lattice. Indeed $\operatorname{Pol}(P)=P$ by expanding polynomials, and the subsequent positive classes are the same as over $\mathcal C$. Also, for $H^2=H$,
$$
 H\le_{\mathcal C}HzH \quad\Longleftrightarrow\quad H\le_P HzH.
$$
The nontrivial direction follows by writing $H$ as enough copies of itself to leave one whole unmarked copy in a gap, and replacing that copy by $HzH$. Thus the actual comparison in the matching condition depends only on $P$.

Use the projection and finite morphism of the [verified note](pdf/positive-level-propagation.tex), now requiring coordinate fibres in $P$. Keep its constancy condition and canonical $D_{s,t}$ at common projected values, using $P$ for the comparison. Let
$$
 I(X,Y)=\{e\in X:e^2=e,\ \exists q\in Y,\ eqe=e\}.
$$
Allow a matching operation with closed values satisfying
$$
 X\cap Y\cap D_{s,t}\quad\subseteq\quad
 M_{s,t}(X,Y)\quad\subseteq\quad I(X,Y)\cap D_{s,t}.
 \tag{1}
$$
As before, require decidable emptiness of expressions built from singleton finite-word values, the empty set, finite union, product, closed star and these operations. The two extremes are closed by compactness. For the intermediate version it suffices to fix for each $s,t$ a closed binary relation between the diagonal on $D_{s,t}$ and $\{(e,q):e\in D_{s,t},eqe=e\}$ and use existential projection against $Y$. The argument only needs the displayed bounds and closedness. The old operation is the lower extreme. Use the chosen expression language for all descriptions.

**Claim.** The same one-step and iterative conclusions follow, starting at $P$ and thus deciding first $P$ itself. The only substantive modification to the existing evaluator is the first insertion. There the query indices are $s,sts$ instead of $s,t$.

* At the first step the semantic construction over base $P$ requires $H\le_P Z$ at an idempotent $H$. Consequently $\pi(H)=\pi(Z)$, and $H\le_P HZH$ by multiplication. With $s=\widehat\gamma(H)$ and $t=\widehat\gamma(Z)$, the middle $HZH$ shows that the common value belongs to $D_{s,sts}$. Thus $M_{s,sts}(X,Y)$ covers all required values for the old label and the middle.
* Conversely let $e$ be returned. Choose representatives $h$ of the selected idempotent label at $e\in X$ and $z$ of the middle label at a $q\in Y$ with $eqe=e$. Set $x=h^\omega$. It retains the selected label and its projected value. The middle $y=xzx$ has **projected value $e$** and finite image $sts$. Since $e\in D_{s,sts}$, constancy gives $x\le_P xyx=y$. The old flanks can be substituted independently. This is why the index must refer to the entire inserted word, even though the second operand is still the set of values of $z$.
* For the literal $\varepsilon$, $1_Q q1_Q=1_Q$ forces $q=1_Q$, and $s=1_S$ gives $sts=t$. For a later joint answer $Y$ the two bounds in (1) give exactly $M_{s,t}(Y,Y)=Y\cap D_{s,t}$. The original higher-step proof is unchanged. Closedness gives the original path calculation.

This is also a direct proof for the hierarchy over an initial $\mathcal C$ with the stated data on $P$. No separation oracle for $\mathcal C$, $P$ or $\operatorname{Bool}(P)$ is part of the assumptions. The grammar still remembers the first positive class in its first generation.

## A fixed base excluded by every old projection

Take $A=\{a,b\}$. Generate a quotienting lattice $\mathcal C$ from $\{\varepsilon\}$, the two tests for presence and absence of $b$, and all upper bounds on the initial, final and longest runs of $a$. Record a pure $a$-power by $U(n)$ and a word containing $b$ by $B(p,m,s)$ with the three lengths in the order initial, maximum, final. Take $\pi$ to record all finite truncations of these values. Products and limits, including infinity, are exactly those in the [run calculation](one-step-idempotent-matching.md#deciding-all-the-matching-expressions-in-the-example).

Each truncation fibre belongs to $P$. The upper bounds are in $\mathcal C$ and their violations can be tested by consecutive marked $a$'s, using $\{\varepsilon\}$ gaps and, for the initial and final tests, the appropriate empty end gap. All $\mathcal C$ tests factor through finite truncations, including their two-sided quotients. Hence $\pi(H)=\pi(z)=e=e^2$ implies agreement of $H,HzH$ on $\mathcal C$ and the sandwich comparison in $P$. Take $\gamma$ trivial. Every idempotent value has a representative idempotent word by powering, so $D$ consists of all idempotents. The upper extreme $I$ is definable by the multiplication laws in Presburger arithmetic. The cited bounded-product argument for closed star applies unchanged. This gives the full effective expression operation.

In contrast, every original projection with fibres in $\mathcal C$ identifies $a^n b$ with $a^m b$ for $1\le n<m$. Inserting $a$'s in nonempty words can only lose tests from the generators, also in all fixed contexts. Apply this to the fibre containing the longer word. Thus $H_n=(a^n b)^\omega$ also have identical projected values. For any finite $\gamma$ choose $n<m$ with identical finite images of $H_n,H_m$. At source $H_n$ the middle $H_n$ passes, whereas the middle $H_m$ violates the upper bound $n$ on the longest run. No rule on the old triple works. This separates hypotheses for a fixed base. In this example exact matching on the enlarged projection is also effective, so the change to the first positive class already suffices.

## Exact matching may be undecidable for the same projection

The following example isolates the additional change in (1). Fix a computably enumerable nonrecursive set $T$ of positive integers. On $\{a,b,x,y\}$ take $\pi$ to record all truncated lengths and the syntactic morphisms of
$$
 K_n=ba^n b x A^*,\quad n\in T.
$$
Let $\mathcal C$ be the Boolean algebra of tests recognized by finite products of these coordinates. It is quotienting. Take $P=\operatorname{Pol}(\mathcal C)$ and $\gamma$ trivial. As above, $D$ consists of all idempotents.

A value of infinite length is a left zero. For any one prefix test and all its two-sided quotients, a sufficiently long left operand supplies all input letters that could affect the answer, even with an arbitrary additional word on the right. The same assertion holds for truncated lengths. Pass to limits. No positive finite length is idempotent, and the only length-zero value is the identity. Thus expressions with $M=I$ are decidable by recording which of three lengths occur, zero, finite positive or infinite. Union combines the flags, and product adds lengths by category. Star includes zero, includes a finite positive length exactly when one was present, and includes infinity exactly when the input has infinity or a positive finite length. In the latter case use a convergent subsequence of increasing powers. For $I(X,Y)$ retain infinity from $X$ if $Y$ is nonempty, and retain zero only when both have zero. No other lengths can occur.

However exact matching of the projected closures of $K_n$ and $L_n=ba^n b y A^*$ is nonempty exactly when $n\notin T$. Projected closures of regular languages have ordinary union, product and closed-star expressions. If $n\in T$, the coordinate for $K_n$ separates them. Otherwise $ba^n b x a^k$ and $ba^n b y a^k$ agree on every coordinate for each $k$. Indeed a test $ba^m b x A^*$ with $m\ne n$ cannot inspect the differing letter in any two-sided context. Its initial $b$ either coincides with the first input letter, forcing the wrong second-marker position, or lies in the left context. In the latter case the first input $b$ cannot be within its $a$-run. If that $b$ is the second marker then the next letter is $a$, independently of $x,y$. The other cases are settled within the left context or at the first input letter. A common limit of unbounded lengths gives an idempotent in both projected closures. This proves the claimed undecidability for the fixed projection. A different, coarser projection might suffice for the same hierarchy.

## Boundary

At the first insertion, any strategy returning a source value $e$ on witnesses $x,z$ of values $e,q$ must respect $eqe=e$ if it asserts $x\le_P xzx$. Indeed comparisons preserve the chosen fibres. Thus the upper extreme in (1) allows every projected partner compatible with that equality, with the remaining finite condition checked on the inserted word. The lower extreme enforces all mandatory matches. This does not establish minimality of the required information for algorithms that avoid this insertion.

There is also a barrier allowing *all* choices of the new projection. For each $n\ge1$ let $F_n$ forbid an occurrence of $c$ whose preceding prefix, after erasing earlier $c$'s, ends with $ba^n$. Take $\mathcal C$ generated as a lattice with constants by all two-sided quotients of these regular languages on $\{a,b,c\}$. Then $\varepsilon\le_{\mathcal C}a^\omega$. Indeed in any word contexts $u,v$ with $uv\in F_n$, the word $ua^kv$ belongs to $F_n$ for $k>n$. A violation in $v$ must use a $b$ in $v$ itself, so it would already occur in $uv$. A violation in $u$ is unchanged. Pass to factorial lengths. This works for every generating quotient, hence for their lattice. Also $\varepsilon\le_P a^\omega$, since only a term with no marked letters can contain $\varepsilon$ in its limits.

Every coordinate with fibres in $P$ must therefore identify $a^\omega$ with the identity. Put
$$
 H_n=(ba^{\omega+n}c)^\omega,\qquad Z_n=(ba^n c)^\omega .
$$
They have the same projected value for every such choice, and for any fixed finite $\gamma$ their finite images coincide when $n$ is sufficiently large by ultimate periodicity. But $H_n$ satisfies $F_n$ and $H_n Z_n H_n$ does not. On finite approximants every $c$ in the first word follows a $b$ and more than $n$ letters $a$, while a copy of $ba^n c$ occurs in the middle of the second. At the same source $H_n$ the middle $H_n$ itself passes the sandwich. This contradicts constancy on the triple even for the first positive class. More information about the actual words, or a different inference rule, is needed to treat every such lattice.
