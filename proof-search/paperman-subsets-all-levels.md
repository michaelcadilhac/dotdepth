# Subsets at every level of the ordinary hierarchy

Can the simultaneous transition algorithm in
[Paperman IV](../clean-13/paperman-transitions.tex) forget the order of
the positions on an edge, including inside recursive calls? For
$\mathcal W_0=\{\varnothing,A^*\}$ and
$\mathcal W_k=\operatorname{Pol}(\operatorname{co}\mathcal W_{k-1})$
the answer is yes. The only use of the trivial base beyond IV's
level-one test is the identity $v^{\omega+1}\equiv_{k-1}v^\omega$.

The independent audit checked the ordinary calculation and the
[group extension](paperman-subset-groups.md). At level two over the
trivial base a [component calculation](paperman-subset-graph.md) removes
the comparison calls. [Matchings](paperman-matchings.md) can replace
the ordered lifts in the proof. The student preferred keeping the proof of IV
as the starting point and treating subsets as an algorithmic improvement.

## The finite calculation

Let $D_T$ be the root automaton's state set. On each root edge $\rho$
to $S$ of multiplicity $n_\rho$, store a subset of $X_S$ of that size.
Thus
$$
 X_T=D_T\times\prod_{\rho:T\to S}\binom{X_S}{n_\rho},
 \qquad n_\rho\le |X_S|.
$$
Here the binomial denotes the family of subsets. Use these same
cardinalities when setting the bound of a fresh edge. The simultaneous
action $A_T(b)$ of a letter requires the root transition and, on each
edge, a perfect matching from the source subset to the target subset
using $A_S(b)$. Take $A_T(\varepsilon)$ to be the identity.

**Theorem.** The following recursion computes the union $U_T$ of the
rooted relations defined below. On trees whose input multiplicities
are one this gives all realization arrows of IV, in particular the
test of nonseparation for two NFAs.

Start with the letters. Increase one root edge $\rho$ of level $k$
from $n$ to $n+1$ within its bound, giving $Q$. For each state
$(c,L)\in X_Q$ with $L$ on $\rho$, and distinct $x,y\in L$, add
$$
 (c,L\setminus\{y\})\longrightarrow(c,L\setminus\{x\})
$$
under the following condition.

