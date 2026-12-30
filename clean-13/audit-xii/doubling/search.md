# Paperman XII · Attachment by doubling

Research report on §3 of [the current source](../../paperman-xii.tex), MD5 `71fe85f09e5f79200575b19c2deb89cb`. The three small edits since the proposal's baseline are compatible with all four proofs.

| | I · Current §3 | II · Doubling | III · Reorganized §3 | IV · One minimum |
|---|---|---|---|---|
| Mathematical verdict | Valid | Valid, including the supplied version | Valid | Valid with the minimum restricted to eligible failures |
| What can be finished early | General factorization theorem | Entire count and application to §2 | Old-tree induction and finite calculation | Application of the strengthened bound |
| At the merge | Depth witness, eligibility, exact descending hypothesis | One missing list and its flanks | Same two witnesses as I, simpler eligibility check | One missing list, eligibility and minimality |
| Profinite tool | Bounded depth | Marked factors | Bounded depth | Marked factors |
| Reconstruction | Hardest to track | **Preferred** | Easier ordering | Shortest, more bookkeeping |
| Whole §3, approximate text words / displays | 840 / 10 | 810–870 / 8–9 | 860 / 11 | 760–820 / 8 |

The first count is TeXcount on the source. The others use matched passages and replacement fragments at expert-note density, including the toolbox. Differences of a few dozen words are inconclusive. No page count is inferred.

**Recommendation.** Use II, with the shorter choice of a failing factor and the direct proof of Marked factors. The important change is what one has to prove at the idempotent. In I the reader must locate the hypothesis supplying an exact joint premise of length $2n$ and check its eligibility. In II the absence of precisely that premise is the conclusion. The cost of doubling has already been accounted for when this argument starts.

The student and the progression reviewer independently chose II. The student preferred a numerical statement of doubling. The progression reviewer preferred reading the equations backwards. I would use the numerical statement in XII because it says in one inequality what improves at the next failure. The backward version below saves a name if preferred. The architecture reviewer found IV the shortest to reconstruct from statements alone. Both auditors cleared all four routes.

## Recommended order and proof

1. Finite transfer and Marked factors, proved directly from classical Simon.
2. The graph of generation and its generators, for every tree with singleton root block.
3. Simultaneous attachment and failure. Explain the finite count, state doubling, and finish §2 immediately.
4. Prove doubling. Exclude the generators, mark factors at one precision, force the missing flanks, then restore the outer contexts.

### 1. Marked factors

Use the cumulative separating finite coordinates $\lambda_j$ of §3 on a profinite monoid $H$. Let $G$ contain the unit, be closed under limits and satisfy $H=\overline{G^*}$. Suppose $R$ takes nonempty subsets of a finite monoid as values, respects products and has memberships closed under limits. Finite transfer says that, for each $a$, $R(b)\subseteq R(a)$ throughout $[a]_{\lambda_j}$ for all sufficiently large $j$. Otherwise one excluded element persists along a sequence tending to $a$.

**Lemma.** Mark a nonempty subset of the factors of $x\in H$. No generator is marked, and if $ab$ is marked then $a$ or $b$ is marked. There exists $h=h^2$ such that for every $q$ some marked factor $y$ of $x$ and some unmarked factor $d$ of $y$ satisfy
\[
 y,d\in[h]_{\lambda_q},\qquad R(y)\subseteq R(d)R(h)R(d).
\]

**Proof.** Fix $j$. Among marked factors take one that is a limit of products of generators with the least possible uniform bound on Simon height for $\lambda_j$. Such a bound exists by Simon on the finite alphabet of generator images. The approximants need neither be marked nor be factors of $x$. Fix the root kind on a subsequence. Leaves contradict closure of $G$. At a binary root one of the two limiting factors would be marked at smaller height.

Otherwise fix the common idempotent image of the children. Associate to each child $b$ the chain
\[
 \left\{\bigcup_{\lambda_i(t)=\lambda_i(b)} R(t)\ \middle|\ i\ge1\right\}.
\]
There are finitely many chains. If $b_k\to a$, the chain of $b_k$ eventually contains $R(a)$ by transfer at $a$ and agreement at the chosen coordinate.

