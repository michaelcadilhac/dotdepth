# Paperman III · Reading a product by erasing its merges

Follow-up to [the projection argument](paperman-adjoining-products.md)
in [Paperman III](../clean-13/paperman-ideals.tex), source `07728133`.
Both changes below were incorporated in Section 5 of source `e54b5910`
(PDF `4ea380d7`). The independent audit and both student checks passed.
The examples under “Limits of erasure” remain separate.

## Neutral roots via paths

Keep the automaton on $K_T$ with diagonal letter transitions and
an $\varepsilon$-transition for every merge output. Write $L_t$ for
the language read on paths from the unit to $t$. Replace the
projection paragraph by the following.

> In each finite product of the generators of Section 3 giving $t$,
> pair its root with the word read by erasing the merge factors.
> By compactness the closure of these pairs projects onto the roots
> of $t$ and onto $\overline{L_t}$. Indeed fixing $t$ commutes with
> closure since $K_T$ is discrete, and every path lifts to a product.
> Each pair agrees in every finite group, since idempotents map to
> the identity and agreement persists under limits. Thus $t$ has
> a neutral root iff $\mathcal G$-separation of $\{\varepsilon\}$ from $L_t$ fails.

Here erasure acts on a chosen decomposition into generator pairs.
A merge output which can also be produced by a letter still has its
own silent transition. Conversely, for each such transition in a path
we can choose a witnessing idempotent root. The proof gives more than
the test for neutrality. Every root of $t$ agrees on **all** group
languages simultaneously with some member of $\overline{L_t}$, and
conversely. This follows from closing the pairs before either projection.

## One comparison argument at all levels

At the start of “Which entries can a merge produce?” keep the notation
for the chosen edge, the enlarged tree and $S'$. Give the two calls
together.

> For $k=1$ take $p\in U(T^+)$ and $d$ occurring at a neutral root of $S$.
> For $k>1$ take $(d,p)\in U(S')$. In both cases require
> $p^2=p$ and $\delta_p\preceq\delta_p\delta_d\delta_p$.
> Merge at every allowed position.
>
> Every actual merge at $h$ has $h\le_k z$. Thus $z$ is neutral and
> $z\le_{k-1}h$. This supplies the required call outputs, by attainment
> when $k>1$. Since $h\le_{\mathcal C}hzh$, the finite comparison holds.
>
> Conversely take witnesses $v,z$ for $p,d$. At $k>1$ take them from the
> comparison edge. At $k=1$ choose $z$ neutral and power the root of $p$
> to make it neutral too. In either case $z\le_{k-1}v$.

Continue with the existing $q=rzh$ argument. The separate “level-one
call” paragraph now disappears. After the automaton, explain only how
to return both the generated monoid and the merge outputs for use in
the calling tree, and project away $\delta$ on input trees.

The comparison is exact for **merge outputs**. A comparison
$z\equiv_{\mathcal G}v$ at level one can hold with neither root neutral.
The reduction need not preserve the set of all such witness pairs.

## Limits of erasure

Even agreement on every group language cannot replace the recursive
comparison at level two. Let $\mu$ record nonemptiness on a unary
alphabet. For a level-two edge to a leaf take the diagonal premise
$p=(0,0,0)$ at $\varepsilon$ and $d=1$ at $a^\omega$. These roots
agree in every group, but no nonempty $z$ satisfies
$z\le_1\varepsilon$. The output $(0,1)$ would be false, as
$\{\varepsilon\}\in\mathcal W_2$.

Even replacing just $z$ by its erased path word can fail. With the
same morphism let $S$ have one level-one edge to a leaf. The tuple
$d=(1,1)$ is a merge from $(1,1,1)$ at $a^\omega$ around the image of
$a^\omega$. Thus $\varepsilon\in L_d$ by one silent step, although
every root of $d$ is nonempty. Take a level-two edge to $S$ with
$p=(0,(0,0),(0,0))$ at $\varepsilon$. Comparing the erased word to
$\varepsilon$ would admit $(0,(1,1))$, again impossible. Both doubled
edges respect the caps.

The direct proof by paths and the joint comparison argument passed
independent audit. The student preferred both, provided the lift of
each silent step to a generator with an idempotent root is explicit.
For a different way to remove the level-one comparison call see
[diagonal divisors](paperman-diagonal-divisors.md).
