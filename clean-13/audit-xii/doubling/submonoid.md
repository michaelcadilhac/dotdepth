# Paperman XII · Submonoids and attachment by doubling

Research report for [§3 of Paperman XII](../../paperman-xii.tex), source MD5 `71fe85f09e5f79200575b19c2deb89cb`. The comparison starts from the [previous doubling argument](search.md). This report is separate from the manuscript.

## Decision

Use the profinite factorization lemma for **a submonoid containing every generator that divides the specified element**. This is the arbitrary-submonoid alternative written as a hypothesis. Membership throughout the application means exactly that each permitted list can be attached in the specified finite class. There is no ideal to add and then exclude.

Keep the lemma independent of ranks. Immediately afterwards prove the short rank calculation below. This puts the argument about exterior contexts before the application. At the final merge one has already established strict descent. Only the failure of the joint list of flanks remains to be proved.

For the main proof below I use the local choice of a failing factor. It needs a single minimum over old multiplicities. The numerical result follows immediately, with no need for a name for the minimum rank. The alternative global choice is given after the proof.

## Complete argument

### 1. Profinite factorization

Let $H$ be a profinite monoid with a countable separating family of continuous morphisms into finite monoids. Write $\lambda_j$ for the product of the first $j$. Let $G\subseteq H$ contain the unit, be closed under limits and satisfy $H=\overline{G^*}$. Let $R$ take nonempty subsets of a finite monoid $K$ as values, with $R(ab)=R(a)R(b)$ and memberships closed under limits.

We use finite transfer. For a map $E$ to subsets of a finite set with memberships closed under limits, and for any $x$, we have $E(z)\subseteq E(x)$ on $[x]_{\lambda_m}$ for all sufficiently large $m$. Otherwise some excluded value persists along a sequence tending to $x$.

**Profinite factorization lemma.** Let $B$ be a submonoid of $H$ and $x\notin B$. Suppose every generator dividing $x$ belongs to $B$. There exists an idempotent $h\in H$ such that for every $q$ some factor $y\notin B$ of $x$ has a factor $d\in B$ satisfying

$$
 \lambda_q(y)=\lambda_q(d)=\lambda_q(h),
 \qquad R(y)\subseteq R(dhd).
$$

Here $R(dhd)=R(d)R(h)R(d)$. No assumption on limits in $B$ is made.

**Proof.** Fix $j$. Among the factors of $x$ outside $B$ choose one that is a limit of products of generators with the least possible uniform bound on Simon height for $\lambda_j$. Such a bound exists by classical Simon on the finite alphabet $\lambda_j(G)$, with the actual generators retained at the leaves. The approximating products need neither divide $x$ nor lie outside $B$.

Fix the root kind on a subsequence. A leaf gives a limiting generator dividing $x$, hence in $B$. At a binary root extract both limits. Each divides $x$ and belongs to $B$ by minimality, a contradiction.

Otherwise fix the common idempotent $\lambda_j$-image of the children. To use one end twice we need comparable values at the two limiting ends. Associate to each child product $c$ the chain

$$
 \left\{\bigcup_{\lambda_i(t)=\lambda_i(c)}R(t)\ \middle|\ i\ge 1\right\}.
$$

There are finitely many chains. If $c_k\to a$, the chain of $c_k$ eventually contains $R(a)$. Indeed take $i$ for transfer at $a$. Eventually the indicated class contains $a$ and its union equals $R(a)$.

Partition the children into as few consecutive pieces as possible with matching end chains in each piece. Two pieces with the same end chain could be joined across all intervening pieces. Thus the number of pieces is bounded. On a subsequence fix that number and the lengths truncated at three. Take simultaneous limits of the ends and nonempty interiors.

Some limiting piece $y_j$ lies outside $B$ since their product does. Its end limits are factors of $x$ approximable at smaller height, hence in $B$. This excludes lengths one and two. Both limiting end values eventually belong to the same chain. With $d_j$ the end with larger value and $z_j$ the interior limit, multiplicativity gives

$$
 R(y_j)\subseteq R(d_j)R(z_j)R(d_j).
$$

