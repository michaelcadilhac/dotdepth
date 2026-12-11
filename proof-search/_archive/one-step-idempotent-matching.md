# One operation for matching at an idempotent

This is a proposed extension of the [five-page statement](pdf/positive-level-propagation.tex), kept separate for verification. It changes the sufficient conditions on the initial class and the expression language used throughout. It leaves the closed product operation, the questions, and the decision conclusions intact.

## A single matching operation

Keep the projection $\pi$ and finite observation $\gamma$ as in the note. For each pair $s,t$ in the image monoid of $\gamma$ allow a closed set $D_{s,t}$ of idempotents of $Q$. Impose just the following meaning on realizable inputs,
$$
 H^2=H,\quad \pi(H)=\pi(z)=e,\quad
 \widehat\gamma(H)=s,\quad\widehat\gamma(z)=t
 \quad\Longrightarrow\quad
 (H\le_{\mathcal C}HzH\ \Longleftrightarrow\ e\in D_{s,t}).
$$
Use the usual constants, union, product and closed star, and the one additional operation
$$
 X\mathbin{\Join_{s,t}}Y=X\cap Y\cap D_{s,t}.
$$
Require an algorithm deciding emptiness of the resulting expressions. The sets are specified by the meaning of the operation. No membership oracle at arbitrary profinite points is needed. Closedness keeps the order-zero path proof unchanged. With the assumptions in the PDF choose all idempotents if $J(s,t)$ holds and the empty set otherwise. To retain arbitrary old expression inputs one may keep the old operation in addition. Under the weaker assumptions only the new syntax is promised.

**Canonical form.** No choice of auxiliary sets is essential. Require that truth of the sandwich is constant among actual pairs with the displayed data, and define $D_{s,t}$ to be exactly the shared values attained by passing pairs. It is closed by compact projection, since idempotence, equality of projected values, the finite images and the comparison are closed conditions. On unrealized tuples the operation therefore returns nothing.

Even an implementation with arbitrary answers on unrealized tuples and no closedness promise computes this canonical operation. Let $\Pi_s=\pi(\operatorname{Lim}(\gamma^{-1}(s)))$, expressible by translating a regular expression for the fibre using union, product and closed star. If $s^2\ne s$ return the empty set. Otherwise use
$$
 (X\mathbin{\Join_{s,t}}Y)\mathbin{\Join_{s,t}}
 (\Pi_s\mathbin{\Join_{s,t}}\Pi_t).
$$
Indeed an idempotent value in $\Pi_s$ has an idempotent representative of finite image $s$ by powering, and $\Pi_t$ supplies its partner. This removes all unrealized inputs. It does not require arbitrary intersections. Use only the canonical operation in returned descriptions when no closedness promise is made on the implementation.

The verification has three uses of matching.

* The upper labels of $\varepsilon$ at the first round use nonemptiness of $\{1_Q\}\mathbin{\Join_{\gamma(\varepsilon),t}}Y$ for their trace $Y$ and designated action $t$. This tests exactly the required conjunction because $\varepsilon z\varepsilon=z$.
* At the first insertion return $X\mathbin{\Join_{s,t}}Y$ for the old idempotent label and the middle. At any selected value the source $h$ can be powered to $x=h^\omega$ preserving the selected label and the shared value. The guard gives $x\le_{\mathcal C}xzx$, hence $x\le_{P_1}xzx$ by replacing an unmarked copy.
* At subsequent insertions return $Y\mathbin{\Join_{s,t}}Y$ on the joint answer for $z\le_{P_{j-1}}h$, with all the required labels on $h$ selected together and idempotent. Here $s=\widehat\gamma(h)$, $t=\widehat\gamma(z)$. Write $p=h^{\omega-1}$, $x=h^\omega$, $y=pzx$. At round two we know $x\le_{\mathcal C}xzx$. Now $xzx$ and $y$ share both the same projected value $e$ and the same finite value $sts$. Thus the test at $(e,s,sts)$ gives $x\le_{\mathcal C}xyx=y$. At later rounds use agreement of $z,h$ in the gap class of $P_{j-1}$. In either case $x\le_{P_{j-1}}y$ by replacing an unmarked copy, and $y\le_{P_{j-1}}x$ by $ph=x$. Another such replacement gives $x\le_{P_j}y$. Both old flanks carry the selected label.

