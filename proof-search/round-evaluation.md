# Evaluating finite sequences of rounds

Use the notation, pointwise theorem (3), exact comparison (6) and
addition identity (7) of [the pointwise proof](pointwise-expansion-proof.md).
The evaluator takes a finite tree and a finite observer. It has no
presentation parameters. The termination proof uses induction on one
integer, with no bound on the number of requests at that level.

## Data

A tree is a literal table followed by a finite list of rounds. Each
round specifies a positive index $i$, a demand coordinate and a finite
tree $S$ as its side operand. Thus the main list is read from left to
right. A literal table $B$ gives downsets at $\varepsilon$ and the
letters, contains the unit at $\varepsilon$ and denotes $[B]$. It
admits cuts since a cut of a literal has an empty side. Appending a
round to a prefix denoting $Q$ gives
$$
 \Phi_i(Q,S)=[Q\cup C_i(Q,S)].
$$
The indicated coordinate is a downset of labels of $S$ and must be
contained in $D_{P_i}^S(x)$ at each source $x$ of the old record.
This is an invariant of the trees used here. No semantic test of
this condition is part of the algorithm. The round gives a target by
the padded-generator cut argument in the pointwise proof. Soundness
of the changed coordinate follows from insertion, and each unchanged
support constraint persists by projection, products and limits.

Coordinate permutations are bookkeeping. To adjoin an observer $\alpha$
as an equality coordinate, attach $\alpha u$ at each literal $u$ of
the main table, carrying that coordinate unchanged through the main
list. Leave all side trees alone. This works at the seed by continuity
and finite discrete values. At an addition the observer value of the
idempotent source is automatically idempotent, and closed generation
again carries the exact observer. Alternatively keep this operation
as a wrapper, commuting requests through it and joining observers at
evaluation.

## Two mutually used algorithms

**Rewrite** $R\uparrow_k T$. Query the trace evaluator on $T$ at a
finite observer isolating the literals. Nonemptiness of the regular
languages gives $T(u)$ exactly. Decorate the initial table of $R$ by
$$
 B^T(u)=\{(l,F):l\in B(u),\ F\subseteq T(u)\},
$$
where $F$ ranges over downsets. This uses only the raw target labels.
Append $b(T)$ rounds of index $k$ on the new
coordinate with side tree $T$. Then copy the old main list in order,
inserting another such block **after each old round**. Never rewrite
the side trees of old rounds. This completes the rewrite.

Indeed the initial block gives $[B]\uparrow_k T$ by the diagonal
argument of (3), which works for this table as well. The seed is
sound by reflexivity. At $\varepsilon$ the record
$(1,\downarrow 1)$ is available. Enlarge it at fine value $1$ as in
the cover lemma. Its demand then contains $\gamma(U_1)$, so $U_1$
certifies the unit. For every other base label at $\varepsilon$
multiply this witness by the raw record $(l,T(\varepsilon))$ there,
retaining $U_1$ since $1\in T(\varepsilon)$. At $a$ sandwich the
raw record $(l,T(a))$ between two unit witnesses to certify
$U_1 a U_1$. The product depth suffices in both cases, and the
cover and recovery arguments are unchanged. For an old round use the padded generator
$A=Q\cup Q C_i(Q,S)Q$. Decoration commutes with union and weakened
product by multiplicativity of full supports. By (7),
$A\uparrow_k T$ is the padded generator of the old round on
$Q\uparrow_k T$. Its hull is exactly that one round. Applying (3)
to $A$ therefore gives, up to coordinate order,
$$
 \Phi_i(Q,S)\uparrow_k T
 =\Phi_k^{b(T)}\big(\Phi_i(Q\uparrow_k T,S),T\big).
$$
Here the superscript iterates on the first operand. The carried round
preserves the new support constraint since its projection to the new
coordinate is unchanged at additions. The rewrite uses no general
hull constructor.

**Evaluate** at $\beta$. Return regular languages for the whole entries
as in (5). For the initial table use the finite path construction with
edges reading the literals and multiplying their observer and label
values. At a round first obtain the prefix traces at $\beta$. Compute
the additions by (6). At index one use separate prefix and side traces
at $(\beta,\delta)$ and $\delta$. At index $i>1$ attach
$(\beta,\delta)$ to the prefix $Q$ to get $Q'$, rewrite
$S\uparrow_{i-1}Q'$, and evaluate the resulting finite tree at
$\delta$. Use identity on the trace of one entry with label $m$,
observer $d'$ and demand containing $(t,c,d)$ with $d\preceq d'$.
The exact addition calculation gives the trace $\{\varepsilon\}$
for each emitted weakening in its cell. Take the union of the prefix
and addition traces and apply the same finite path construction,
now with regular edge languages. Start at the unit pair and accept
the exact observer and any dominating label. Finite paths account
for products, and taking projected closures accounts for limits as
in the depth-zero argument of the pointwise proof.

## Why the calls terminate

Define predicates on finite trees only for this proof. $E_0(R)$
means evaluation succeeds with correct traces at every observer.
For $k>0$, $E_k(R)$ means that for every finite list of requests
$(l,T)$ with $1\le l\le k$ and $E_{l-1}(T)$, successive rewrites
of $R$ succeed, are exact, and the resulting tree satisfies $E_0$.
The empty list is included. This definition recurses only on $k$.
It implies downward inclusion and preservation of $E_k$ after any
such list by concatenating lists. Observer attachment preserves every
$E_k$ by the wrapper convention above. A single rewrite is finite and
exact whenever its side tree satisfies $E_0$, by the explicit literal
calls and the list construction.

Prove simultaneously by induction on $k$ that literal seeds satisfy
$E_k$ and that for **every** $i\ge1$,
$$
 E_{\max(k,i-1)}(Q),\quad E_{i-1}(S)
 \quad\Longrightarrow\quad E_k(\Phi_i(Q,S)).
$$
At zero the literal paths suffice. At a round the prefix and side
have correct terminating traces. For $i>1$ the observed prefix
satisfies $E_{i-2}$, so the single request of level $i-1$ on $S$
succeeds with correct evaluation by $E_{i-1}(S)$. This proves the
zero case including all reversals.

For $k>0$ fix any allowed list. On a seed its result is a new literal
seed followed solely by rounds of indices $l\le k$ with side operands
satisfying $E_{l-1}$. By induction at $k-1$ the seed and then every
successive prefix satisfy $E_{k-1}$, hence $E_0$.

On a final round $\Phi_i(Q,S)$ the result is the rewritten prefix
$Q_*$ followed by the original round $(i,S)$ and then only rounds
$(l,T)$ from the list, possibly repeated. This shape follows directly
from insertion after each copied round, by induction on list length.
The prefix $Q_*$ still satisfies $E_{\max(k,i-1)}$ by concatenation.
Apply induction at $k-1$ first to the original round, using
$\max(k-1,i-1)\le\max(k,i-1)$, then to each trailing round, using
$l-1\le k-1$. The final tree satisfies $E_{k-1}$, as required.
This finishes the induction.

Finally structural induction on finite trees gives every $E_k$
simultaneously for each tree, since the two proper operands supply
whatever indices the implication requires. In particular evaluation
terminates. The predicates never occur in the input or in a branch
of the algorithms. The diagonal and graph seeds are literal tables,
and the old rows needed in the expansion are just repeated rounds,
so this evaluator covers all the construction's calls.
