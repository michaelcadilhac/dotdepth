# Paperman III · Level three by diagonal divisors

Research following §3.2 of the third note (now [§1 of the supplement](../clean-13/paperman-extra.tex)),
source `e54b5910`. Ordinary hierarchy only. Take a single level-three
edge of multiplicity $n$ to a leaf. Write $T_n$ for this tree and $s=|M|$.

Can we avoid generating the extra comparison tree **in the algorithm**?
The following calculation uses subsets of the premise monoid instead.
It needs no alphabet component on the subsets. Its proof uses attainment.
Independent audit accepted the rule, cost bound and counterexample.
The merge in the soundness argument uses the premise root, as corrected
following that audit.

## The calculation

For $n=s,s-1,\ldots,1$ and each submonoid $N\le M$, compute $U_{n,N}$.
At the cap take the diagonal copy of $N$. For $n<s$ put $Q=T_{n+1}$,
$V=U_{n+1,N}$. Write $\Delta(m)$ for the constant tuple in $K_Q$.
Build a submonoid
$$
                  L\ \le\ N\times 2^V
$$
starting from the $\lambda(m)=(m,\{\Delta(m)\})$ with $m\in N$.
For each $a=(d,F)=a^2\in L$ use the current submonoid $L$ to compute
$$
 J_a=\langle m\in N\mid a\in L\lambda(m)L\rangle ,
 \qquad (d,F U_{n+1,J_a}F)\in L .
$$
Adjoin the displayed pair and close under products. Recheck all idempotents
whenever $L$ grows. Stop when none adds a pair. All tables at width
$n+1$ are already available. This is a finite increasing computation.
We make no leastness claim for $L$, since larger $J_a$ can change the
pair to be added.

Generate $U_{n,N}$ from the diagonals of $N$ and all consecutive merges
from $p^2=p\in F$ around $d$ for $(d,F)\in L$. Return $U_{1,M}$.

## The invariant

Write $D_n=D_{T_n}$. Prove by descending induction on $n$, simultaneously
for **every** surjection $\mu:A^*\to M$ and $B\subseteq A$, that
$$
          U_{n,\mu(B^*)}=\bigcup_{v\in\overline{B^*}}D_n(v).
$$
At the cap this is diagonality. For the induction step, first apply
the result at width $n+1$ to the alphabet $M$ with evaluation by
multiplication. Each submonoid is itself a subalphabet generating it.
Consequently $U_{n+1,J}\subseteq U_{n+1,N}$ whenever $J\le N$.
This makes the rule well typed and lets us use the largest $J_a$
even when a particular input alphabet does not realize it. Keep the
same $M$ and the same cap throughout.

Fix $\mu,B$ and put $N=\mu(B^*)$.

**Soundness.** For $(d,F)\in L$ find a single $z$ over $B$ with
$\mu(z)=d$ and
$$
       F\subseteq\bigcup_{z\le_2 v}D_Q(v).
$$
For a seed choose any spelling of $m$ over $B$. Products follow by
compatibility. Suppose $a=(d,F)$ is idempotent. For each diagonal
divisor used to generate $J_a$, choose a factorization in the current
$L$ and take witnesses for its factors, using a spelling for the diagonal.
The concatenation witnesses $a$. Multiply one such witness per divisor
and take the idempotent power $h$. This still witnesses $a$ by
idempotence and compactness, and $J_a\subseteq\mu(C^*)$ for the alphabet
$C$ of $h$. In particular $U_{n+1,J_a}\subseteq U_{n+1,\mu(C^*)}$,
so every element of the former has a root over $C$ by induction. Each such root $w$ satisfies $w\le_1 h$.
Thus $h\le_2 hwh$ by unmarked insertion. Choose the two flank witnesses
above $h$ independently. Products give the claimed inclusion for the
new set at $h$. For $p^2=p\in F$ in any computed pair $(d,F)$, choose
$v$ with $z\le_2 v$ and $p\in D_Q(v)$. The two roots have the same
alphabet, so (2) yields the merge at $v^\omega$ over $B$.

**Completeness.** Suppose $N=\mu(B^*)$. Attach $Q$ to a leaf by a
level-two edge with any allowed multiplicity. For every tuple at a
root $z$ over $B$ there is $a=(\mu(z),F)\in L$ whose set contains
all the entries on that edge and such that
$$
       a\in L\lambda(\mu(b))L\quad(b\text{ occurring in }z).
$$
Use leastness of the rooted family. Letters and unit are immediate.
Products preserve the divisor witnesses, and limits preserve the property
by finiteness and continuity of the alphabet map. In a merge the root is
idempotent and the premise entries are idempotent. Power $a$ to obtain
an idempotent pair without losing the entries or any divisors. For this
powered pair, $J_a$ contains $J=\mu((\operatorname{alph} z)^*)$.
The middle root has precisely the alphabet of $z$ by level two, hence
its tuple belongs to $U_{n+1,J}\subseteq U_{n+1,J_a}$ by induction.
Use the rule at the final $L$ with $J_a$. Each unchanged entry $p$
survives as $p\cdot 1\cdot p$ since the middle table is a monoid.
The merged entry appears by construction. All divisors persist since
the new pair is unchanged by multiplying it on either side by the
powered pair.

For a comparison in (2) at level three the two roots have the same
alphabet. Attainment on the new level-two edge gives the required tuple
at multiplicity one. The claim supplies the pair in $L$, proving that
every required merge is generated. Finally restrict products and limits
of generators to roots over $B$ as in the
[ordinary level-two calculation](paperman-diagonal-divisors.md).

## Cost and scope

For $s=|M|$ put $r=s^{s+1}$. Each premise monoid has at most $r$
elements. The intermediate monoid $L$ has at most $s2^r$ elements.
There are at most $s2^s$ computations, and each has at most $s2^r$
strict increases. Products of subsets, enumeration of factors for
divisibility, submonoid generation and testing all merge positions
take polynomial time in $s2^r$ with a multiplication table. This
gives a $2^{O(r)}$ upper bound after reading the input. It makes
no claim about optimality. The price for dispensing with comparison
trees is a power set, even though the final tuples have at most $s+1$
positions including the root.

## Unrestricted expansion gives a false pair

Let $\mu$ be the syntactic morphism for avoiding $aa$ on $\{a,b\}$.
The element $e=\mu(ab)$ is idempotent, since replacing $ab$ by $abab$
does not affect avoidance in any context. At width $n=1$ with $N=M$,
an unrestricted expansion at the unit pair would give $(1,V)$.
Multiplying on the left by $\lambda(\mu(a))$ gives a pair $(d,F)$
with $d=\mu(a)$ and $p=\Delta(e)\in F$ since $\Delta(\mu(b))\in V$.
The merge yields $(e,ede)$.

This pair is impossible. The language containing $aa$ is the marked
product $A^*a\{\varepsilon\}aA^*$ in $\mathcal W_2$, so avoiding $aa$
belongs to $\mathcal W_3$. It separates the preimage of $e$ from that
of $ede=\mu(abaab)$. This rules out replacing $U_{n+1,J_a}$ by $V$
even if only the final separation answer matters.
