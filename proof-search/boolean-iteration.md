# Iterating the Boolean argument

Companion to [the first two Boolean levels](boolean-levels.md).
Here $\mathcal W_1=\operatorname{Pol}(\mathcal V)$,
$\mathcal W_{j+1}=\operatorname{Pol}(\operatorname{co}\mathcal W_j)$
and $\sim_j$ is agreement on $\mathcal W_j$.
Use the base assumptions of [Paperman VI](../clean-13/paperman-vi.tex).

The first two Boolean levels apply to all eight standard bases of
Paperman VI, §5. For group languages all idempotents agree, and for
their well-suited extensions recording nonemptiness suffices.

## A third level by changing the base

Suppose the quotient by $\sim_1$ has finitely many idempotents too.
Apply the first Boolean result to decide separation for
$\mathcal F=\operatorname{Bool}(\mathcal W_1)$. Its agreement
quotient is precisely the quotient by $\sim_1$.
The positive levels one and two over $\mathcal F$ are respectively
$\mathcal W_2$ and $\mathcal W_3$. Thus the second Boolean result over
$\mathcal F$ gives covering for $\operatorname{Bool}(\mathcal W_3)$.
As in Paperman VI, uniformity over alphabets requires an effective
idempotent-distinguishing coordinate at each base.

In particular, over the trivial base $\mathcal F$ is the piecewise
testable languages. The scattered subwords of any idempotent $h$ are
all words over its content. For a subword of length $n>0$ choose its
successive letters in separate copies of $h=h^n$. Thus the content
morphism is the desired coordinate. This gives the Boolean closure of
$\Sigma_3[<]$ on nonempty words, with the empty word decided separately.

The same reasoning applies to all languages recognized by a fixed
finite group morphism $\eta$ as base. At an idempotent $h$,
$\eta(h)=1$. Record the pairs $(\eta(x),a)$ for $h=xay$.
A marked product can be checked using one copy of $h$ per marked
letter. If prefix values before successive marks are $g_i$, the
intervening values are $(g_i\eta(a_i))^{-1}g_{i+1}$ and the last
value is $(g_s\eta(a_s))^{-1}$. Conversely every match gives such
prefixes. The pair set together with $\eta$ is computed by a finite
morphism since the left product translates the right pair set. Each
pair is tested by a language $\eta^{-1}(g)aA^*$ of $\mathcal W_1$.

## Why this alone cannot iterate

Over the trivial base, $\mathcal W_2$ can test for a contiguous factor
$ba^n b$, since $\{\varepsilon\}$ is piecewise testable. This
distinguishes the idempotents $(a^n b)^\omega$ for $n\ge1$.
Thus rebasing once more fails the finite-index hypothesis.

Even the first change of base need not apply to all group languages.
On two letters take $h_n=(a^{n-1}b)^\omega$. For $m<n$ the product
$\{x:|x|\equiv m-1\pmod n\}\ b\ A^*$ contains $h_m$ in its closure
but excludes $h_n$. This applies already to the base of all modular
length languages, which is contained in the group base.

## Where direct iteration stalls

In [the proof for two levels](boolean-levels.md) the base is written
$\mathcal B$, and $\mathcal V_j$ there means $\mathcal W_j$ here.

At a third level, a natural certificate would use three kinds of data.

1. A root label with $n_3$ positions for the cyclic list of colours.
2. A tree of $\sim_2$-classes, with the preceding labels at each vertex,
   and edges ordered by $\le_2$. At a root we can have $n_2$ positions
   for such a tree, generated **jointly** with its level-three label.
3. A tree of $\sim_1$-classes with these joint labels, ordered by $\le_1$.

A comparison at level two stays within a single level-one class.
Thus at each level-one vertex we can also consider an entire forest of
level-two trees, with all their words in that class. For fixed finite
innermost labels, the finite-list lemma extends to these nested trees.
The inner tree order is a well-quasi-order, as is its extension to finite
forests by mapping each tree into some target tree. Indeed from a bad
sequence of forests choose a tree of the first forest missed by infinitely
many later forests, restrict to those forests and repeat. Apply the
labelled tree theorem to the outer trees with these forest labels.
Choose finite tests as before, retaining both signs of the level-one
tests at level two. Within each outer profile unfold the inner profiles,
so that every comparison at the inner level stays in that outer profile.

The problem is **soundness of the finite certificate**. At a level-two
merge the new comparison is $z\le_1 v$. The middle at $z$ has a smaller
request, and $v$ has the old request with $n_2+1$ positions. Now take a
level-three merge at $z$. To check its new level-two comparison in the
nested list, the proposed verification expands the label at $v$ into
its level-three part and all its separate level-two positions. Deletion
allows this. The map into a larger nested tree can then place all those
positions under one vertex. Reading back the resulting tree by
single-edge attainment can give **one** new level-two position at $v$,
with a new shape and a new bound. The progress from $n_2$ to $n_2+1$
has disappeared.

This is a possible cycle of the proposed **measure**. A descent to $v$
can recover the old upper request and the old remaining multiplicity.
We have no example proving a wrong answer by the proposed checks.
Nor does the example showing failure of arbitrary independence in
Paperman VI settle these particular premises.

## What would be sufficient

Preserve the entire old joint label at every untouched lower vertex when
checking a higher merge, while still using finitely many shapes.
If this were possible, compare the maximum over level-two branches of
the sum of the upper weights of §6, then the remaining level-two
multiplicity. Encode this pair in natural numbers using the largest
capacity in the fixed finite list. Use that number as the exponent
of three for the outer branch calculation and break ties by remaining
level-one multiplicity. A level-two comparison would replace one outer
term by two smaller ones. A level-three comparison would reduce the
inner branch sum at the changed vertex, keeping all other outer terms.
This explains precisely which progress the projection loses.

For **fixed** additional joint labels one can include their predicates
in the finite-list proof. But the new list determines new shapes, hence
new joint labels, so this does not yet give a finite construction.
One alternative would require a uniform list size inside **each**
prescribed coarser idempotent class. [The five-letter example](boolean-local-classes.md)
excludes that principle in general, already for level-three chains
inside level-two classes. It leaves open a bound relative to just the
finite constraints imposed by the merges. Another possibility is to
recover simultaneous positions using the equations in Paperman VI, §4.
That would require preserving the nonexistence of shortcuts. A map
preserving positive demands alone does not guarantee this.
