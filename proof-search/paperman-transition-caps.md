# Paperman III · Separation by transitions of finite automata

Research note for [Sections 2–4](../clean-13/paperman-ideals.tex), source
SHA-256 beginning `7468b166`. Use the ordinary hierarchy with trivial base.

Given two NFAs over the same alphabet, does some $u\le_j v$ take the
first automaton from an initial to a final state on $u$ and the second
from an initial to a final state on $v$? For profinite words read the
continuous extensions of the transition morphisms. Existence is exactly
failure of separation, by Section 1. We can decide it with **at most
as many positions on the input edge as states of the second automaton**.
The intermediate comparisons will each have their own bound.

The construction below passed independent audit. The subsequent
[one-loop test](paperman-loop-merges.md) simplifies the comparison
and reduces the fresh cap from a cube to the size of the product
state set. Its [direct formulation](paperman-rooted-transitions.md)
starts from automata.

## The object computed by a call

Let $M$ be the joint image of the two transition morphisms. Assume
nonempty finite state sets and remove any empty-word transitions first.
Give each tree edge a positive integer cap. Define $D_T(u)$ and $U(T)$
as in Sections 2–3, permitting an increase up to the cap on that edge.
Copies preserve all inherited caps. The proofs of deletion on root edges,
splitting, the rules for merges at idempotent roots and generation by
letters and merges use only these conventions. In particular deleting
positions leaves the remaining caps unchanged.

A call also specifies, **externally** to $D_T$, an action
$M\to\operatorname{Rel}(X_i)$ at each vertex $i$ of the unfolded tree.
These are monoid morphisms to binary relations composed in reading order.
Write $X_T=\prod_i X_i$ and let $A_T$ be the coordinatewise product
action of $K_T$ on $X_T$. Return the relation
$$
             P_T=\bigcup_{p\in U(T)} A_T(p).
$$
Thus one tuple must realize all coordinates of a transition together.
The same capped tree may be queried with different actions. Even the
actions on two copies of a subtree may differ.

For separation take one edge of level $j$ and multiplicity one, use the
first automaton at the root and the second at its child. A transition of
$P_T$ from a pair of initial to a pair of final states is the desired
witness, by the following lemma and exactness at a leaf.

## Attaching one edge for an action

Fix an old capped tree, a new level-$k$ edge to a capped subtree $S$,
and an action $A:K_S\to\operatorname{Rel}(X)$. Write $D_n$ for the
enlarged tree with $n$ positions. Put $R(u)=\bigcup_{u\le_k v}D_S(v)$
and $A(F)=\bigcup_{f\in F}A(f)$ for sets $F\subseteq K_S$.
With cap $|X|$ on the new edge,
$$
 t\in D_T(u),\qquad (x,y)\in A(R(u))
 \quad\Longrightarrow\quad
 \exists p\quad (t,p)\in D_1(u),\quad (x,y)\in A(p).
$$
The old tuple $t$ is preserved exactly. The converse is taking tuples
apart. This holds for arbitrary inherited caps.

Here are the changes to the proof in Section 4. Interpret an $F$-step
as a transition in $A(F)$. The strengthened claim again asks for one
tuple realizing any feasible list without a forward shortcut. Repeated
targets give a shortcut, so the list fits within $|X|$. Since
$A(FG)=A(F)A(G)$, the argument for $H=F\cup FBF$ works on paths.
Each $H$-step that is absent from $A(F)$ splits into two $F$-steps
around a chosen $B$-step. A shortcut between expansions gives an
$H$-shortcut by $HBH\subseteq H$.

In the marked product choose both intermediate states on each path
$$
 x_i\xrightarrow{R(v)}z_i
 \xrightarrow{\operatorname{diag}_S(b)}z'_i
 \xrightarrow{R(w)}y_i .
$$
Apply the two hypotheses to $x_i\to z_i$ and $z'_i\to y_i$. Each
shortcut extends using the original path on the other side. Joint
solutions compose around the chosen transitions of the letter.
For the unit use the identity relation. The finite quotient argument
and local criterion use the same closed graphs of actual tuples as
before, with $|X|-n$ remaining increases on the new edge. At the
idempotent center merge around the chosen $B$-elements. Their paths
compose, which proves the strengthened claim and hence the lemma.
One can always take $\min(|X|,|K_S|)$ by using the ordinary right
regular action when it is smaller, asking for a particular $p$ via
$1\to p$.