As $j$ increases, extract $d_j\to h$. All three elements have the same idempotent $\lambda_j$-image, so $h^2=h$ and $y_j,z_j\to h$. Transfer gives $R(z_j)\subseteq R(h)$ eventually. For each $q$ take a sufficiently late pair $y_j,d_j$. This proves the lemma.

Product closure is used **after** extraction of the limiting pieces. No membership or nonmembership in $B$ is passed to a limit.

### 2. The rank calculation

For a nonempty subset $A$ of $K$ define

$$
 \rho(A)=\max_{A=XZY}|Z|,
$$

using setwise products of nonempty subsets. Then $1\le\rho(A)\le |K|$, and $\rho(LAT)\ge\rho(A)$ by absorption of the exterior sets. Thus $\rho(R(d))\le\rho(R(x))$ whenever $d$ divides $x$.

**Rank under a replacement.** Take $m$ for transfer of $R$ at $x$. If $d$ divides $x$ and $\lambda_m(dhd)=\lambda_m(d)$, then

$$
 R(dhd)\nsubseteq R(d)
 \quad\Longrightarrow\quad
 \rho(R(d))<\rho(R(x)).
$$

Write $x=adb$ and $R(d)=XZY$ with $|Z|=\rho(R(d))$. Replacing $d$ by $dhd$ leaves the finite image unchanged. Hence

$$
 \begin{aligned}
 R(x)
 &=R(a)\bigl(R(d)\cup R(dhd)\bigr)R(b)\\
 &=R(a)X\bigl(Z\cup ZYR(h)XZ\bigr)YR(b).
 \end{aligned}
$$

The first equality uses transfer at $x$ on $a(dhd)b$. The middle in the second strictly contains $Z$, since equality would imply $R(dhd)\subseteq R(d)$. This proves the claim without cancellation or commutativity.

In particular, for each $q$ the $y,d$ of the lemma may be chosen so that

$$
 R(y)\nsubseteq R(d) \quad\Longrightarrow\quad
 \rho(R(d))<\rho(R(x)).
 \tag{1}
$$

Indeed apply the lemma at precision $\max(q,m)$, keeping the same $h$. The common image is idempotent, so $\lambda_m(dhd)=\lambda_m(d)$. Use $R(y)\subseteq R(dhd)$. This consequence leaves the profinite lemma itself free of numerical hypotheses.

### 3. Simultaneous attachment

Use the generation rules of §2. For every normalized tree $U$ with singleton root block, take

$$
 H=\{(s,v)\in K_U\times\widehat{A^*}:s\in D_U(v)\},\qquad
 \lambda_j(s,v)=(s,\eta_j(v)).
$$

This is a profinite monoid by products and limits. Take for $G$ the unit, diagonal letters and actual merge outputs with their sources. They contain their limits by fixing the generator kind, positions and finite labellings on a subsequence, then taking simultaneous limits of witnesses. We have $H=\overline{G^*}$ by leastness, stopping derivations at each merge into $U$ with no restriction on how its premise was derived. Block assembly cannot conclude on $U$.

Fix an ordinary $i$-branch shape $S$ with arbitrary root block. Put $N=|K_S|$, $C=N2^N$. For $1\le n\le C$ a failure at $u$ means that for some $U$ as above with no root copy of $S$ and to which $S$ may be added, and some $t\in D_U(u)$, the following inclusion fails.

$$
 \{t\}\times D_S(\uparrow_i u)^n\subseteq D_{U+nS}(u).
 \tag{2}
$$

Lists are ordered, with repetitions allowed. Other shapes may be at their bounds.

**Doubling.** If $2n\le C$, a failure at $u_0$ for $n$ gives a failure at a factor $p$ of $u_0$ for $2n$ with

$$
 \rho(D_S(\uparrow_i p))<\rho(D_S(\uparrow_i u_0)).
$$

The witnessing old tree and labelling may change.

**Consequence.** A failure for $1\le n\le N$ would give $N$ strict decreases since $2^N n\le C$. This is impossible in $\{1,\ldots,N\}$. For $n=N$ the last length equals $C$. For $N=1$ even one decrease is impossible.

