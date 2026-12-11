# Independent audit of the simplified stable quotient

I compared the [simplified proof](simplified-quotient-proof.md) at SHA-256
`809c5100571f3740f3b9624c0477a1b12abb8ef010fcb13b5da77dc82c42bc85`
with the [original proof](stable-quotient-proof.md) at SHA-256
`f710d0251f58b25c0a55997afc05e282d365dedaacdaa3d69abc5837dff638bd`.
I checked the six changes separately and then checked the combined
argument. All six preserve the stated theorem. I found no required
correction.

## A. One edge per strict comparison

**Valid after path closure.** If (7) passes, $H=h^\omega$ retains
$t,c$. In $H=h^{\omega-1}h h^\omega$ both flanks carry $t$, even
when $h$ is the unit. Soundness gives the two independent upper
witnesses for labels of $F$. Multiplying them around $z$ gives
$F(\downarrow m)F\subseteq J(H)$. Since $F^2=F$, multiplying again
on both sides by $F$ gives $g_m(t)\le t[J(H)]$. Strictness ensures
a genuine addition. This argument does not require $m\in J(H)$.
The edge reads $\varepsilon$ because $\pi H=1$. Its observer value
remains $c$, which can differ from the identity.

Conversely, a genuine strict addition at $H$ has at least one strict
middle label. Each such label passes (7) at this very $H$ because
the group tests force the middle to have group value $1$. The product
of the corresponding edges preserves the idempotent observer value.
It dominates each update by absorption, hence dominates their union
in the demand coordinate. Multiplication is monotone, so this path
can replace the addition in any larger product. Acceptance at a
dominating label handles all weakenings. Taking the closure over
paths gives (6) because finite coordinates are discrete and projection
from a compact space to the group commutes with closure. Exactness
is asserted for the entire round.

## B. Reading the initial letter table

**Valid with the revised literal seed.** The finite quotient recording
$\varepsilon$, individual letters and one class of longer words
forces a factorization of $a$ to have precisely one factor $a$ and
all others $\varepsilon$. Isolation of $a$ makes finite products
sufficient there, up to weakening. In a round the factor at $a$
must be old because $a^2\ne a$. Induction through first operands
therefore gives
$$
 T(a)=T(\varepsilon)A_T(a)T(\varepsilon)
$$
with downward products. The opposite inclusion uses the target
product law. An observer adds $\alpha a$ at the unique letter
and $1$ on each flank. Permutations commute with the identity.

The raw table may omit empty factors. The unit gap supplies them,
since $D=\gamma(U)$ satisfies $DS(\varepsilon)=D=S(\varepsilon)D$.
Thus $D A_S(a)D=D S(a)D$, including when the letter row is empty.
For a general target one can take $A_S(a)=S(a)$. For the graph
target the initial letter label is still $\mu a$. The revised proof
of (3) justifies the first identity in (5). The second still lifts
an old trigger by adjoining the full new support, idempotent at an
idempotent source, before weakening. Rewriting now needs no evaluation.

## C. Termination after lists of requests

**Valid for arbitrary finite lists.** At index zero and $i>1$,
$E_{i-1}(Q)$ gives $E_{i-2}$ for the observed input, exactly the
condition for requesting it at level $i-1$ on $S$. The hypothesis
$E_{i-1}(S)$ then supplies evaluation of the rewritten term. At
$i=1$ both direct operand evaluations are covered.

For positive $k$, prepending the given list to a future list
preserves $E_{\max(k,i-1)}$ on the rewritten prefix. The induction
at $k-1$ therefore handles the copied old round, even for $i>k$.
The remaining rounds each have level $l\le k$ and keep their old
side term satisfying $E_{l-1}$. The same induction handles them
one at a time. The empty list, repeated requests, and wrappers are
covered. Structural induction supplies all indices for both proper
operands. The separate finite rewrite argument in B justifies dropping
the rewrite obligation from the predicates.

## D. Admissible pairs and the tests at depth $d$

