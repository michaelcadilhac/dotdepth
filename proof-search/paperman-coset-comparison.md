# Paperman III · A finite graph for the level-two comparison

Use the trees, tuple monoids, caps and rooted families of
[Paperman III](../clean-13/paperman-ideals.tex). The construction, cost
bound and counterexample below passed independent proof audit.
Assume until the final counterexample that
$\mathcal C=\mathcal G$, a quotienting Boolean algebra of group languages,
possibly infinite. Thus $\mathcal W_1=\operatorname{Pol}(\mathcal G)$.
We use only the oracle deciding $\mathcal G$-separation of
$\{\varepsilon\}$ from a regular language. A **neutral** word agrees
with $\varepsilon$ on $\mathcal G$. A regular language passes the
neutrality test if its closure contains a neutral word, equivalently if
the oracle answers that separation fails.

**Result.** At level two we can omit the new level-one comparison edge,
even when the middle subtree $S$ is arbitrary. For each idempotent premise
$p$ we compute a finite partial automaton. We want the middle tuple $d$
at a neutral root labeling a loop there. In the ordinary hierarchy the
automaton has one state and the computation reduces to finding the
largest possible alphabet of a root of $p$. For one level-two edge and
$m=|M|$, the work and the sizes and number of oracle queries are polynomial
in $m^{m+1}$ and $|A|$, counting queries on nondeterministic automata
at unit oracle cost.

The point is that the different roots of $p$ can contribute different
occurrences of letters to **one** idempotent root. For a group base the
prefix preceding each occurrence matters. We first describe the largest
set of such occurrences and then show how to compute it.

## Occurrences in an idempotent

Let $\pi$ map $\widehat{A^*}$ onto the compact group $G$ of
$\mathcal G$-classes. One model takes the joint image under the syntactic
morphisms of the languages in $\mathcal G$. These have finite group images
and their fibers belong to $\mathcal G$ by quotient and Boolean closure.
Finite products of these morphisms suffice for all finite observations
below.

For $a\in A$ put
$$
 E_a(v)=\{\pi(l):v=l a r\},\qquad E_a(P)=\bigcup_{v\in P}E_a(v).
$$
For compact $P$ this last set is compact by projection. Membership of
$g$ in $E_a(v)$ is a closed condition on $v$ for fixed $g$. Occurrence
with prefix in a prescribed finite group fiber is a clopen test in
$\mathcal W_1$, given by a marked product with arbitrary suffix.

For $h^2=h$,
$$
 z\le_1 h \quad\Longleftrightarrow\quad
 \pi(z)=1\quad\text{and}\quad E_a(z)\subseteq E_a(h)\quad(a\in A).
 \tag{1}
$$
Necessity follows from the group tests, the one-mark tests and compactness.
For sufficiency, take a marked product over $\mathcal G$ containing $z$
in its closure and a witnessing factorization. Realize the prefix value
before each marked letter in a separate successive copy of $h$. The
copies are neutral, so the prefix values agree with those in $z$.
Cancellation in $G$ recovers every gap value from these prefix values,
the marked letters and the total value. Hence the same marked product
contains $h$ in its closure. The case without marks uses just neutrality.

If $P$ is a nonempty compact subsemigroup of $\widehat{A^*}$, one
idempotent $h\in P$ attains all of $E_a(P)$ for every $a$. For finitely
many desired occurrences take a witness in $P$ for each, power each
witness to $\omega$, multiply the powers, and power again. Powering
retains each occurrence in the first copy and the intervening powers
are neutral. Compactness and the closed conditions above give the
simultaneous assertion. Thus (1) describes the entire union of the
level-one lower sets of the idempotents of $P$.

## Carrying a restriction on roots

To apply the construction inside $S$, allow an auxiliary finite partial
automaton $D$. Its states are distinct right cosets $Jg$ of a closed
subgroup $J$ of $G$. Its edges have the form
$$
                     Jg \xrightarrow{a} Jg\pi(a).
$$
Any such edge can be absent. We need only the finite graph in the
algorithm. Initially take $J=G$ and one state with all letters looping.
Write $i\xrightarrow{v}_D j$ for membership in the closure of the
language of paths from $i$ to $j$. These relations multiply under
concatenation by extension of the finite transition monoid.

For $i=Jg$ a path ends, when defined, at $i\pi(v)$. Indeed this holds
on finite words and each endpoint coset is closed. Its existence is
equivalent to requiring for each $a$ that
$$
  i E_a(v)\subseteq \{\text{states with an outgoing }a\text{-edge}\}.
  \tag{2}
