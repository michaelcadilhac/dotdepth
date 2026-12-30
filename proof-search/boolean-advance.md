# Choosing the types before testing Boolean lists

Research result relative to [Paperman VI](../clean-13/paperman-vi.tex)
and [Paperman VII](../clean-13/paperman-vii.tex), sources 407bf7e8 and
00e3fb28. Use the notation, effective data and hypotheses of these notes.

**Claim.** Given $k$ and the common recognizer $\mu$ enlarged as in VI,
we can compute one finite family of types sufficient for **all** lists
over $M$. We need no separation procedure for $\operatorname{Bool}(\mathcal W_i)$,
no guessed certificate
and no missing-path search. We use the finite comparisons of VI.
The construction searches for a size and a precision together. It gives
a computable cutoff, with no claim of a useful complexity bound.

## Fix the family and the precision

For $n\ge1$ take all level-one types with at most $n$ coordinates in $M$.
Include also the goal types for lengths $1,\ldots,|M|$, then close as
in VII §3. Call this finite family $F$. Repetitions may be erased from
the input list, since one representative can serve all occurrences of an
image. For varying $n$ these families exhaust the types.

Choose a morphism $\alpha$ recognizing every possible substitution language
of VII §3 on $F$. This can be done before choosing any merges. Let $K$
be the largest monoid size in $F$ and take $R=|F|kK^3$ to bound the number
of formal merges (type, level, index, premise, middle). With $d$ remaining
root increases, the substitution languages have nondeterministic automata
of size at most
$$
 N_0=K,\qquad N_{d+1}=K(1+R N_d).
$$
Use the monoid as states, read diagonal letters and, from each state $x$,
allow a private copy of the premise automaton for each chosen merge with
output $g$. Enter it by an empty transition and return on acceptance to
$xg$. Start at the identity and accept at the requested value. This also
allows the empty product. For the largest $d$ take the product of all
transition morphisms on $2^{N_d}$ states, using determinization and
padding. Include $\mu$ in $\alpha$.

At precision $s$ use the finite quotient $q=(\alpha,\eta_s)$ onto its
image $Q$, with $\eta_s$ as in VI §1. Write $\alpha(c)$ for the first
component of $c\in Q$. For each $i$ compute by VI the pairs
$$
 P_i(q)=\{(q(x),q(y)):x\le_i y\}.
$$
They need not be transitive.

## Finite generation

Read VII's definitions of $D$ and $E$ in $Q$, denoting the results by
$D^q,E^q$. A representative is an element of $Q$. Use $P_i(q)$ for
comparisons and both directions for agreement, imposing the conditions
on all the required pairs. In $D^q$ start with the image under $\mu$
at level $k+1$. At each type generate the submonoid of $Q$ times its
tuple monoid by diagonal letters and the merges of VII at idempotents
of $Q$, using $D^q$ for the premise and $E^q$ for the middle.
Compute the types inside positions first, then by the number of remaining
root increases. The extra types needed for this recursion are finite,
since inside a position the level strictly increases and each root
multiplicity is bounded. Every true assignment projects to a finite one.

**Convergence for fixed types.** At any fixed coarser quotient
$(\alpha,\eta_b)$ the projections of $D^q,E^q$ and of the merge
generators with their roots eventually equal the projections of the
actual relations. We do not need to detect that point.

Indeed, comparisons pass to true comparisons of limits of representatives.
For each $H\in\mathcal W_i$ a recognizing morphism of $H$ eventually
factors through $q$.
Every pair in $P_i(q)$ then respects membership in $\overline H$.

Induct in the order of computation. Eventual exactness at every fixed
coarser quotient lets us pass to limits of assignments. At precision
increasing to infinity, each fixed projection of a limiting assignment
has a genuine witness. Matching successively more coordinates gives the
assignment itself by passage to limits. Conversely, to prove eventual
exactness it suffices to check limits, since we can extract convergent
subsequences from lifts of any persistent extra assignments.

For $E$ extract all representatives simultaneously, using induction
for their inner labels. For a merge keep its finite data fixed along a
subsequence. The common root of the premise and the middle tends along
a subsequence to an idempotent, since its image is idempotent in every
fixed finite quotient eventually. Both conditions hold at this same
limit. Finally, on any fixed coarser quotient the finite sets of projected
generators thus stabilize. So do the submonoids they generate. These are
the projections of the actual $D$, since passing to limits adds no value
in a finite monoid. This handles products of unbounded length.

## When to stop

Try $(n,s)$ in order of increasing sum. For each type in $F$, take
any $c\in Q$, any $p\in D^q(c)$ and any root edge at level $j$ of
shape $T$. For each $m\in E_T^q(c)$ and each occurrence in $m$, form
$z_j$ as in VII §3, making that occurrence active together with its
whole subtree. Check the following.

