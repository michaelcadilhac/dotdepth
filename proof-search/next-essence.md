# One round suffices as a primitive

The [original draft](../src/main-flawed.tex), §§III–VIII, makes the local
stability law explain the entire algorithm. The [pointwise proof](pointwise-expansion-proof.md)
solves the three-source problem. Its [audit](pointwise-expansion-audit.md)
identifies the remaining cost of following a lower comparison back
through closed generation. The useful next step is a theorem about
**one round**, so the only new objects created by a lower comparison
are further instances of that same round.

## Terms and their two identities

Use the hypotheses, notation and exact addition calculation (6) of
the pointwise proof. Write
$$
 L(B)=[B],\qquad \Phi_j(Q,S)=[Q\cup C_j(Q,S)] .
$$
Here $B$ is a finite table on $A\cup\{\varepsilon\}$ containing the
unit. The operands $Q,S$ are targets, and the distinguished demand
of each entry of $Q$ is contained in the $P_j$-support of $S$ at
its source. All other coordinates are passive. Allow reordering
coordinates and annotating any term by a finite observer, adjoining
its value as an equality coordinate. Keep these annotations explicit.

Both constructors give targets. For the round, cut a product between
generators or in one generator. Inside an addition at $H$, compare the
cut with $H|H$. Keep the enlarged record on the intact copy and cut
the old record on the other, using absorption on the appropriate side.
This factors through the **resulting hull**. Cuts at a limit follow by
clopen products of factor neighbourhoods and compactness. Thus no
separate padded generator is needed.

Write $X^T=X\uparrow_i T$ for one fixed request and $b=b(T)$ for
the ideal bound of the new demand monoid. Let $B^T$ adjoin all
subdemands of $T(u)$ at each literal $u$. Suppressing coordinate
permutations and iterating only in the first argument, we have
$$
 L(B)^T=\Phi_i^b(L(B^T),T),\qquad
 \Phi_j(Q,S)^T=\Phi_i^b(\Phi_j(Q^T,S),T).                 \tag{*}
$$
For the first identity use the diagonal cover with graph labels
replaced by $B$ and target $T$. Enlarge the unit record
$(1,\downarrow1)$ at fine value $1$. Its demand covers the rating of
$U_1$. Multiply it around $(l,T(u))$ at each literal, keeping $l$.
At $\varepsilon$ use $U_1$ itself, since $1\in T(\varepsilon)$,
and at $a$ use $U_1aU_1$. This gives the initial certificates even
when $B(\varepsilon)$ contains extra labels. For the second identity
use the fully decorated pointwise theorem on $Q\cup C_j(Q,S)$.
The decorated generators are exactly $Q^T\cup C_j(Q^T,S)$ by (7).
The full new support at an idempotent is itself idempotent, and
strictness concerns only the old coordinate. No relation between
$i$ and $j$ is required. The old support promise survives by
projection, and the new one by soundness and closed products.

## Termination by one induction on the requested level

The executable evaluator takes a term and an observer. For literal
tables use regular path languages. For a round take paths with edges
from its old row and exact additions. At $j=1$ use the two identity
tests. At $j>1$ compile and evaluate the single request
$S\uparrow_{j-1}Q'$ from (6), with the observer and finite base
coordinate adjoined to $Q$. Test the whole entry. Compilation by
$(*)$ recurses down the source argument only. It obtains $T(u)$ by
traces of $T$ with an observer isolating $u$. The new rounds are
written down without evaluating them.

For the termination proof alone call a term **good at $k$** if,
after compiling any finite sequence of requests $i\le k$ with
targets good at $i-1$, the evaluator terminates with correct traces
at every observer. Include the empty sequence and require compilation
itself to terminate and be exact. This definition is inductive in $k$.
Goodness restricts to smaller indices and survives any fixed permitted
sequence by prepending. Compilation passes through an observer
annotation and restores it around the result. Tracing the annotation
just joins the observer to the one being queried. These two rules
prove preservation of goodness directly.

**Lemma.** Literal terms are good at $k$. For every $j\ge1$,
$\Phi_j(Q,S)$ is good at $k$ if $Q$ is good at $\max(k,j-1)$ and
$S$ is good at $j-1$.

**Proof.** At zero use the evaluator above. In the reverse call,
$S$ accepts a request at $j-1$ because $Q'$ is good at $j-2$.
For $k>0$ compile the entire fixed sequence using $(*)$. This is
finite by structural descent for each request and goodness of its
target. At a literal term it leaves one decorated literal table
followed by a finite sequence of rounds of indices at most $k$.
At a round it leaves $Q$ with the whole sequence fixed, followed
by the original round $j$ with unchanged $S$, followed by rounds of
indices at most $k$. Indeed each new request passes through every
existing round once and inserts finitely many rounds immediately
after it. Its target is unchanged throughout.

The decorated $Q$ is still good at $\max(k,j-1)$. Apply the induction
hypothesis at $k-1$ to the original round or literal table, then
successively to the remaining rounds. Each new index $i\le k$ has
$i-1\le k-1$, and its target was supplied good at $i-1$. The final
term is good at $k-1$, so its empty sequence gives the required
traces. This proves the lemma. Structural induction on an input term
now gives goodness at every $k$. $\square$

For example two level-two requests on a level-four round leave the
original level-four round above its decorated input, followed only
by level-two rounds.
The innermost input retains **both** demands at the same source and
is good at three. Induction at one therefore applies even to the
original round. Neither the largest index nor the size of an
arbitrary recursive expression has to decrease.

## Recommended manuscript

1. Begin with the scalar triangle, the three first words and the
   common-source requirement. State the exact group and mixed-base
   hypotheses. Give insertion, cut transfer and the first-jump identity.
2. Define the two terms and explain one strict enlargement. Prove
   soundness and the ideal bound. Give one finite cover argument,
   with an arbitrary observer, and deduce both identities $(*)$.
3. Construct the output quotient **conditional on one comparison**
   at an old row. Explain the successful and failed cases, including
   the identity-fibre separator check. The same diagonal cover now
   certifies correctness, and insertion gives stability.
4. Discharge that condition by the trace evaluator, the common
   idempotent proof for (6), and the rank lemma above. Finish with
   the forest readout, separation and the mixed-base sharpness example.

The [earlier compiler](support-compiler.md) supports arbitrary unions,
products, isolated additions and cut-admitting hulls. Restricting the
syntax to the terms the expansion actually uses yields $(*)$ and
the single induction above. Moving the overview or changing terminology
alone would leave the old computational dependency intact. This
simplification preserves the theorem's scope. It does not settle
propagation from ordinary separation for arbitrary positive varieties.