**Valid with the coarse cell at $\eta_{d+1}$.** Every strict label
in $\gamma(U_{t,c})$ survived all negative tests, so has a positive
witness in $Q_{d+1}$ in the same cell $c$. If the update is strict
this family is nonempty. Multiplication preserves $c$ by idempotence
and dominates the assembled update by absorption. The assembled
record itself has depth at least $d+1$ by strict ideal descent.
No comparison of depths under weakening is needed.

For an admissible idempotent pair, powering preserves the record
and its projected value $p_d$. The powered witness belongs to
$X_{t,p_{d+1}}$. Recognition of the gap by $\eta_d$ puts the entire
fine cell inside it. The new witness projects from $p_{d+1}$ to the
precision at the new depth. Unchanged updates reuse the old witness,
and at depth $b$ the whole space works. Products of admissible pairs
use the common projection to product depth. Every projection retains
$\beta$.

## E. The prefix argument and the height bound

**Valid with the stated bound.** The forest monoid contains the full
record and fine value, so $h=3|L||E||\operatorname{im}\eta_0|$
suffices. Before the first strict gap in a traversal from the leaves,
ordinary products give all child pairs. The first strict gap thus
certifies an interval of height at most $h$ and depth greater than
$r$. If there is a preceding segment, length induction yields either
a deeper prefix already or a certificate for that segment of height
at most $h$. Prepending the latter costs one level and preserves the
depth gain.

The deeper prefixes are disjoint. Their heights contribute a maximum
of $h+1$, regardless of how many are removed. Appending a remaining
tail costs at most one further level once the deeper pieces are
combined. Starting at $r=b$ with cost $h$, the bound is
$h+(b-r)(h+2)$, within the displayed list height. Empty prefix
segments and absent tails need no extra operation.

For a fixed base label the certificate set is a finite union of
intersections of list languages with fine cells, hence clopen.
Weakening only the base label preserves depth and admissibility.
This proves passage to the closed hull. Varying $\beta$ then recovers
the exact source because the closed union of row fibres in the proof
of (3) is independent of $\beta$.

## F. The initial forest on finite words

**Valid for any quotienting lattice of regular languages in the
setup.** The finite union of the excluded fibres is compact and
admits no directed comparison from the $e$-fibre. Lattice separation
by finite intersections and unions therefore gives a single $U_e$.
Every $y$ represented there is an allowed middle, so (1) gives
$\rho(e)\mu(U_e)\rho(e)\subseteq\rho(e)$. At the unit, inserting
$1\in\rho(1)$ on both sides gives $\mu(U_1)\subseteq\rho(1)$.
The letter case follows from the anchor and multiplication.

At a node of arity at least three the intervening product has image
$e$, so the first and last certificates around $U_e$ suffice. There
are finitely many leaves and gap choices and a uniform height bound.
For each state $x$ the union of the resulting languages with image
inside $\rho(x)$ is closed and contains the finite words of its
fibre, dense in that fibre. Every profinite source thus lies in a
suitable $W$-language, which contains every upper witness. This proves
the implication without an effective procedure for selecting $U_e$.

## Combined construction and scope

The initial forest assumes stability solely to prove its consequence.
The construction obtains stability separately by (2) and the ordered
test morphism. For the effective gaps, A supplies the positive case
of D. A negative case uses the larger compact identity fibre and
checks containment by traces of $Q_d$ with an enlarged observer. The
middle fibre is regular for the graph target. No main terminal table
or decision of admissibility is required, although auxiliary requests
may use complete blocks. Reversal uses a single observed entry and
retains the forward $C$ test where required at the first jump.

Finally the graph seed and equality order preserve the base label
$\mu H$ at every row. This gives the common source of the required
image in the certificate argument. It need not have the original
joint state. The least-image conclusion still concerns inputs
recognized by $\mu$, with the same unary parity boundary. The
effective hypotheses and the fixed-alphabet interpretation of
directed pairs are unchanged.