$$
Here the sets on both sides consist of right cosets. A path for $v$
splits at every marked cut $v=l a r$, giving the required edge at
$i\pi(l)$. Conversely, if the path fails, approximate $v$ by finite
words whose paths also fail, using the finite transition monoid. Cut
each just before the first failed letter. Pass to a subsequence with
fixed letter $a$, fixed state $j$ missing the edge, and converging
prefixes and suffixes. The limit gives $v=l a r$ with $i\pi(l)=j$,
violating (2). In particular a neutral word can only label loops.
Also, $z\le_l v$ for $l\ge2$ implies identical path behavior in $D$,
since both words agree on $\mathcal W_1$ and hence have the same total
and occurrence values.

Compute the table
$$
 U_D(T)=\{(i,t,j):\exists v\quad i\xrightarrow{v}_D j,\ t\in D_T(v)\}.
$$
Here $D_T$ always denotes the original rooted family. The automaton
does not enter $K_T$ or the multiplicity bound. Along with this table
return the path languages $L_{i,t,j}$ defined next.

Suppose for each state $i$ we have the actual merge outputs into $T$
whose idempotent roots label loops at $i$. Use states $(i,x)$ with
$x\in K_T$. Follow a letter edge of $D$ multiplying $x$ on the right
by $\operatorname{diag}_T(a)$. At $i$ allow silent steps multiplying $x$
on the right by any of those merge outputs. Let $L_{i,t,j}$ label the
paths from $(i,1)$ to $(j,t)$. Then
$$
 \pi(\{v:i\xrightarrow{v}_D j,\ t\in D_T(v)\})
            =\pi(\overline{L_{i,t,j}}).                         \tag{3}
$$
Indeed, in a finite product of rooted generators, erase the merge factors.
Every such factor along a valid path was a loop and is neutral. Conversely
each silent step lifts to a merge at a witnessing loop root. The graph
of $D_T$ is the closed submonoid generated by the rooted letters and
merges. Restriction to a tuple and a pair of endpoints is clopen, so
the finite products in that restriction are dense there. Taking closures
of the group images proves (3) by compactness. This is the
[erasure argument](paperman-erasing-merges.md) with path endpoints retained.
Reachability gives $U_D(T)$, and the neutrality test on $L_{i,t,j}$
decides whether a neutral root is available for the triple.

## The graph computed from a premise

Let $Q=T^+$ be the tree with the extra position. Suppose $p^2=p$ and
$(i,p,i)\in U_D(Q)$. Use the table and languages already returned for $Q$.
Set
$$
 P=\{v:i\xrightarrow{v}_D i,\ p\in D_Q(v)\},\qquad
 H=\pi(P)=\pi(\overline{L_{i,p,i}}).
$$
This $P$ is a nonempty compact subsemigroup. The compact subsemigroup
$H$ is a subgroup, since positive powers of each member approach its
identity and inverse along the factorial and factorial-minus-one sequences.

Keep each prefix $X=(i,x,j)\in U_D(Q)$ for which some
$(j,c_X,i)\in U_D(Q)$ satisfies $x c_X=p$. Choose finite words
$w_X\in L_{i,x,j}$ and $b_X\in L_{j,c_X,i}$. Give $X$ the state
$H\pi(w_X)$. All root values for $X$ belong to that coset, since
multiplication by the same $\pi(b_X)$ takes all of them into $H$ by
(3) and products. The state of $(i,1,i)$ is $H$. Identify equal states,
using
$$
 H\pi(w_X)=H\pi(w_Y)
 \quad\Longleftrightarrow\quad \pi(w_X b_Y)\in H
 \quad\Longleftrightarrow\quad
 L_{i,p,i}\,w_X b_Y\ \text{passes the neutrality test}.
$$
The last equivalence uses (3) and $H^{-1}=H$.

For each $j\xrightarrow{a}_D j'$ draw an $a$-edge from the state of
$X=(i,x,j)$ to the state of
$X'=(i,x\operatorname{diag}_Q(a),j')$ whenever both are kept.
The target is $H\pi(w_X)\pi(a)$ by products and (3), so this gives a
partial automaton $D'$ of the required form, with distinguished state $H$.

**Claim.** $E_a(P)$ is exactly the union of the source cosets of these
$a$-edges. Given $v=l a r\in P$, marked splitting in $D_Q$ yields
$p=x\operatorname{diag}_Q(a)y$ at that cut. The path for $v$ splits
there as well. Thus the prefixes before and after $a$ are kept and
$\pi(l)$ lies in the indicated source coset. Conversely choose an
$X$-root of group value $\pi(w_X)$ by (3), follow $a$, and append
a root for the chosen completion of $X'$. This gives a member of $P$.
Prepending any member of $P$ preserves both the loop and $p$, realizing
the entire source coset.

