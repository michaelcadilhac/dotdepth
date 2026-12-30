# What the Boolean step adds

Research note on [Paperman VI](../clean-13/paperman-vi.tex) (407bf7e8) and
[VII](../clean-13/paperman-vii.tex) (ada8e14d). Definitions and hypotheses
are those of VII. The [dependency check](boolean-root.md) records the uses of VI.

VI decides whether any prescribed finite number of repetitions of a
list of images occurs on an ascending path. For the Boolean level we must
certify **all** numbers of repetitions. After choosing a representative
we must be able to continue from that representative. At a change of level
the comparison must preserve every branch that depends on the same witness.

## Two uses of finite blocks

In an ascending sequence each of the first $n$ languages of $\mathcal W_i$
can change its membership bit at most once. Among $n+1$ disjoint repetitions
of the list, one whole repetition agrees on these languages. Take simultaneous
limits of the selected blocks as $n$ grows. This proves agreement directly
from arbitrarily long finite paths.

In VII §2 lift the cut through $2n+1$ passes over the same representatives.
Count the bits for the left and right factors separately. Take limits of
the cuts on one pass with no internal change on either side. Each cut
still factors its prescribed representative, and the two lists of factors
each agree at level $i$. This works at each vertex, before lifting to its
children. Neither application requires an infinite path.

## A direct proof of finite domination

Keep VII's cost and domination. Use $\eta_n$ from VI §1. Call a profinite
word $u$ bad at level $i$ if there are $u_n\to u$ and level-$i$ labels
$t_n$ occurring at $u_n$ such that **each fixed** level-$i$ label occurring
anywhere above $u$ dominates only finitely many $t_n$. Here above means
$\ge_i$, including equality.

Failure of the finite basis in VII gives a bad word at level one.
Choose labels escaping the first $n$ occurring labels and take a convergent
subsequence of their witnesses. The enumerations here concern labels
of finite types and need not be effective. Repeat entries if a list is finite.

Take the greatest level $i$ with a bad word and a maximal bad word $u$
there, up to $\equiv_i$. For maximality, starting at a bad word, visit
the languages of $\mathcal W_i$ in order. Move upwards to a bad word
satisfying the next language whenever possible. A subsequential limit
lies above every term. It is bad. Indeed, at the $n$th selected term,
choose a witness matching that term under $\eta_n$ and escaping the first
$n$ labels occurring above the limit, all available above the term.
These witnesses converge to the limit. Any strictly greater bad word
would have supplied a missing language when it was visited.

Whenever $v_n\to v\equiv_i u$ and inner labels occur at $v_n$,
one fixed inner label occurring at some $w\equiv_i u$ dominates infinitely
many of them. For $i<k$ use the absence of bad words at $i+1$ and
$v\le_{i+1}w\Rightarrow v\equiv_i w$. At $k$ take a constant image.

Apply this to the active labels of the bad sequence at $u$. Pass to a
subsequence dominated on the active part by a fixed $\alpha$ at $w\equiv_i u$.
The costs $c_i(t_n)$ tend to infinity. Otherwise a constant subsequence
would occur at $u$ by passage to limits.

For each $n$ build one position. Put at its root the first $n$ inner
labels occurring at representatives equivalent to $u$, including $\alpha$.
Attach as children all positions of the first $n$ level-$i$ labels
occurring above $u$. Deletion makes those positions available. Since
$w\equiv_i u$, attainment appends this one position to $\alpha$ at $w$.
Choose a term of index at least $n$ escaping the resulting label and
having at least its cost.

By deletion fix representatives realizing all its positions above the
chosen occurrence root. Map the positions to the new root until the
first vertex on each branch
with an inner label undominated by the root list. At least one such
vertex has a subtree mapping into none of the attached positions.
Otherwise the maps combine by reuse and the chosen term was dominated.
At that vertex take the chosen representative $y_n$ of an undominated
inner label.
Make that label active and append the entire subtree there as one position
by attainment. This level-$i$ label escapes the first $n$ labels above $u$,
since domination would map its position into one of theirs.

Extract $y_n\to y$ along a subsequence. We have $u\le_i y$ by passage to
limits. Equivalence is impossible by the inner-label observation applied
to the undominated labels. Yet $y$ is bad, since every label occurring
above $y$ was included eventually above $u$. This contradicts maximality.

This argument uses the same operation as the certificate check, making
an occurrence active together with its remaining subtree. It eliminates
the separate assertion about trees of classes and the conversion back
to labels. It gives no effective bound on the size of the finite basis.

## Why the continuation is checked at each occurrence

Take the trivial base, $k=1$, $A=\{a\}$ and the morphism into
$(\{0,1\},\max)$ recording nonemptiness. The list $(0,1)$ is impossible
since $\mathcal W_1$ distinguishes the empty word. Choose the single
merge with all-zero doubled premise and middle $(0,1)$. Its output is
the requested label $t=(0,(0,1))$. Both $L_p$ and $L_t$ contain $\varepsilon$.

Checking just the first occurrence accepts this guess, since its comparison
label is $t$ itself. Checking both but retaining only their active entries
also accepts it, since $\varepsilon\le_1 a$. With the actual rule the
second occurrence requires $(1,(0,1))$. A nonempty word forces every
coordinate to be $1$, by induction on the remaining increases in the
substitution. The continuation prevents a false positive.

