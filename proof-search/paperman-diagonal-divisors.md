# Paperman III · A level-two comparison by diagonal divisors

Research following [Paperman III](../clean-13/paperman-ideals.tex), source
`07728133`. Use the ordinary hierarchy of Section 1, with the trivial base.
Write $\Delta_Q(m)$ for the tuple constant at $m$ in $K_Q$.
The bounds and the rooted families $D$ are unchanged.

Section 3.2 of source `e54b5910` (PDF `4ea380d7`) incorporates the
single-edge computation and its proof. The general recursion below and
the [coset construction](paperman-coset-comparison.md) remain separate.
The independent auditor and returning student approved the implementation.
A fresh student read all of PDF `c53f4919` and accepted the final revision
after checking local reminders on pages 5–7.

## A level-two edge to a leaf

In (2) let $Q=T^+$, $U=U(Q)$ and $p^2=p\in U$.
Then the possible middle values in **that comparison** are exactly
$$
 \{\mu(z):\exists v,\ p\in D_Q(v),\ z\le_1 v\}
 =
 M_p:=\langle m\in M:p\in U\Delta_Q(m)U\rangle .
$$
Thus take every $d\in M_p$ and replace the two flanks $e,f$ by $edf$.
There is no call on the tree with a new level-one edge.
The equality concerns (2). Rule (1) may use a different middle to obtain $edf$.

For level-two separation alone, put $s=|M|$ and let $U_n$ be the monoid
for a single level-two edge of multiplicity $n$ to a leaf.

1. Take $U_s$ to be the diagonal copy of $M$ in $M^{s+1}$.
2. For $n=s-1,\ldots,1$, generate $U_n$ from the diagonals and all
   merges of $p^2=p\in U_{n+1}$ around $d\in M_p$ at consecutive positions.
   Compute the divisors inside $U_{n+1}$.
3. Return $U_1$, the level-two pairs by attainment.

At the cap no merge is available. All tables have at most $s^{s+1}$
entries, with elementary polynomial work in that bound per table
by directly enumerating products, factorizations and merges.

## Why the divisors suffice

The roots $P=\{v:p\in D_Q(v)\}$ form a nonempty compact semigroup
by $p^2=p$. Let $C$ be the union of their alphabets. Here the alphabet
of a profinite word is its image under the continuous extension of
$a\mapsto\{a\}$ with union as product. Multiply finitely many roots
covering $C$ and take the idempotent power. This gives $h\in P$ of
alphabet $C$ (start with any root even if $C$ is empty).

A comparison $z\le_1 v$ with $v\in P$ forces every letter of $z$ into $C$.
Conversely, every such $z$ satisfies $z\le_1 h$. Every word over $C$
occurs as a scattered subword of $h$, by taking one letter per copy
in $h=h^n$. These are exactly the marked products to check at level one.
Thus the possible middle values are $\mu(C^*)$.

For $a\in C$ split a root in $P$ at $xay$ by Section 2. This gives
$p\in U\Delta_Q(\mu(a))U$. Conversely, if $p=t\Delta_Q(m)t'$ in $U$,
choose roots $x,y$ of $t,t'$ and a word $w$ of image $m$. Then
$xwy\in P$ by products, so $w\in C^*$. This proves $M_p=\mu(C^*)$.

Taking the generated submonoid matters. In the monoid of two-by-two
matrix units with zero and an identity adjoined, take $U$ diagonal
and $p=\Delta_Q(e_{11})$. Both $e_{11}$ and $e_{22}$ divide $e_{11}$
but their product zero does not.

## Arbitrary subtrees and higher calls

We can also dispense with the level-one comparison tree when the
subtree $S$ is arbitrary. Pass a submonoid $N\le M$, initially $M$.
For every $B\subseteq A$ with $\mu(B^*)=N$ the same computation gives
$$
              U_N(T)=\bigcup_{v\in\overline{B^*}}D_T(v).
$$
Only the **root** is restricted. Keep the original $K_T$ and bounds.
The algorithm never needs to choose $B$.

Generate $U_N(T)$ from $\Delta_T(N)$ and the following merges for
each root edge with room. As before put $Q=T^+$ and require $p^2=p$.

* At $k=1$ take $p\in U_N(Q)$ and $d\in U_M(S)$ independently.
* At $k=2$ take $p\in U=U_N(Q)$, form
  $N_p=\langle m\in N:p\in U\Delta_Q(m)U\rangle$ and take $d\in U_{N_p}(S)$.
* At $k>2$ take $(d,p)\in U_N(S')$ using the comparison tree of Section 3.

At a leaf $U_{N_p}(S)=N_p$. For a general $S$, the **whole tuple**
must be witnessed at a root over the required alphabet. Filtering
$U(S)$ by the root coordinate can fail. For example, let $\mu$ count
$a$ modulo two on a unary alphabet and take $B=\varnothing$, $N=\{0\}$.
With a level-two edge to a leaf, $(0,1)$ is realized at $h=a^\omega$
with child $hah$ by the unmarked-copy argument ($a\le_1 h$). It cannot
be realized at $\varepsilon$, since $\{\varepsilon\}\in\mathcal W_2$.
With a level-one edge, $\varepsilon$ does admit the child $a$.
This is why the first call on $S$ resets its parameter to $M$.

The moves to $Q,S,S'$ already occur in the termination proof.
There are finitely many $p$, so use induction on these calls.

Indeed, restricting the graph in Section 3 to roots over $B$ retains
exactly the closed products of generators with roots over $B$.
The restriction is clopen, and each factor of such a root is over $B$.
The letter generators therefore give precisely $\Delta_T(N)$ after
projection. In (2) restrict $v$ to roots over $B$. An actual merge
allows $v=h$, and the converse gives a merge at $v^\omega$ still over $B$.

At level one the comparison is universal, so the middle is unrestricted.
At level two repeat the proof above with $P$ restricted to roots over $B$.
Now $C\subseteq B$ and the divisibility proof chooses $w\in B^*$ for
each $m\in N$. It gives $N_p=\mu(C^*)$. The eligible $z$ are precisely
$\overline{C^*}$, hence the call on $S$. At higher levels $z\le_{k-1}v$
forces equal alphabets, since $\mathcal W_2$ contains both occurrence
and absence of each letter. Thus the restriction on $v$ is exactly the
restriction on the root $z$ of $S'$, and attainment gives the last call.

This also proves independence of the realizing $B$. Starting at $M$,
every recursive parameter has such a realization.

The algebraic formula and the recursion passed independent audit.
The student recommends the single-edge computation as a short corollary
of Section 3 and keeping the more general recursion separate.
See [the group case](paperman-coset-comparison.md) for the additional
information needed beyond the trivial base.