Coverage uses the unchanged actual insertion conditions. They imply $\pi(H)=\pi(Z)$ and $H\le_{\mathcal C}HZH$. In particular all mandatory entries pass. No other step needs an unguarded intersection at idempotents.

## A strict example over three letters

Let $A=\{a,b,c\}$. Erase every $c$. For a word with no remaining $b$ record $U(n)$, its number of $a$'s. Otherwise record $B(p,m,s)$, the initial run length of $a$'s, the maximum run length, and the final run length. In the latter case $p,s\le m$. Truncating every number at $k$ gives a finite morphism for each $k\ge1$, by the formulas below. Let $\mathcal B$ be the Boolean algebra of all languages recognized by these morphisms. Write $\pi$ for their simultaneous projection. Its image consists of the displayed tuples over $\overline{\mathbb N}=\mathbb N\cup\{\infty\}$ with the same constraints. Every finite triple is realized by $a^p b a^m b a^s$. Taking limits gives all the other triples. The topology is agreement at each fixed truncation.

Take $\mathcal C$ generated under finite union and intersection by $\mathcal B$ and
$$
 L_n=\{w:\text{$w$ contains no $c$ and the maximum run length is at most $n$}\}
 \qquad(n\ge0).
$$
For $U(k)$ the maximum is $k$. A two-sided quotient of $L_n$ is empty when either context contains $c$. Otherwise it is $L_n$ intersected with the condition that the full word including the contexts has maximum at most $n$, a test at truncation $n+1$. Thus $\mathcal C$ is a quotienting lattice.

For $\gamma$ record the presence of $c$. At a common idempotent projection $e$, $H$ and $HzH$ agree on $\mathcal B$. A test $L_n$ can be lost exactly when $H$ has no $c$, $z$ contains $c$, and the maximum of $e$ is finite (choose $n$ large enough). Consequently $D_{0,1}$ is the closed set of idempotents of infinite maximum. All other sets are all idempotents.

**No choice of admissible projection and finite guard as in the PDF works.** Every language of $\mathcal C$ containing $wc$ contains $w$. For any morphism with all its fibres in $\mathcal C$ this implies equality of its images of $wc$ and $w$, hence the same for profinite words by limits. For $H_n=(a^n b)^\omega$, $z_n=H_nc$, the projected values therefore agree under every admissible projection. The sandwich fails by $L_n$. Along a convergent subsequence with $n$ tending to infinity let $H_n\to H$ and $z_n\to Hc$. Now $H^2=H$ and the sandwich passes, since $H$ has infinite maximum and all the $\mathcal B$ tests agree. Any fixed finite morphism has eventually constant values on this subsequence equal to the values at the limit. This contradicts the guard in the PDF.

## Deciding all the matching expressions in the example

Use Presburger formulas for the numerical components, with a separate flag for infinity in each coordinate. Addition with infinity absorbing, maximum, comparison, and multiplication of the word images are definable. The multiplication laws are
$$
\begin{aligned}
 U(n)U(k)&=U(n+k),\\
 U(n)B(p,m,s)&=B(n+p,\max(n+p,m),s),\\
 B(p,m,s)U(n)&=B(p,\max(m,s+n),s+n),\\
 B(p,m,s)B(p',m',s')&=B(p,\max(m,m',s+p'),s').
\end{aligned}
$$
In the second and third lines the resulting word still has a $b$, even if the original $B$ word has only one $b$. These formulas suffice for products, idempotence and matching. Taking topological closure is also definable. Require that for every finite $k$ some point of the given set agrees in all components after truncation at $k$, including its $U/B$ tag.

It remains to compute finite products of a given definable subset $X$ before taking closure. For its unary part compute the additive monoid of finite lengths, including zero. If a positive finite length exists, take the least such $d$ and the least length present in each represented residue class modulo $d$. These finitely many lengths generate the same monoid because every other length is one of them plus a multiple of $d$. Existence and minima are effective by Presburger decision. Add infinity as an additional possible total just when it occurs in the unary part. Call the resulting set $T$.