If the original tree already has $r<N$ root copies of $S$, detach them. Their labellings are permitted at the same word. Use (2) for $r+1$ entries to reattach them jointly with the requested new one, restoring the positions with their labels. Thus attachment holds at the prescribed word with the original labelling intact. Completeness follows as in §2.

### 4. Proof of doubling

Among failures at length $n$ on word factors $u$ of $u_0$, choose one with witness $U,t$ minimizing the sum of unused multiplicities of the distinct shapes already present at the root of $U$. This is a nonempty choice over nonnegative integers. By splitting and absorption, $\rho(D_S(\uparrow_i u))\le \rho(D_S(\uparrow_i u_0))$.

**Generator factors.** Every generator dividing $x=(t,u)$ admits attachment of $n$ copies at its exact source.

- At the unit start with $2n$ unit flanks and merge successive pairs around the requested entries at $\varepsilon$.
- For a letter $c$, split each entry at $\varepsilon c\varepsilon$. Apply the unit construction to the two lists and multiply around the diagonal letter.
- An old merge duplicates an existing shape different from $S$. Its premise is legal, its source divides $u_0$, and its sum of unused multiplicities is smaller by one. By minimality append the list to this premise at its exact source. Repeat the old merge, retaining the new entries.

Both merge arguments use the derived rule at an idempotent word. The augmented premise need not itself be idempotent. No other shape needs spare capacity.

**The submonoid.** Choose $m$ for transfer of $D_{U+nS}$ at $u$. In $H$ take precisely

$$
 B=\{(s,v)\in H:\{s\}\times D_S(\uparrow_i v)^n
                     \subseteq D_{U+nS}([v]_{\eta_m})\}.
 \tag{3}
$$

Every list may use its own witness word in the finite class. Within a list all entries must occur together. The unit belongs by the preceding argument. For a product, split the requested entries at the cut. Each of the two resulting lists has a joint witness on its side. Multiplying the witnesses proves closure. The splitting identity here applies to arbitrary root blocks of $S$.

By transfer $x\notin B$, while every generator dividing $x$ lies in $B$. Apply the lemma and (1) with $(s,v)\mapsto D_S(\uparrow_i v)$. This map respects products by splitting at the empty word, has closed memberships by §2 and is nonempty by diagonals.

**Strict descent.** Obtain the idempotent $h=(s,w)$ first. Choose $q\ge m$ for transfer of $D_{U+2nS}$ at $w$. Take the pair promised at that precision, with (1),

$$
 y=(s,v)\notin B,\qquad d=(s,p)\in B.
$$

All three old labellings agree because $\lambda_q$ records them in full. The words $v,p,w$ agree under $\eta_m$. Also $p$ divides $v$, which divides $u$. Put $F=D_S(\uparrow_i p)$ and $E=D_S(\uparrow_i w)$. We have

$$
 D_S(\uparrow_i v)\subseteq FEF,\qquad
 D_{U+2nS}(p)\subseteq D_{U+2nS}(w).
$$

Take a list $(m_1,\ldots,m_n)$ witnessing $y\notin B$. It lies outside $F^n$ since $d\in B$ would otherwise supply it in the same class. Thus $R(y)\nsubseteq R(d)$ for the map in the lemma, and (1) gives the required strict decrease. In the application there is no separate transfer of permission at $w$.

**The missing flanks.** Write $m_j=a_j\delta_j e_j$ with $a_j,e_j\in F$ and $\delta_j\in E$. Then

$$
 (s,a_1,e_1,\ldots,a_n,e_n)\notin D_{U+2nS}(p).
$$

Indeed membership would transfer this entire labelling to $w$. Merge the pairs there in order around their respective $\delta_j$, preserving $s$, completed entries and untouched pairs. This gives $(s,m_1,\ldots,m_n)$ at $w\in[v]_{\eta_m}$, contradicting the choice of the list. As $s\in D_U(p)$ and all flanks belong to $F$, this proves exact failure at $p$ for $2n$.

This order separates the choices. The submonoid uses one fixed precision. The idempotent precedes the precision needed to transfer the joint premise. The rank consequence is uniform at any requested precision, by taking a finer one internally.

