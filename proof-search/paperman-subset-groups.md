# Subset loops over a group base

The [subset calculation](paperman-subsets-all-levels.md) works for
the group bases of [Paperman IV, §5](../clean-13/paperman-transitions.tex).
**Require a neutral root for the middle arrow at every level.** At
$k>1$ this means asking for a neutral root of the *joint* arrow in
$S'$. A separate neutrality test on $S$ could select a different
middle root. No position in a subset needs a distinguished mark.

Use the notation $X_T,P_T$ for subset states and rooted arrows and
$Y_T,H_T$ for their ordered lifts at the current root. Retain the
subset construction, including its bounds and singleton attachment
theorem. Its proof through attachment applies to polynomial closure
over any quotienting lattice, as in IV §4.

## A power lemma

Let $\mathcal G$ be a quotienting Boolean algebra of group languages,
$\mathcal C\supseteq\mathcal G$ a quotienting lattice, and put
$$
 \mathcal W_0=\mathcal G,\qquad
 \mathcal V_i=\mathcal C\vee\operatorname{co}\mathcal W_{i-1},
 \qquad \mathcal W_i=\operatorname{Pol}(\mathcal V_i).
$$
For the pure group hierarchy take $\mathcal C=\mathcal G$. In the
additional case assume the finite comparison of IV §5.1,
$$
 h\le_{\mathcal C} q
 \iff \delta(h)\preceq\delta(q)
 \qquad(h^2=h,\ q=hqh,\ q\text{ neutral}).
$$
A profinite word is neutral when it agrees with $\varepsilon$ on $\mathcal G$.

**Lemma.** Let $v$ be neutral and put $h=v^\omega$, $j=hvh$.
In the additional case assume $\delta(v)=s=s^2$. Then $j\equiv_i h$
for every $i\ge0$.

**Proof.** Both are neutral, giving the base case. Moreover
$h\le_{\mathcal C}j$ since $j=hjh$ and, in the additional case,
$\delta(j)=\delta(h)=s$ with $s\preceq s$ by comparison of $h$ with itself.

Assume the lemma at $i-1$. Then $h\le_{\mathcal V_i}j$. Insertion
as in IV §3 gives $h\le_i hjh=j$. Multiplying by successive powers
gives $j\le_i j^2\le_i\cdots$. Passing to factorial powers gives
$j\le_i j^\omega=h$. This completes the induction.

## The joint test

First take $\mathcal C=\mathcal G$. For the expanded state
$d=(c,L)\in X_Q$ and distinct $x,y\in L$, the proposed silent edge is
$$
 (c,L\setminus\{y\})\longrightarrow(c,L\setminus\{x\}).
$$
At $k=1$ require $x\to y$ at a neutral root of $S$. The identity
premise at $\varepsilon$ works since $\varepsilon\le_1 z$ for each
neutral $z$. At $k>1$ require
$$
 (x,\{d\})\longrightarrow(y,\{d\})
 \quad\text{at a neutral root of }S'.
$$
By singleton attachment this means that there are $z,v$ with
$$
 z\text{ neutral},\qquad
 x\xrightarrow{P_S(z)}y,\qquad z\le_{k-1}v,\qquad
 d\xrightarrow{P_Q(v)}d .
$$
Every actual merge gives these data with $v$ its idempotent premise
root, since $v\le_k z$ implies $z\le_{k-1}v$ and agreement on
$\mathcal G$. The same agreement gives necessity at level one.

Conversely $v$ is neutral since $z\le_{k-1}v$. Lift the subset loop
to $H_Q(v)$ and concatenate successive reindexings. Factorial powers
fix all positions eventually, so there is a pointwise loop in
$H_Q(h)$ at $h=v^\omega$. Put $q=hzh$. The power lemma gives
$$
 q\le_{k-1} hvh=v^{\omega+1}\equiv_{k-1} h.
$$
Thus $h\le_{\mathcal V_k}q$, and $q=hqh$ gives $h\le_k q$ by the
same unmarked-copy argument. The pointwise loops at $x,y$ now give
$$
 (x,y)\in R_\rho(h)R_\rho(z)R_\rho(h)
 \subseteq R_\rho(q)\subseteq R_\rho(h).
$$
The ordered merge at $h$ projects to the requested silent edge.
Both flank loops are used at $h$.

## Computing neutrality

Return the graph with letters on simultaneous matching edges and
$\varepsilon$ on projected merge edges. Let $L_{a,b}$ consist of
the labels of paths from subset state $a$ to subset state $b$.
Every such path lifts to a product of rooted generators. Reindexing
an ordered generator to fit the preceding endpoint leaves its root
unchanged. Conversely every such product projects to a path, erasing
only idempotent roots. The product root and label therefore agree in
every finite group. Closing these pairs gives both the full set of
roots of $a\to b$ and $\overline{L_{a,b}}$ as projections, by
compactness and the generation statement in the subset calculation.
Thus a neutral root exists exactly when $\{\varepsilon\}$ is not
$\mathcal G$-separable from $L_{a,b}$.

This uses the oracle of IV §5 on the same recursive calls as for
ordinary subsets. Its use at higher levels matters. In the unary
parity example at the end of the [subset note](paperman-subsets-all-levels.md),
the unchecked joint test would supply a silent step from $0$ to $1$.
This would falsely certify a neutral root for that transition.

## The additional finite comparison

Retain the neutral test on the joint arrow at $k>1$. As in IV §5.1
read $\delta(v)=s$ on $Q$ and $\delta(z)=t$ on $S$ and require
$$
 s^2=s,\qquad s\preceq sts.
$$
At $k=1$ use the neutral test on $S$ with value $t$ and a separate
subset loop on $Q$ with value $s$. Power its root to $\omega$ first,
preserving $s$ and making $v$ neutral. Thus $z\le_0 v$ as required.

Read the values with right regular actions at the two roots, using
$1\to s$ and $1\to t$. The loop on $Q$ concerns its original subset
coordinates and original root state. The added action can change
state. The root action lemma of IV §5.1 applies before projection to
subsets. Indeed lifting a premise loop at $h$ appends the transition
$a\to a\delta(h)$, and merging arbitrary paths of $H_Q(h)$ preserves
that transition. The new singleton edge into the enlarged $Q$ takes
its bound from the enlarged $X_Q$. The calls still terminate by the
same argument as IV.

An actual merge at $h$ passes the tests with $v=h$ since $h\le_k z$
implies $h\le_{\mathcal C}hzh$. Conversely project away the observers
and take $h=v^\omega$, $q=hzh$ as before. The power lemma still gives
$q\le_{k-1}h$. Now $q$ is neutral and $\delta(q)=sts$, so the finite
comparison gives $h\le_{\mathcal C}q$. This restores
$h\le_{\mathcal V_k}q$ and the proof of the silent edge at $h$.