* For $k=1$, require $x\to y$ in $U_S$.
* For $k>1$, attach $Q$ to the root of $S$ by a new edge of level
  $k-1$ and multiplicity one, giving $S'$. Require
  $(x,\{(c,L)\})\to(y,\{(c,L)\})$ in $U_{S'}$.

Take reflexive transitive closure. The termination proof of IV §3
applies verbatim since it allows arbitrary finite bounds on new edges.
An edge with $N$ possible child states contributes $\binom Nn$ states
at multiplicity $n$, hence $2^N-1$ summed over positive multiplicities.
This count concerns the states on one edge. The child state space
itself can contain further subset coordinates.

## Remembering the matching in the proof

Order the positions **only at the current root**. Use the auxiliary
space
$$
 Y_T=D_T\times\prod_{\rho:T\to S}\operatorname{Inj}([n_\rho],X_S)
$$
with projection $\pi_T:Y_T\to X_T$ forgetting order. A child state
in $Y_T$ already uses subsets at every edge below it. Write
$B_T(b)$ for the relation on $Y_T$ requiring the root transition and
the corresponding $A_S(b)$ transition in each position.

Let $H_T(u)$ on $Y_T$ be the least family closed under limits of
rooted arrows and products, containing $B_T(b)$ at $b$ for letters
and $\varepsilon$, with the following merge rule. Put
$$
 P_T(u)=(\pi_T\times\pi_T)H_T(u),\qquad
 R_\rho(u)=\bigcup_{u\le_k z} P_S(z).
$$
At $h^2=h$ take a loop of $H_Q(h)$ with states $x,y$ on the two
expanded positions. Given $x\to y$ in $R_\rho(h)$, replace those loops
by this arrow and keep all other loops to obtain an arrow of $H_T(h)$.
Allow any two positions and any common reindexing of the surviving
positions at both ends. Equivalently one can work by height, fixing
the projected child families before constructing the parent families.

The loop in the rule fixes each ordered position. A loop in $P_Q(v)$
can instead permute the positions. For example a letter interchanging
the two states of a leaf fixes the full subset and moves both entries
in every ordered lift of that letter action.

Here are the properties of the rooted families needed for attachment.

1. The graphs are closed by construction and compactness.
   Simultaneous permutations at the two ends preserve $H_T(u)$ by
   symmetry of the rules. Therefore projected arrows compose. Given
   lifts of two composable arrows, permute the second lift so its
   source equals the first target. This proves
   $P_T(v)P_T(w)\subseteq P_T(vw)$, hence also
   $R_\rho(v)R_\rho(w)\subseteq R_\rho(vw)$ by compatibility.
   In each $H_T(u)$ arrow the root acts by $u$ and each position
   gives an $R_\rho(u)$ arrow, since these properties are preserved
   by every rule.
2. Retain any sublist on each root edge, deleting empty edges. Each
   projection lies in the corresponding $H_C(u)$ and splits there
   at every cut $u=vbw$ as $H_C(v)B_C(b)H_C(w)$. The leastness proof
   of IV §2 applies. Products split by equidivisibility and limits by
   openness of the cut map and compactness. When the merged position
   survives, keeping just the first or just the second expanded
   position in the premise gives the two endpoint loops. Split one
   such loop in the appropriate copy of $h=hh$ and compose with the
   projected merge. Every retained or intermediate tuple is injective
   because it is a sublist of an injective tuple. Projecting the
   identity sublist's factorization proves
   $P_T(vbw)=P_T(v)A_T(b)P_T(w)$, using item 1 for the converse.
3. At $h^2=h$ one can merge two components of **any** arrow in
   $H_Q(h)$ around a connecting $R_\rho(h)$ arrow. Indeed
   $H_Q(h)=H_Q(h)^2$ by item 2. Factor through a repeated interior
   state as in IV §4. Merge the intervening loop, composing the
   first component's remaining suffix and the second component's
   initial prefix into the connecting arrow. The two outside factors
   are projections dropping one position each. Their endpoints are
   injective by deletion.

## Why injectivity costs nothing on a fresh edge

Attach a fresh edge to $S$ of multiplicity $n$, writing $H_n$ for
the enlarged ordered family and $R$ for the relation on one position.
For any $p\in H_T(u)$ and any $x_i\to y_i$ in $R(u)$, the combined
arrow belongs to $H_n(u)$ provided $(x_i,y_j)\notin R(u)$ for $i<j$.
In particular, after projection at $n=1$ we have
$$
 P_{T'}(u)=P_T(u)\times R(u)
$$
with singleton subsets identified with their elements. The reverse
inclusion needed for equality follows from deletion and item 1.

To verify the stronger assertion, run the proof of IV §4 with
$H_T,H_n,B_T$ in place of the ordered parent families and their
letter action. At the child use $P_S,A_S$ throughout. The only child
properties used there are closedness, products, the generators and
splitting. In particular $R(vbw)=R(v)A_S(b)R(w)$ by item 2 and
the upper-word factorization of IV. The path monoid still has the
ordered endpoints in $Y_T$, so an idempotent still fixes each position.

The following checks cover the extra injectivity requirement.

* Without a forward shortcut both the sources and the targets are
  distinct. At a cut, split the requests along
  $x_i\to z_i\to z'_i\to y_i$ in $R(v)A_S(b)R(w)$. If $z_i=z_j$
  or $z'_i=z'_j$ for $i<j$, the original prefix of $i$ and suffix
  of $j$ give a shortcut at $vbw$. Thus whenever a joint arrow is
  needed, both intermediate tuples are valid. In the proof modulo
  a finite quotient a shortcut at the given root always suffices.
* At the identity and at the local idempotent step the expansion
  lemma of IV gives a longer list without forward shortcuts in the
  flank relation. Both its endpoint tuples are therefore injective.
  Merging the split pairs uses item 3, retaining sublists at each
  end. At an old merge the new list stays unchanged when item 3
  restores the old output.

All other steps, including exact induction on remaining increases
and the local criterion for an open submonoid, use the same finite
endpoint spaces throughout each step. This proves attachment. On a
leaf the rooted relation is the given transition morphism by density
and continuity. Successive singleton attachments give the realization
statement for the input.

## Why a set loop suffices

As in IV §3, $\bigcup_u P_T(u)$ is the reachability relation generated
by the projected letters and projected merge outputs. Indeed before
projection the rooted arrows are limits of products of the generators,
and after projection composable arrows lift compatibly by item 1.
At level one the identity premise at $\varepsilon$ gives the stated
test. At level $k>1$ singleton attachment gives precisely
$$
 x\xrightarrow{P_S(z)}y,\qquad z\le_{k-1}v,\qquad
 (c,L)\xrightarrow{P_Q(v)}(c,L)
$$
for some $z,v$. An actual merge gives these data with $v=h$ by
$h\le_k z\Rightarrow z\le_{k-1}h$.

Conversely lift the set loop to $H_Q(v)$. Its target differs from
its source by a permutation on each root edge. By equivariance one
can concatenate successive reindexings of this arrow. Powers with
factorial exponents eventually fix all positions, giving a pointwise
loop in $H_Q(h)$ at $h=v^\omega$ by closedness.

Keep the comparison with the original $v$. Set $q=hzh$. Then
$$
 q\le_{k-1} hvh=v^{\omega+1}\equiv_{k-1} h .
$$
The equivalence holds because every language in the ordinary hierarchy
is aperiodic. For a direct verification, membership of $p t^m s$ in
each such language is independent of $m$ beyond a threshold uniform
in the finite words $p,t,s$. This holds at the trivial base and
survives Boolean operations. For a marked product with both thresholds
at most $d$, take $m\ge 2d+2$. A chosen mark either lies outside the
repeated block or leaves at least $d+1$ whole copies on one side.
Insert or delete a copy on that side while preserving membership of
both factors. The same argument works for an unmarked cut. Density
and continuity give the claimed equivalence on profinite powers.

Since $q=hqh$, the unmarked-copy argument of IV §3 gives $h\le_k q$.
The pointwise loop supplies both flank loops at $h$, so
$$
 (x,y)\in R_\rho(h)R_\rho(z)R_\rho(h)
 \subseteq R_\rho(q)\subseteq R_\rho(h).
$$
The ordered merge now projects to exactly the proposed edge. This
proves the test and completes the recursion.

## Scope of the power argument

The step $v^{\omega+1}\equiv_{k-1}v^\omega$ can fail for a group
base. Take unary parity in the base, a one-state root with an $a$-loop
and a two-state child interchanged by $a$. The full subset loops at
$v=a$, and $z=a$ gives $0\to1$. Every idempotent root is even, and
every word above it is even, so no such merge is possible there.
The projected output does occur at the odd root $a$. This example
rules out treating every successful set test as an idempotent-rooted
silent step in the neutral-root calculation of IV §5. The
[group-base argument](paperman-subset-groups.md) adds a neutrality
test in each joint call.