## Which transitions survive powering?

Suppose the relation $E$ on a finite set satisfies $E^2=E$ and carries
$a\to b$. Then for some $c$ it carries all three
$$
                     a\to c,\qquad c\to c,\qquad c\to b .
$$
Indeed factor the transition into a path long enough to repeat an
interior state. Compress each of the three nonempty pieces using
idempotence. Conversely, **every** relation carrying those three
transitions carries $a\to b$ in every power of exponent at least two.
In particular both powers $\omega$ and $\omega-1$ work.

If the action is by partial functions, $E^2=E$ forces $b\to b$ whenever
$a\to b$. Take $c=b$ and ask just for $a\to b,\ b\to b$. The same
sufficiency holds. A lone transition need not persist, as witnessed by
the relation consisting of one arrow between distinct states.

## Computing the merge transitions

Take the reflexive transitive closure of the diagonal letter relations
and the following merge transitions. This computes $P_T$ since $U(T)$
is generated by these letters and actual merge outputs, and the action
respects products. For each root edge with room and each position to
be expanded, let $Q=T^+$ be the premise tree. Give both new flanks and
the middle subtree $S$ the actions on that position. Keep all other
actions for $Q$ unchanged.

For a proposed transition of $T$ choose intermediate states on the
merged coordinates, decomposing the transition there into a left
flank, a middle and a right flank. This prescribes a transition
$a\to b$ on $X_Q$ (including all untouched coordinates) and a
transition $s\to t$ on $X_S$. Put $r=3$ in general. Use $r=2$ if
the action on $X_Q$ is by partial functions. Ask for the simultaneous
transition on $X_Q^r$ given by
$$
       (a,c,c)\to(c,c,b)\quad\text{for some }c\in X_Q,
       \qquad\text{or}\qquad (a,b)\to(b,b)
       \quad\text{in the functional case}.
$$
Represent this action by replacing every vertex action of $Q$ by its
$r$-fold direct power, with the same multiplier in all copies. The
tree and its caps stay fixed.

* At level one ask independently for $s\to t$ in $P_S$ and for the
  simultaneous transition in $P_Q$ with the powered action.
* At level $k>1$ attach $Q$ to $S$ by one fresh level-$(k-1)$ edge of
  multiplicity one. Give **only this edge** cap
  $\min(|K_Q|,|X_Q|^r)$. Query the resulting tree $S'$ for the joint
  transition on $X_S\times X_Q^r$.

In either case the test says exactly that there are $d\in D_S(z)$ and
$p\in D_Q(v)$ with $z\le_{k-1}v$ realizing the middle and all the
specified premise transitions. This uses the attachment lemma at $z$
for the powered action, preserving $d$, and universality at level zero.

**Necessity.** In a rooted merge the premise $p$ is idempotent.
Its action on $X_Q$ is idempotent as well. Choose intermediate states
from the actual merged path and apply the powering observation.
The lower comparison holds by complementation.

**Sufficiency.** The returned witness $p$ may fail idempotence. Let
$e,f$ be its flank entries. Put $h=v^\omega$, $w=v^{\omega-1}zh$.
From $z\le_{k-1}v$, Section 2 gives $h\le_k w$ by the unmarked-copy
argument. The comparison used here still involves $v$ itself.
Taking tuples apart in $p^{\omega-1}$ and $p^\omega$, then multiplying,
gives
$$
 e^{\omega-1}df^\omega\in R(v^{\omega-1})R(z)R(h)
                    \subseteq R(w)\subseteq R(h).
$$
At $h$ merge $p^\omega$ around this element. The resulting entry is
$e^\omega(e^{\omega-1}df^\omega)f^\omega=e^{\omega-1}df^\omega$.
Both powers of $p$ realize the required $a\to b$, so all untouched
transitions and both flank transitions hold. Composing with $s\to t$
gives precisely the proposed transition.

The termination proof in Section 3 allows arbitrary finite counts on
fresh edges. The powered actions determine the count only when a new
edge is created. Passing a larger external action to an existing tree
never replenishes any count. There are finitely many choices at each
call, and the calculation needs no enumeration of the transition
monoid if the action bounds alone are used. Products of state sets and
successive powers can still be large. The input bound does not imply
the same bound on a comparison edge or computation of all exact pairs
of transition monoid elements.