Partition the children into as few consecutive pieces as possible with matching end chains in each piece. Two pieces with the same end chain could be joined across everything between them. Thus the number of pieces is bounded. Fix this number and the lengths truncated at three on a subsequence. Take simultaneous limits of ends and nonempty interiors.

The product of the limiting pieces is marked, so some limiting piece $y_j$ is marked. It may differ from the initial minimizing factor. Its end limits are factors of $x$ obtained at smaller height and hence unmarked. This excludes lengths one and two. Both end values eventually occur in the same chain. Taking the end $d_j$ with the larger value and writing $z_j$ for the middle limit gives
\[
 R(y_j)\subseteq R(d_j)R(z_j)R(d_j).
\]
Along a subsequence $d_j\to h$. The three elements $d_j,z_j,y_j$ agree under $\lambda_j$ with an idempotent image. Hence $h^2=h$ and $z_j,y_j\to h$. Transfer gives $R(z_j)\subseteq R(h)$ eventually. For each $q$ take a sufficiently late pair. This proves the lemma.

The proof never passes a mark to a limit. The factor carrying the mark is selected **after** taking limits by using the product condition. The idempotent precedes the choice of $q$.

The current profinite theorem also gives the lemma by selecting a marked factor of least depth for each $\lambda_j$. Binary decompositions are impossible and the two ends are unmarked, giving the same last paragraph. This route preserves the independent uniform-depth result. The direct route drops that result and the second minimization over depth. It still needs the chains and bounded partition. The toolbox alone is roughly the same length either way if only one theorem is printed. No later argument in XII needs the general depth statement.

### 2. Generation

Retain the manuscript's description for every normalized $U$ with singleton root block,
\[
 H=\{(s,v):s\in D_U(v)\},\qquad \lambda_j(s,v)=(s,\eta_j(v)).
\]
Take the unit, diagonal letters and actual merge outputs paired with their sources for $G$. Freeze the generator kind, branch positions and finite labels on a subsequence, then take limits of witnesses. This gives closure of $G$. Stopping each derivation at merges into $U$ gives $H=\overline{G^*}$ by leastness. Block assembly cannot conclude on $U$. Section 4 uses this equality independently.

### 3. Doubling and its consequence

Fix $S$, $N=|K_S|$, $C=N2^N$. A failure at $u$ for $n$ means that for some eligible $U$ with singleton root block and no root copy of $S$, some $t\in D_U(u)$ fails
\[
 \{t\}\times D_S(\uparrow_i u)^n\subseteq D_{U+nS}(u).
\]
Lists are ordered and allow repetitions. The witnessing $U,t$ may change. Other branches may be at capacity. The root block of $S$ is arbitrary.

Multiplication by outside sets can erase a strict enlargement. For example, in $\{0,1\}$ with zero, multiplying by $\{0\}$ identifies $\{1\}$ and $\{0,1\}$. Count instead the largest possible middle in a setwise factorization into nonempty subsets of $K_S$,
\[
 \rho(A)=\max_{A=XZY}|Z|.
\]
Then $1\le\rho(A)\le N$ and $\rho(LAR')\ge\rho(A)$ by absorption into $X,Y$. If $FBF\nsubseteq F$, then $\rho(F\cup FBF)>\rho(F)$. Indeed for a maximizing $F=XZY$,
\[
 F\cup FBF=X(Z\cup ZYBXZ)Y.
\]
Equality of the new and old middles would imply $FBF\subseteq F$. This uses neither cancellation nor commutativity.

**Doubling.** If $2n\le C$, a failure at $u$ for $n$ gives a failure at a factor $p$ for $2n$ with
\[
 \rho(D_S(\uparrow_i p))<\rho(D_S(\uparrow_i u)).
\]

A failure for $1\le n\le N$ would allow $N$ doublings, impossible since the rank has only $N$ positive values. The last output length is $2^N n\le C$, with equality at $n=N$. For $N=1$ the first decrease is already impossible. Detach the $r<N$ copies of $S$ from the given tree, then reattach their labels and the requested label together at the given word using $n=r+1$. Restore their positions with their labels. This proves the full rule of §2.

**Without naming the rank.** State instead that the next failure satisfies $D_S(\uparrow_i u)=L(F\cup FBF)R'$ with $F=D_S(\uparrow_i p)$ and $FBF\nsubseteq F$. Read the $N$ identities backwards starting with the last set between identity singletons. Each $F=XZY$ makes the preceding set $(LX)(Z\cup ZYBXZ)(YR')$. The middle gains at least one element at each step, starting nonempty. This is exactly the same finite argument. Only one version belongs in the note.