## Verification of the other formulations

### The generator alternative and the role of marks

For any submonoid $B$ and $x\notin B$, either a generator outside $B$ divides $x$ or the idempotent conclusion holds. This is the local hypothesis above, in disjunctive form. The alternatives need not be exclusive. Without any generator condition the idempotent conclusion can fail. Take $H=G=\{0,1\}$ under multiplication, $B=\{1\}$, $x=0$, identity coordinates and constant $R=\{1\}$. Equal images would force $y=d$.

The local hypothesis is genuinely weaker at a given input. In the free profinite monoid on $a,b$ take $G=\{\varepsilon,a,b\}$, $B=a^*$ consisting only of finite powers, and $x=a^\omega$. The occurrence morphism excludes $b$ as a factor and truncated lengths exclude $x$ from $B$. Every generator factor belongs to $B$, although $b\notin B$.

A version using $G\subseteq B$ can recover the local result by adjoining all nonfactors of $x$ to $B$. A nonfactor stays a nonfactor under multiplication on either side. The extension is proper, contains $G$ and leaves membership unchanged on every factor used. Alternatively take the submonoid generated by $B\cup G$. Each generator in a product representing a factor of $x$ already divides $x$, so this also leaves membership unchanged there.

One can even drop $x$ in the global version and start with any proper $B$ containing $G$. Apply the local theorem at any element outside $B$. Conversely apply this unpointed version to the extension by nonfactors. Its excluded $y$ then divides $x$. Moving $x$ out of the theorem costs an extra clause in the application.

For a marking on the factors of $x$ satisfying the earlier hypotheses, all elements of $H$ other than the marked factors form a proper submonoid containing $G$. Indeed a marked product would have a marked factor. This recovers the marked conclusion, even when $x$ itself is unmarked. Conversely, mark precisely the factors of $x$ outside $B$ under the local hypothesis. Thus the statements have the same mathematical force. Merely taking the unmarked factors themselves as a submonoid would be unjustified, since their product need not divide $x$.

The sequential formulation is equivalent. Take $q=j$ to obtain $y_j,d_j\to h$, or take a late pair for each $q$. The idempotent also divides $x$ by extracting limiting contexts of $y_j$. Neither this extra property nor a closedness assumption on $B$ is needed. In fact a closed $B$ containing $G$ would equal $H$.

### Global minimization and the ideal

Fix $S$ and a length admitting at least one failure. If the minimum in the question is denoted by $r_n$, local doubling applied to a minimum-rank failure gives immediately

$$
 r_{2n}\ \text{exists},\qquad r_{2n}<r_n\qquad(2n\le C).
$$

There is also a direct global proof. Choose a failure minimizing rank first, then the unused multiplicity sum. Any generator factor has rank at most $r_n$. A failed attachment to its old merge premise would contradict the first minimum if its rank were smaller and the second if equal. This suffices for the local generator hypothesis with exactly (3). The rest of the proof gives $r_{2n}\le\rho(F)<r_n$.

If one insists that $G\subseteq B$, enlarge (3) by all pairs $(s,v)$ with $\rho(D_S(\uparrow_i v))>r_n$. This set, possibly empty, is stable under multiplication on either side by absorption. Its union with (3) is therefore a submonoid. All generators of rank at most $r_n$ pass the same exact premise argument, even at unrelated sources. The others are included by the extra clause. No factor of the chosen $x$ can meet that clause, so $x$ remains excluded and membership at $d$ implies (3). This proves the proposed ideal argument.

Without the extra clause, global minimization alone does not establish the premise step at a generator of higher rank. Such a failure need contradict neither minimum. The local generator hypothesis avoids that obligation altogether.

The arbitrary-submonoid alternative also allows a proof with no initial minimization. Start at the given failure and form (3). A generator factor outside $B$ cannot be the unit or a letter. Its missing list fails at the exact old merge premise, since otherwise the derived merge would restore it. Restart there with fresh transfer precision. Each restart duplicates a present old shape within its bound, so only finitely many are possible. All new words are factors and rank cannot rise. The initial local minimum expresses this same finite descent once, before choosing a precision.