A product with $b$'s is an alternating sequence of $B$ factors of $X$ and gaps from $U(T)$, with exterior gaps included. Let $P$ be the componentwise minimal triples of its $B$ part. This is finite by Dickson's lemma, also with infinity by splitting into finitely many patterns of infinite coordinates. Every triple dominates some minimum. The set $P$ is effective. Minimality is a Presburger formula, so enumerate solutions, checking after each whether any solution remains.

**Bound on the number of factors.** Keep the first and last $B$ factors. Keep also a witness to the global maximum. It is an internal maximum of a single factor, an exterior run, or a sum across a single unary gap between two consecutive $B$ factors. Thus at most four $B$ factors must stay fixed, along with the gaps giving the selected maximum and both exterior gaps. This also works for an infinite maximum, since the product here is finite.

Replace every other $B$ triple by a dominated minimum and every unprotected gap by zero. The recorded prefix and suffix and a witness to the maximum survive, and no run increases. In a stretch of unprotected factors between two protected ones all gaps are now zero. If a minimum occurs twice, keep the first copy and delete through the second. The new join has the same boundary lengths as the former join after the second copy. No protected witness is lost. Iterate until each such stretch has length at most $|P|$. The product therefore has an equivalent expression with at most $4+3|P|$ factors of type $B$ and unary gaps from $U(T)$. All replacements are genuine finite products from $X$. Conversely all products within this bound are allowed. A bounded existential Presburger formula now computes the entire finite product set. Take closure as above for the closed star.

This proves decidability for the full expression syntax, not only for guarded intersections of projected regular languages. The example separates two base hypotheses. It is not an impossibility result for deriving the same hierarchy from some other base.

## Boundary of this simplification

One might ask only for a rule on the three pieces of information $(e,s,t)$ that accepts every actual $H\le_{\mathcal C} z$ and accepts only when $H\le_{\mathcal C}HzH$, with $H^2=H$ and $\pi(H)=\pi(z)=e$ as before. This apparent relaxation already determines the exact sandwich. Apply the rule instead to $H$ and $Y=HzH$, with data $(e,s,sts)$. The necessary and sufficient bounds now agree because $HYH=Y$. The reduction just replaces the acceptance sets $D_{s,t}$ by $D_{s,sts}$ and therefore preserves closedness and expression effectivity. The assertion concerns a uniform rule on these data. It does not apply to algorithms retaining more information about the words.

Here is a quotienting lattice for which even such a rule is impossible. Again use $a,b,c$. For each $n\ge0$ let $K_n$ require that at no occurrence of $c$ does the preceding prefix, after erasing all earlier $c$'s, have suffix $ba^n$. These are regular tests. Generate a lattice with constants by all two-sided word quotients of these languages. Every generating condition, including each quotient, is preserved by deleting any $c$ from the tested word. Consequently every morphism with all fibres in the lattice erases $c$.

Write $w=ba^\omega$, $H=w^\omega$, and for positive integers $n$ put
$$
 Z_n=b a^n c a^{\omega-n} w^{\omega-1},
 \qquad a^{\omega-n}=\lim_{k\to\infty} a^{k!-n}.
$$
These powers exist by ultimate periodicity in each finite monoid. Erasing $c$ gives exactly $H$. All admissible projections therefore have the same fixed value $e$ on $H$ and every $Z_n$. But $H\le_{\mathcal C}H Z_n H$ fails by $K_n$.

Pass to a subsequence with $n\to\infty$ and $Z_n\to Z$. For any fixed $k$ and any word contexts $u,v$, the test $K_k$ has the same truth value at $uHv$ and $uHZ_nHv$ for $n>k$. Indeed all occurrences of $c$ in the contexts see the same preceding erased words. The only additional $c$ sees the internal $b$ followed by precisely $n$ letters $a$. This reasoning may be applied on finite approximants of the displayed products and then passed to the limit. Thus $H,H Z H$ agree on all the generating quotients, and the sandwich passes. Every finite $\gamma$ eventually has identical values on $Z_n$ and $Z$ on that subsequence. No rule on $(e,s,t)$ is possible, even without an effectivity requirement. This obstruction to further compression does not assert undecidability for the lattice.