### 4. Proof of doubling

It suffices to prove the assertion at any failing factor of $u$ for $n$. Splitting at the empty word and absorbing the two exterior sets give the conclusion at $u$. Choose such a factor, again called $u$, and a witnessing $U,t$ minimizing the sum of unused multiplicities of the distinct branch shapes present at the root of $U$. This is a minimum of nonnegative integers. The proposal's choice of maximum root degree with fixed shapes and root level works too. The reduction allows both transfer conditions below to be imposed at one word.

**Generators.** Every generator factor of $(t,u)$ admits attachment of $n$ copies at its own word. At the unit merge $2n$ unit flanks around the requested entries. At a diagonal letter $c$ split at $\varepsilon c\varepsilon$ and use the unit construction on both lists. A merge into $U$ uses one extra copy of an existing shape different from $S$. Its source is a word factor of $u$, and its premise decreases the sum by one. Thus append the list there by minimality and repeat the old merge using the derived rule at that idempotent. A full shape cannot supply an illegal premise. No room is required on any untouched shape.

**Marking.** Take $m$ for transfer at $u$ of both $D_{U+nS}$ and the permitted labellings of $S$. Mark a factor $(s,v)$ of $(t,u)$ in $H$ if
\[
 \exists\,\mathbf m\in D_S(\uparrow_i v)^n
 \quad (s,\mathbf m)\notin D_{U+nS}([v]_{\eta_m}).
\]
Then $(t,u)$ is marked and generator factors are unmarked. Two unmarked factors have unmarked product whenever it is a factor. Split the requested list entrywise, realize each resulting list jointly at a word in its finite class and multiply. Each list may use its own word. The second splitting identity of §2 works for every root block of $S$.

**Missing flanks.** Apply Marked factors with $(s,v)\mapsto D_S(\uparrow_i v)$, multiplicative by splitting and nonempty by diagonals, with memberships closed under limits. At the resulting idempotent $(s,w)$ choose $q\ge m$ for transfer at $w$ of $D_{U+2nS}$ and the permitted labellings. Take the marked $(s,v)$ and unmarked $(s,p)$ supplied at this precision. The coordinates record the whole old $s$. The three words agree under $\eta_m$. With $F=D_S(\uparrow_i p)$ and $B=D_S(\uparrow_i w)$,
\[
 D_S(\uparrow_i v)\subseteq FBF,\qquad F\subseteq B=BB,\qquad
 D_{U+2nS}(p)\subseteq D_{U+2nS}(w).
\]
Here $BB=B$ follows from $w^2=w$. A missing list $\mathbf m$ at $(s,v)$ lies outside $F^n$, since otherwise the unmarked $(s,p)$ would supply it in the same finite class. Thus $FBF\nsubseteq F$.

Write $m_j=a_j\delta_j e_j$ with $a_j,e_j\in F$ and $\delta_j\in B$. Necessarily
\[
 (s,a_1,e_1,\ldots,a_n,e_n)\notin D_{U+2nS}(p).
\]
Indeed this one joint premise would transfer to $w$. Merge the pairs there around their respective $\delta_j$ by the derived rule, keeping $s$ and every unused flank. The result at $w$ contradicts the mark at $v$. This proves exact failure at $p$ for $2n$.