For the simultaneous idempotent $h\in P$ above, (1), (2) and the claim
now give
$$
       z\le_1 h \quad\Longleftrightarrow\quad
       \pi(z)=1,\quad H\xrightarrow{z}_{D'} H .                \tag{4}
$$
We have computed the largest lower set without constructing $h$.

## Which merges to return

Fix the chosen root edge to $S$ at level $k$. At a state $i$ we seek
exactly the outputs at idempotent roots labeling loops there. For each
idempotent $p$ on $Q=T^+$ use the following calls.

* At $k=1$ require $(i,p,i)\in U_D(Q)$ and take $d$ at any neutral
  root of $S$, using the unrestricted one-state automaton for $S$.
* At $k=2$ require $(i,p,i)\in U_D(Q)$ and form $D'$ as above. Call
  $S$ with $D'$ and require that $L_{H,d,H}$ passes the neutrality test.
* At $k>2$ use $(i,(d,p),i)\in U_D(S')$, where $S'$ attaches $Q$ to
  the root of $S$ by one level-$(k-1)$ edge.

Return every allowed merge of $p$ around $d$ as a silent step at $i$.
All calls are among the tree moves in the termination proof of Paperman
III. Forgetting the auxiliary automaton on a run still gives a run of
those moves. Every call has finite branching.

For necessity, an actual merge at $h_0$ has $h_0\le_k z$ for the
middle root. In particular $z$ is neutral. At level two,
$z\le_1 h_0$ and $h_0\in P$, so (4) includes $z$. At higher levels
$z\le_{k-1}h_0$ implies that $z$ labels the same loop at $i$.
Attainment on the new single position supplies the required triple.

For sufficiency we obtain a premise root $v$ labeling a loop at $i$
and a middle root $z$ with $z\le_{k-1}v$. At level one power any
premise loop root to make it neutral. At level two use (4). At higher
levels take the triple apart and use the identical path behavior of
$z,v$. The comparison lemma of Paperman III gives the merge output at
$v^\omega$, still a loop at $i$. In detail, put $u=v^\omega$ and
$r=v^{\omega-1}$. Then $q=rzu=uqu\le_{k-1}u$, so the unmarked-copy
argument gives $u\le_k q$. The premise $p$ is available at $r,u$.
Taking its two flanks $e,f$ there and multiplying around the chosen
middle makes $edf$ available above $u$. Using that entry as middle
gives $e(edf)f=edf$. This proves exactness for outputs.

## Ordinary specialization and cost

For trivial $\mathcal G$ the restriction automaton has one state with
some alphabet $B\subseteq A$ of allowed loops. Write $U_B$ for the
restricted table. For $p^2=p\in U_B(Q)$ the new alphabet is
$$
 C_B(p)=\{a\in B:p\in U_B(Q)\operatorname{diag}_Q(a)U_B(Q)\}.
$$
It is the largest alphabet of a $B$-root of $p$, by marked splitting
and the simultaneous idempotent argument. Take $d\in U_{C_B(p)}(S)$.
The [earlier content test](flat-comparisons.md) records contents with
the tuples. Here only the requested restriction on roots is passed
to a call. Many different restrictions may still arise. In fact only
the submonoid $\mu(B^*)$ need be passed, as shown by the
[diagonal divisor formula](paperman-diagonal-divisors.md).

For a single level-two edge to a leaf let $N=m^{m+1}$. The premise
chain has at most $m$ positions on that edge, and all its calls have
the unrestricted one-state automaton. At each multiplicity compute the
next premise table once and share it across all tuples and positions.
The erasure automata thus have
at most $N$ states. For each $p$ there are at most $N$ prefixes and
$O(N^2)$ coset comparisons, each using an automaton with $O(N)$ states
by choosing simple paths for the two finite words. At the leaf, test
the loop language of $D'$ at $H$ intersected with $\mu^{-1}(d)$, giving
at most $m$ tests on automata of at most $mN$ states. There are at most
$N$ premises per call, and the tuple products, enumeration and path
operations have polynomial cost in $N$ and $|A|$. This bounds work
outside the oracle. Requiring deterministic input to the oracle could
add a determinization cost. For the trivial base the leaf test is simply
$d\in\langle\mu(C_A(p))\rangle$. No bound of this form is asserted for
arbitrary trees.

## Why the base matters

Take trivial $\mathcal G$, $\mathcal C=\{\varnothing,\{\varepsilon\},A^*\}$
on $\{a,b\}$ and let $\mu$ be the syntactic morphism of the language
avoiding $aa$. Include a nonemptiness component if needed for the
finite $\mathcal C$-comparison. Take the diagonal premise at
$h=(ab)^\omega$ on a doubled level-two edge to a leaf and $d=\mu(aa)$.
Both letters occur, and $h\le_{\mathcal C}h\,aa\,h$. Yet the proposed
output would pair $\mu(h)$ with $\mu(h\,aa\,h)$. The language avoiding
$aa$ is in $\mathcal W_2$, since its complement is the marked product
$A^*a\{\varepsilon\}aA^*$ in $\mathcal W_1$. It separates those fibers.
Thus keeping the finite comparison while using only the group graph
can already fail for a finite extra lattice.