## Why the lower comparison needs a common witness

Here is a failure of the joint comparison in VII §5 if the branches
in §3 are checked separately, even with the whole premise available.

Use the trivial base and the product $\mu$ of the syntactic morphisms of
$$
 (a+bc+bd)^*,\qquad (abc)^*,\qquad (abd)^*
$$
onto its image. Put
$$
 z=b^\omega,\quad v'=a^\omega,\quad
 v_1=(bc)^\omega,\quad v_2=(bd)^\omega,\quad
 y_1=(abc)^\omega,\quad y_2=(abd)^\omega.
$$
Then $\mu(v')=\mu(v_1)=\mu(v_2)=e$. In the first minimal automaton
each of $a,bc,bd$ fixes the initial state and sends the other states
to the sink. In the two cycle automata their squares send everything
to the sink. Also $\mu(z)=0$ sends everything to the sink in all three.
Closing the four letter transformations and the identity under products
gives 27 elements.

At level one each branch works, and the two upper ends have a common
lower witness of image $e$.
$$
 z\le_1 v_s\le_1 y_s,\qquad v'\le_1 y_s\qquad(s=1,2).
$$
Use scattered subwords on finite powers and take limits. Yet these
requirements cannot be met with a single middle representative of
image $e$, even allowing the other representatives to vary within
their prescribed preimages. Indeed, the two upper images exclude $d$
and $c$, respectively. A common middle must use only $a,b$. Its
membership in the first language then puts it in $\overline{a^*}$.
Every predecessor at level one must also use only $a$. This excludes
image $0$.

**Placement in the merge.** Take $k=j=2$, with one vertex bearing one
$M$ occurrence on the upper edge. Take $p_2=(e;e,e)$ and $m=(0)$.
On the lower edge take two positions, each a vertex with one occurrence
of the edgeless level-two type. Give them images $\mu(y_1),\mu(y_2)$.

The full idempotent premise occurs at $v'$. Start with the diagonal $a$.
At $\varepsilon$ insert $bc$ on the first lower position by a merge
from three unit positions, leaving every other coordinate unchanged.
Do the same independently with $bd$ on the second. These insertions
are allowed since $\varepsilon\le_1 bc,bd$ and the bound permits three
positions. Multiply in the indicated order and take the idempotent power.

In the comparison $z_2=(0;0)$ occurs diagonally at $z$. For either
child alone use $p_2$ diagonally at $v_s$ and that child at $y_s$.
Attainment gives each separate comparison at $z$. The joint comparison
is impossible by the preceding argument. Even the purported merge
output fails. Its root would have to be in $\overline{a^*}$ by the
two lower positions. Every level-two successor agrees at level one,
so cannot have the required image $e0e=0$.

This refutes the intermediate implication. The example at level two
does not assert a false final decision for a modified algorithm.

## Why the rank decreases

The premise duplicates a branch. The comparison promotes one occurrence
and at the next lower level requires the whole duplicated premise below
it. Two smaller obligations have replaced one. The rank must tolerate
the duplication and register the decrease of the remaining multiplicity
when nothing else has decreased. Dropping the cost from the current
argument loses this last strict step. This does not prove that all
sound algorithms need a cost.

VII's integer rank works unchanged. An alternative is to sort the inner
ranks on each branch in nonincreasing order with repetitions, maximize
these lists lexicographically, then break ties by $c_i$. A proper prefix
is smaller. Replacing one item by any finite number of strictly smaller
items decreases that branch. Well-foundedness follows inductively.
In a hypothetical infinite descent of lists starting with the least
possible maximum, the maximum and then its multiplicity stabilize.
Delete that common initial run. The remaining descent starts with a
smaller maximum. The student favored this explanation. The integer
rank avoids a separate well-foundedness proof.

For a fixed finite collection of types closed as in VII §3 one may also
start with all formal merges and delete those failing a check until
stable. Adding merges only enlarges the substitution languages, and
each check is monotone. Thus every certificate on those types survives,
and the stable set itself passes all merge checks. Test the goal
language for nonemptiness separately. At $k=1$ the goal type,
its rooted occurrences and the allowed multiplicities already suffice,
since every comparison uses the same single vertex and its list.
At higher levels this observation leaves open the choice of a sufficient
finite family before the search.

## Review

The direct proof and both finite block counts passed independent
mathematical review. The student requested the explicit choice of
representatives at the first failed vertex, included above. An independent
scientist verified the two counterexamples, including the two-position
premise and the output of the merge, and checked the pruning argument.
Two independent enumerations gave 27 elements for the second example.

## Integration in VII

The [revised note](../clean-13/paperman-vii.pdf) (source 00e3fb28,
PDF 802976d2) implements both finite-block arguments and the direct
domination proof. Sections 3–5 are byte-identical to ada8e14d, including
the numerical rank. The auditor checked the integrated argument at
f5e09066. The developmental student read all four pages, then checked
the clarified use of closures and the choice of the active label at
$y_n$ on the revised pages. No objection remains in those passages.

The subsequent [advance choice of types](boolean-advance.md) is a separate
research result and has not been incorporated into VII.