**Restoring the contexts.** Write $u=\ell vr$. Since $\ell wr\in[u]_{\eta_m}$, splitting and transfer at $u$ give
\[
 D_S(\uparrow_i u)
 \subseteq D_S(\uparrow_i\ell)(F\cup FBF)D_S(\uparrow_i r)
 \subseteq D_S(\uparrow_i(\ell wr))
 \subseteq D_S(\uparrow_i u).
\]
All inclusions are equalities. The finite calculation gives the strict decrease, completing the proof.

In the supplied version the selected failing factor is called $y$. Transfer of $D_{U+nS}$ at $y$ starts the marking and transfer of permission at the original $u$ closes this display. Both uses are valid.

## Alternatives and reconstruction checks

**I.** The generator implication is sufficient as stated. At fixed $m$ the smaller-depth end supplies one word $p'$ serving every $n$-list in its class. Its only role at this step is to force strict enlargement. To obtain the exact $2n$ flanks at $p$, one must return to the induction on length, check its domain at $p$, then transfer to $w$. The old-tree induction is outside this implication.

**III.** Define $\rho$ and note $1\le\rho\le N$. State the generator implication. For fixed $U,S$, if every generator admits simultaneous attachment for all $n$ with $n2^{\rho(D_S(\uparrow_i u))}\le C$ at its word $u$, every pair of $H$ does. Next prove the tree application immediately by induction on unused old multiplicities. Then prove the two inequalities for multiplication and strict enlargement and prove the implication by descending $n$, retaining the current depth and common witness. The strict decrease gives $(2n)2^{\rho(F)}\le n2^{\rho(D_S(\uparrow_i u))}\le C$. This lets the reader finish the old-tree induction early. The distinction between the two witnesses in I remains.

**IV.** Among exact failures satisfying $n2^{\rho(D_S(\uparrow_i u))}\le C$, minimize $C-n$ plus unused multiplicities of present old shapes. The condition passes to factors and implies $2n\le C$. An old merge premise drops the sum by one. Use the marking of II, restoring the contexts before the final merge. Strict rank decrease makes $2n$ eligible at $p$, dropping the sum by $n$ on the same $U$. Minimality now supplies the exact joint premise at $p$. This is the shortest route. The eligibility test and the minimum are both needed at the last step.

**II.** The two facts at the end are distinct. At length $n$, unmarkedness excludes a proposed list from $F^n$ by a witness somewhere in the finite class. At length $2n$, the contradiction excludes a single joint tuple at $p$ itself. No descending hypothesis is invoked. Minimizing unused old multiplicities has already finished its job in the generator check. The reader need only recall $2n\le C$ to form the premise.

## Downstream checks and review record

- §4 still needs $H=\overline{G^*}$ at arbitrary singleton-root trees, the primitive idempotent premise in formal merges, and the induction on unused multiplicities for spelling. At the comparison word $z$, the $j$ and optional $(j-1)$ branches are fresh. Lower branches were deduplicated by labelling. Each addition starts below its own $N$ and preserves everything already generated at $z$.
- In §6, *Sequences of higher trees* deletes all branches at each replaced level before attaching one at $x$. In *Proof of the claim* the branch permitted at $u$ is attached to a singleton there. Neither use requires extra space on any other shape.
- The cap, primitive rules, decision procedures and effectiveness assumptions are unchanged. The stronger numerical eligibility statement of I also follows by iterating doubling as many times as the initial rank. No later use requires stating it. If integrated, keep the simultaneous inclusion, retire the bound and common-witness displays and retain the §4 generator reference. No mathematical issue remains open in the checked scope.

The installed TCS-writer profiles used were ten independent `tcs_searcher` instances and two `tcs_auditor` instances at maximum effort, two `tcs_argument` instances for reconstruction and progression, and one `tcs_student` for the independent reader comparison, the latter three at extra high effort. No profile substitutions. This was a proof search. No manuscript or PDF was changed.