* If $j=1$, some $c'\in Q$ satisfies $z_1\in D^q(c')$ and
  $(\alpha(c),\alpha(c'))\in P_1(\alpha)$.
* If $j>1$, form $z_1$ from $z_j$ and $p$ exactly as in VII §3.
  Some label of a type in $F$ occurring in $D^q$ dominates $z_1$.

Stop as soon as all checks pass. These are checks of the consequences
of attainment at a common root. They use neither idempotence, a merge
index nor the substitution languages.

**Termination.** Fix $n$ large enough to include the types of VII's
finite dominating family. If failures persist as $s$ grows, fix the type,
edge, labels and occurrence on a subsequence. Lift $c$ to profinite
words and extract a limit $h$. By convergence, $p\in D(h)$ and
$m\in E_T(h)$. The chosen representative $z$ lies above $h$ at level $j$.

Attainment gives $z_j$ at $z$. At $j=1$, take $c'=q(z)$ since
$\alpha(c)=\alpha(h)$ eventually. At $j>1$, we have $z\equiv_i h$
for all $i<j$. The construction in VII §3 therefore gives $z_1$ at $z$.
Indeed put $p_j$ at $h$ with all old level-$(j-1)$ positions above
it, then use $z$ for each new root further down. This uses only deletion
and attainment. A true dominating label occurs in the finite family
and projects to every precision. Both cases contradict failure.

## Why this family suffices

For the proof let $S$ consist of all formal merges on $F$ whose premises
and middles are available at a common idempotent of $Q$ in the finite
generation. Retain every record yielding the same output. Thus $S$
contains every actual merge on $F$. Write $L_t$ for VII's substitution
language with these choices.

If $t\in D^q(c)$, some word in $L_t$ has image $c$ under $q$.
Indeed factor the finite assignment into generators. For a merge
use a word of the premise language at the same finite root, by induction
on the remaining increases. Concatenate, allowing the empty product.
Since $\alpha$ recognizes $L_t$, we have in particular
$$
 \alpha^{-1}(\alpha(c))\ \subseteq\ L_t
$$
on ordinary words. This is why merely comparing arbitrary finite images
without controlling the substitution languages would be insufficient.

Apply the stopping checks to the increased premise type of each merge
in $S$. At level one the displayed inclusion for $p$ and $z_1$ gives
actual $\mathcal W_1$-inseparability by VI, hence also $\mathcal V$-inseparability.
At higher levels the dominating label has nonempty language. Thus $S$
passes every merge check. It survives pruning from all formal merges,
since adding choices only enlarges the substitution languages.

We can even read all answers directly. A list $a$ after removal of
repetitions occurs in one $\equiv_k$-class iff
$$
 (a_1,a)\in D^q(c)\quad\text{for some }c\in Q
$$
in its goal type. For the forward implication use genuine attainment
and projection. For the reverse, the goal language is nonempty and
$S$ passes the checks, so VII §§4–5 supply paths of all lengths.
No equality between the finite and genuine relations at individual roots
is asserted when the search stops.

The finite quotient is used twice. It produces an upper approximation
by generation and it gives a lower certificate once the two checks
pass. Finiteness of domination guarantees success somewhere in this
search. The check itself does not require the chosen family to dominate
every conceivable label. It asks only about comparisons needed on that
family.

## Optional variant selecting types without individual comparisons

Here is a stronger test if even constructing the particular $z_1$ for
each candidate comparison is undesirable. It uses an extra finite relation.
Use the transitive closures of $P_i(q)$ in the generation above, and denote
these preorders by $\preceq_i$. They respect products, since the original
pairs are closed under multiplication and contain the diagonal. Comparison
at $j$ implies mutual comparison at every smaller $i$. The convergence
argument is unchanged, since each language implication is transitive.

At level $k+1$ put $\Lambda^q=D^q$. At level $i$ look only at the
level-$i$ root edge.

* With at least two positions keep $D^q$.
* Without this edge take $\Lambda^q$ for the active type.
* With one position take the active $\Lambda^q$ and allow any assignment
  of that position above the same root, using the finite preorders and
  $\Lambda^q$ for the inner labels.

Then $D^q\subseteq\Lambda^q$. Indeed deletion of a whole edge follows
by projection of generators, since a merge on that edge projects to the
projected premise. Every entry belongs to its finite $E_T^q$ by products
and idempotence of the root at a merge. Thus the inclusion follows by
induction. At fixed types $\Lambda^q$ also converges after projection to
each fixed quotient. At a new singleton position extract its representatives
and apply genuine attainment in the limit.

Bound the dimension of the level-one temporary types by $3\cdot 2^{k-1}B$
where $B$ is the largest number of coordinates in $F$. Indeed $z_j$ has
at most $2B$ coordinates and each next step at most doubles the previous
number and adds $B$. Use all level-one types within this bound as $H$.
Require the following three finite conditions.

1. The projection of $\preceq_1$ onto $\alpha$ is exactly $P_1(\alpha)$.
2. On $F$, each $\Lambda^q$ label can be realized in $D^q$ with the same
   $\alpha$-image of the root.
3. Each $\Lambda^q$ label on $H$ is dominated by a $D^q$ label on $F$,
   allowing the root to change.

All three hold eventually at any fixed family containing the finite
dominating types. Use convergence on the fixed quotient $\alpha$ for
the first two and on the trivial quotient for the third.

These conditions imply the common-root checks. At a representative $y$
of the selected occurrence, $c\preceq_j y$, and $z_j$ belongs to
$\Lambda^q(y)$ by using its subtree. At $j=1$ apply conditions 1 and 2.
Otherwise put $p_j$ at $c$ by deletion, with all the old positions
at level $j-1$ above it. Since $y\preceq_{j-1}c$, this gives $z_{j-1}$
in $\Lambda^q(y)$. At every lower level the new root, if needed, is at
$y$ and the old positions are above $y$ by transitivity. Condition 3
now gives the desired domination.

This test chooses the family using only finite generation, projection
and domination on bounded types. The shorter common-root version suffices
for the same answers.

## Scope and review

The independent auditor reconstructed the finite quotient argument,
including the uniform recognizer and the convergence of generators,
and checked the optional variant.
The test above uses the auditor's simplification of testing all common
roots, including those which are not idempotents. It can be restricted
to the actual finite merge records if preferred.

For comparison, [the earlier note](boolean-core.md) explains the need to
keep the entire premise in one comparison. The present argument keeps
that requirement and the numerical rank. It gives no bound inside a
[prescribed lower class](boolean-local-classes.md).