### Applications and effectivity

- In §2 the bound is imposed separately on each shape. The detachment and reattachment argument preserves the old labelling and root word even if unrelated shapes are full. No free duplication is used.
- In §4 retain $H=\overline{G^*}$ for every singleton root block and the separate induction on unused multiplicities for spellings. Formal merges still have an idempotent premise. At the comparison word $z$ the $j$ and optional $(j-1)$ branches are fresh. Lower branches have been deduplicated by labelling. Each added copy starts below its own $N$.
- In §6 the sequence argument deletes a whole level before adding its replacement at $x$. The other use attaches a permitted branch to a singleton at $u$. Both are within scope.
- The minima, submonoid, transfer precisions and Simon argument are used only for correctness. There is no new test, recursive call or effectiveness assumption. The general bounded-depth theorem of the current §3 is stronger in a different direction and has no other use in XII.

## Cost and independent reviews

| Approach | What changes before the decisive merge | Relative length |
|---|---|---|
| A · Marked factors | Local product condition and translation between marks and a missing list | Reference |
| B · Generator alternative | Either exclude the first alternative or restart with a new precision | Comparable, possibly a few lines shorter |
| C · Global minimum with ideal | Check stability on both sides and why the added elements cannot occur on the relevant factors | A few lines more at equal detail |
| D · Local generator hypothesis | Membership is always (3). Check exactly the generator factors. | Comparable to A |
| E · Proper submonoid with no specified $x$ | Extend by nonfactors and recover divisibility of $y$ | One or two extra checks |

Matched TeXcount estimates on compact proof fragments including the toolbox put all routes near 800 prose words for §3, with about eight principal displays. The current manuscript has 840 prose words and ten displays by the same counter. The estimates are not typeset page counts. Neither reader saw a substantial length advantage. With formulas included, the readers estimated roughly 1,200–1,250 whitespace-separated tokens for A and differences mostly within 5–10%. In particular, the slight saving from a restart is purchased by returning to the choice of precision.

**At the merge.** The same joint premise is indispensable in all five versions. At step $j$ the derived rule needs an idempotent word $w$, the permission of $\delta_j$ there, and one generated labelling at $w$ with $2n-j+1$ new entries,

$$
 (s,m_1,\ldots,m_{j-1},a_j,e_j,\ldots,a_n,e_n).
$$

Only the initial tuple transfers from $p$. The common finite class of $w,v$ and the exclusion of the completed list with the same $s$ close the contradiction. Proving (1) before the application leaves no rank or exterior-context calculation outstanding at that point. The earlier proof of doubling can also use this improvement independently of the choice of submonoid language.

**Auditors.** Both obtained independent arguments from the statements before seeing the proposed derivations. Both verified A–E, both the original context argument and the replacement at $p$, the separate rank calculation, both minimum choices, the order of transfer and the downstream scope. No mathematical gap remained.

**Student.** Preferred D with the global lexicographic choice, finite precision and the rank calculation before the application. The global choice avoids returning to the initial word. The student would name $r_n$ only if comparing global minima in the statement itself.

**Argument reviewer.** Preferred D with the local minimum, finite precision and (1) stated separately. This choice establishes the generator hypothesis directly, keeps the lemma independent of rank and avoids any partial numerical sequence. The reviewer emphasized explaining comparable limiting ends by the need to use the same end twice.

**Decision.** Use D and the local choice. The single local minimum proves the stronger factor statement and the numerical result together. If the numerical version is wanted in the note, one can simply say that the new failure has smaller rank than every failure of the original length by starting at one of least rank. No extra symbol is required.

The installed TCS-writer profiles were ten independent `tcs_searcher` instances, including one assigned specifically to the arbitrary-submonoid alternative, and two `tcs_auditor` instances on GPT-6.3 Astra at Max. Independent `tcs_student` and `tcs_argument` readers used GPT-6.3 Astra at Extra High. They read the same source extracts and alternative arguments, with no exchange of verdicts. The baseline extract included explanatory comments on the previous doubling proof. No profile substitutions were made. The manuscript was unchanged.

