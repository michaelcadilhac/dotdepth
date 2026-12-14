# How much nesting do common witnesses need?

This note concerns the ordinary, trivial-base hierarchy. The starting point is the
one-set-per-layer version of the [Paperman note](../clean-13/paperman.tex).
Depth of a table, height of a logical witness tree, and number of successive
insertions are three different parameters.

| Question | Result |
|---|---|
| Original finite saturation, $j=1,2$ | Depth $j$ suffices. |
| Original finite saturation, each fixed $j\ge3$ | **No bound depending only on $j$**, even on a binary alphabet. A single directed pair can require arbitrarily large depth. |
| A modified finite saturation, $j=2,3$ | **Depth $j-1$ suffices.** At level 3 it uses two finite tables and no search for a cutoff. |
| The same modification, each fixed $j\ge4$ | Still no uniform bound. A different modification is open. |
| Arbitrary positive witness trees | Strict descents along paths can be removed. Repetitions cannot in general be removed, even for a fixed morphism and just level 2. |
| Graphs allowing the same witness in two comparisons | Directed depth two suffices semantically on the trees needed here. This gives no bound on the number of witnesses or on the saturation depth. |

The lower bound generalizes the [two-level parity obstruction](clean9-intrinsic-stopping.md#why-equality-of-consecutive-outputs-fails-even-at-depths-3-and-4-for-level-three)
to arbitrarily many levels of nested intervals. The upper bound at level 3
comes from replacing one comparison by an exact test **at an idempotent**.
The negative and positive results therefore concern different algorithms.

## 1. Conventions and the finite rule

For a finite alphabet $A$, write $U=\widehat{A^*}$. Finite morphisms and regular languages are evaluated on
$U$ by continuous extension and closure. Put $\mathcal W_0=\{\emptyset,A^*\}$,
$\mathcal V_i=\mathrm{co}\,\mathcal W_{i-1}$ and
$\mathcal W_i=\mathrm{Pol}(\mathcal V_i)$. Here polynomial closure is finite
union of products with distinguished letters between factors in the base.
Write $u\le_i v$ if every $\mathcal W_i$ language containing $u$ contains $v$,
and $\equiv_i$ for mutual comparison. We use the hierarchy on $A^*$, including
the empty word. The goal for a finite onto morphism $\mu:A^*\to M$ is
$$
\mathcal T_j=\{(s,F):\exists u\in U,\ \mu(u)=s,\quad
                    F\subseteq\mu(\uparrow_j u)\}.
$$
The same $u$ must work for the whole set.

The preorders are closed and compatible with products (the lattices are
quotienting). The levels are increasing by induction from level zero.
Since $\mathcal W_{a+1}$ contains $\mathrm{co}\,\mathcal W_a$ as well,
$u\le_b v$ implies $u\equiv_a v$ when $a<b$.
Level 1 compares sets of finite scattered subwords by inclusion.
Write $c(u)$ for the set of letters present in $u$.

The basic polynomial insertion implication is
$$
h^2=h,\quad z\le_{i-1}h \quad\Longrightarrow\quad h\le_i hzh. \tag{1}
$$
Indeed $h\le_{\mathcal V_i} z$. For a marked product containing $h$, write $h$
as more interior copies of itself than there are distinguished letters, plus
one copy at either end. In a witnessing factorization, an entire interior
copy lies in one undistinguished factor. Replacing it by $z$ preserves
membership of that factor by compatibility. The resulting product is $hzh$.
The argument about aligned cuts follows also by approximating the copies by
finite words, fixing which copy is untouched along a subsequence and passing
to limits. Regular languages are clopen, so the limiting factor remains in
the required language.

### Tables

Use $M_0=M$, $M_{n+1}=M_n\times 2^{M_n}$, with setwise multiplication.
Let $b_0(s)=s$ and $b_{n+1}(s)=(b_n(s),\{b_n(s)\})$.
A string $w$ of $n$ levels indexes a table $O_w\subseteq M_n$.
For $w=xiy$, write $t_x$ for the set at that occurrence of $i$ and
$\pi_x t$ for the prefix of length $|x|$. The scalar is $\pi_\varepsilon t$.
For clarity, $t_\varepsilon$ is the **first set**, not the scalar.

At cutoff $N$ use $|w|\le N$. Start with the unit and letter images
$b_n(\mu(a))$, close each table under products and use the following rule
simultaneously. For $t^2=t$, $E=t_x$, $m\in M_{|x|}$, put
$t[x\mapsto E\cup EmE]$ in $O_w$ if the enlargement is strict and
$$
\begin{cases}
 t\in O_w,\quad m\in O_x & i=1,\\
 |w|<N,\quad \exists q\in O_{w(i-1)}:\ \pi_x q=m,\quad t\in q_w & i>1.
\end{cases} \tag{2}
$$
The answer from below is $L_N=\{(s,F): (s,E)\in O_{(j)},\ F\subseteq E\}$.

A realization of $t$ at $u$ requires scalar $\mu(u)$ and, for each $w=xiy$
and $m\in t_x$, a realization of $m$ under $x$ at some $v\ge_i u$.
This is closed under products, limits and projection to prefixes. Products
use compatibility, limits use compactness of the finitely many witnesses.
Thus (2) supplies realizations of $t,m$ at $h,z$ with $z\le_{i-1}h$.
For $i>1$ use the same realization of $q$ for both. Put $u=h^\omega$,
$v=h^{\omega-1}$. Both realize $t$, by idempotence. Now $vzu\le_{i-1}u$,
so (1) gives $u\le_i vzu$. The two flanks allow arbitrary elements of $E$
on either side of $m$, giving realizations of $EmE$ above $u$.
Old requirements persist at $u$. This proves soundness.

**An availability fact.** Every member of a set in a generated tuple is
available in its prefix table. One may also erase any positions, recursively
erasing the corresponding positions inside the retained sets, and obtain an
available tuple for the shorter string. To verify both facts, use stages
starting with the submonoids generated by letters, then one layer of
insertions followed by product closure. At a positive stage the premises
$t,m$ are available at the preceding stage, directly or as a member and a
prefix of the preceding $q$. Hence new set members are products of available
values. An erasure dropping the edited position or making the update
nonstrict just needs the erased $t$. Otherwise erase the same positions
from $q$ **keeping its last position**, or use the two erased premises
at level 1. All statements pass through products. This proves the claims
within each stage and also for recursively nested members.

For a fixed root $j$, only the empty string, $(j)$, their prefixes, and strings
requested by (2) are needed. All positions after the first are $<j$. In
particular a level-$j$ comparison ends at a scalar. The proof of availability
can always be run in the full system before discarding unused tables.

## 2. An unbounded lower bound for the original rule

**Theorem.** For every $j\ge3$ and $N\ge1$, some finite morphism satisfies
$L_N\ne\mathcal T_j$. One can take a single missing pair and a morphism
recording content. The alphabet and monoid may grow with $N$.

### What finite depth permits

Define relations $R_d$ on **finite** words. Let $R_0$ be equality. Let
$R_{d+1}$ be closed under concatenation and generated by the diagonal and
the pairs
$$
  (u_1u_2u_3,\ v_1v_2 p v_3),\qquad
  (u_r,v_r)\in R_d,\qquad c(u_1)=c(u_2)=c(u_3)=c(p). \tag{3}
$$
These relations preserve content. They are increasing by induction on
the generators. The two flanks to the left of $p$ will force one intact
interval.

Assume $\mu$ records content. For every string $w$ starting with $j$, of
length $n\le N$, every $t\in O_w$, and every $y\in t_\varepsilon$,
$$
   (\pi_\varepsilon t,y)\in(\mu\times\mu)(R_{\lfloor(N-n)/2\rfloor}). \tag{4}
$$
Here the image means that some pair of finite representatives belongs to
the relation. The claim concerns every derivation, irrespective of insertion order.

**Proof.** Descend in $n$. Within a fixed depth induct on saturation stages.
Products follow by concatenation. Changes outside the first set inherit
the previous pair by availability. A first-set insertion needs $q$ of
type $w(j-1)$. Its last set initially consists of the canonical singleton
of its scalar. Only a level-$(j-1)$ insertion can change that set. Since
$j-1\ge2$, its middle must be a projection onto $w$ of a tuple at depth
$n+2$. If $n=N-1$ there are no such changes. Then $t=b_n(\pi_\varepsilon q)$
and $m=\pi_\varepsilon q$, so idempotence makes the first-set insertion
nonstrict. At $n=N$ the test itself is absent. This proves the bottom cases.

For $d=\lfloor(N-n)/2\rfloor>0$, every member $t$ of the last set of $q$
therefore has all its first-set pairs in the image of $R_{d-1}$.
Indeed this holds for the canonical singletons, for the projected middles
by the depth induction, and for products of such members. Edits of other
sets preserve it by availability. This argument applies also when several
edits of that last set are interleaved with products.

For the first-set insertion write $e=\pi_\varepsilon t$, $E=t_\varepsilon$.
Then $e^2=e$ and $E^2=E$. Each new image has the form $x_1x_2 m x_3$
with $x_r\in E$. Choose representatives $(u_r,v_r)\in R_{d-1}$ of
$(e,x_r)$. Soundness of the joint comparison gives equal contents for
$e,m$ since $j-1\ge2$. Recording content in $\mu$ makes this true for
**all** the chosen representatives, including any representative $p$ of
$m$. Apply (3), using $e^3=e$. Old entries satisfy the weaker bound too.
This proves (4). $\square$

### Languages forcing a further insertion

Over $A_k=\{a_1,\ldots,a_k\}$ let $X_1,Y_1$ require respectively even and
odd length. For $k>1$, $X_k$ requires an even number of $a_k$'s, and the
word strictly between each two consecutive $a_k$'s must belong to $X_{k-1}$.
For $Y_k$ use odd and $Y_{k-1}$. A finite automaton can track parity,
restart the smaller automaton after each delimiter and inspect its result
at the next delimiter. There is no test on the initial or final fragment.

**Cut observation.** For a pair in $R_d$ containing a letter $a$, the
prefixes before its first occurrence form an $R_d$ pair, as do the suffixes
after its last occurrence. This is immediate for equality. In a generator
(3) containing $a$, the first occurrence lies in the first subpair and
the last in the third, on both sides. Induct on $d$, using monotonicity.
In a product, take the first or last factor with $a$ and keep the unchanged
sequence of whole preceding or following pairs.

Consequently
$$
                  R_{k-1}\cap(X_k\times Y_k)=\varnothing . \tag{5}
$$
For $k=1$ this is disjointness. Otherwise some generator in a concatenation
has unequal $a_k$ count parity. It is of form (3) and contains $a_k$.
The interval between the last $a_k$ in subpair one and the first in subpair
two is a suffix followed by a prefix. These intervals form an $R_{k-2}$
pair by the cut observation, yet belong to $X_{k-1},Y_{k-1}$. Restriction
to the smaller alphabet is automatic since concatenation cannot erase a
letter. Contradiction.

For the opposite direction take
$$
 u_1=a_1^\omega,\quad v_1=a_1^{\omega+1},\qquad
 u_k=(u_{k-1}a_k)^\omega,\quad v_k=(v_{k-1}a_k)^{\omega+1}.
$$
They belong respectively to the closures of $X_k,Y_k$ by factorial
approximation. They agree at **every** level. Indeed for any profinite $x$
put $e=x^\omega,f=x^{\omega+1},g=x^{\omega-1}$. If $e,f$ agree at the
previous level, so do $g,e$ by multiplication by $g$. By (1),
$e\le_i f$ and $e\le_i g$. Multiplying the latter by $f$ gives $f\le_i e$.
Start at level zero, then use compatibility and limits in the recursive words.

Now take $k=1+\lfloor(N-1)/2\rfloor$. Use the joint transition morphism
recognizing $X_k,Y_k$ and content, restricted to its image. The pair
$(\mu(u_k),\{\mu(v_k)\})$ belongs to $\mathcal T_j$ and is excluded by
(4)–(5), since every representative of either image has the required
language membership. In fact this family requires depth at least $2k+1$.
For $N=3,4$ the two binary languages count $b$'s and check the parity of
each intervening run of $a$'s. For $N=1,2$ unary parity suffices.

**A 27-element instance.** Take the joint transition morphism for the
two six-state automata below, joined with content. For parity $p=0,1$,
start at state 0. State 1 is a sink. The remaining states $2+2v+g$
record parity $v$ of the number of $b$'s and parity $g$ of the number of
$a$'s since the most recent $b$. The first $b$ enters state 4, and every
later $b$ checks $g=p$ before toggling $v$ and clearing $g$. Accept
$v=p$, plus state 0 for $p=0$. The missing directed pair for $j=3$
at cutoffs 3 and 4 is
$$
                         (\mu(aabb),\{\mu(ababab)\}).
$$
Here is a reproducible count and check of the representatives. The
two automata act on disjoint six-element sets, so $6!$ is an idempotent
exponent. The exclusion is proved by (4)–(5), without enumerating the
power monoids.

~~~python
def step(s, p, letter):
    if s == 1:
        return 1
    if s == 0:
        return 0 if letter == 'a' else 4
    v, g = divmod(s - 2, 2)
    if letter == 'a':
        return 2 + 2*v + (1-g)
    return 2 + 2*(1-v) if g == p else 1

def gen(letter):
    return (tuple(6*p + step(s, p, letter)
                  for p in (0, 1) for s in range(6)), frozenset(letter))

def mul(x, y):
    return (tuple(y[0][i] for i in x[0]), x[1] | y[1])

one = (tuple(range(12)), frozenset())
def image(word):
    t = one
    for letter in word:
        t = mul(t, gen(letter))
    return t

M = {one}
todo = [one]
while todo:
    t = todo.pop()
    for letter in 'ab':
        v = mul(t, gen(letter))
        if v not in M:
            M.add(v)
            todo.append(v)
assert len(M) == 27
assert image(('a'*720+'b')*720) == image('aabb')
assert image(('a'*721+'b')*721) == image('ababab')
~~~

This proves more than failure of one proposed order of insertions.
No reordering using only the original tests at bounded depth can succeed,
since their least saturation already allows every order. In particular
strictly decreasing strings, or any bounded collection of strings with
those tests, fail for every $j\ge3$.

### Keeping the alphabet binary for all depths

The claim can be strengthened without relying on an assumption that
insertion respects code boundaries. Fix $k$ as above. In (3) allow
$c(p)$ to be a **subset** of the common alphabet of the three flanks.
All the arguments about (3) and (5) remain true because a letter present
anywhere in a changed factor is still present in each flank on both sides.

Encode $a_i$ by $a^i b$. A decoder counts consecutive $a$'s in states
$0,\ldots,k,\infty$, with overflow to $\infty$. At $b$ it emits $a_i$
if in state $1\le i\le k$, emits nothing otherwise, and resets to zero.
Let $\theta$ be the old morphism on the $k$-letter alphabet recognizing
$X_k,Y_k$ and content. For every starting state $r$ the new binary morphism
records the final state and the $\theta$-image of the decoded output,
written $\operatorname{out}_r$. These records multiply by running the
second record from the state left by the first. Join raw binary content
if desired.

Each final-state preimage is in $\mathcal W_2$ by testing a suffix $ba^s$,
$0\le s\le k$, overflow suffix $a^{k+1}$, or an exact pure word $a^s$,
$0\le s\le k$, using the starting state for the latter. This includes
overflow from a nonzero or infinite starting state. Emission of $a_i$ is
also a level-2 test, by a factor $ba^i b$ or a prefix $a^{i-r}b$ when
$r\le i$. All these fixed adjacent letters and endpoints are expressible
by marked products with empty intervening factors.
Thus under $\le_2$ the state actions agree (the final-state tests partition
all words) and the emitted alphabets are included in the forward direction.

Repeat (4) for each $r$, this time asking that
$(\operatorname{out}_r(\pi_\varepsilon t),\operatorname{out}_r(y))$
belong to the $\theta\times\theta$ image of the relaxed $R_d$. The two
components have the same state action by soundness, so products use the
same intermediate state. The only change to the induction is the strict
update. Since $E^3=E$, write the new member as $x_0x_1x_2 m x_3$ with
all $x_i\in E$. The first pair $(e,x_0)$ takes $r$ to $r'=e(r)$.
Idempotence fixes $r'$ under $e$. Each $x_i$ has the state action of $e$
by soundness, and $m$ also has it by the joint comparison at $j-1\ge2$.
From $r'$ the three remaining pairs $(e,x_i)$ admit lower-rank lifts with
the same alphabet, because $\theta$ records content. The decoded middle
has support contained in that alphabet. Apply relaxed (3) and prepend the
separate lift for $(e,x_0)$. This proves the invariant without aligning
any cut with a codeword boundary.

Substitute $a^i b$ for $a_i$ in the two profinite witnesses. The same
power argument proves agreement, and decoding from zero recovers the
old images. Now (5) again excludes the pair. The morphism varies with
the depth, but the input alphabet is always $\{a,b\}$.


## 3. A modified algorithm with one layer at level 2 and two at level 3

Replace $\mu$ by $\theta=(\mu,c)$ onto its finite image $H$. Write $c$ also
for the content of a scalar or the content of the scalar of a tuple. Project
the answer back to $M$ at the end. For each common witness this just projects
its actual set of upper images. Conversely each requested old image can be
lifted by choosing one of its actual witnesses.

The useful identity is
$$
               h^2=h\quad\Longrightarrow\quad
               (z\le_1h\ \Longleftrightarrow\ c(z)\subseteq c(h)). \tag{6}
$$
Necessity uses the one-letter tests. If $h$ has every letter of a finite
word, take one letter from each of sufficiently many successive copies of
$h$. Since $h^r=h$, this realizes the word as a scattered subword of $h$.
This proves sufficiency. For an idempotent **tuple** realized at $u$ one
may use $u^\omega$ as witness without changing either tuple or content.

### The algorithm

Use $X=H\times 2^H$ and, only for level 3, $Y=H\times 2^X$.
In each table start with the unit and the images of letters with the
successive singleton entries. Close under products. Every insertion below
changes an idempotent $(s,E)$ to $(s,E\cup EmE)$ and requires strict growth.

* For the level-2 answer use just $X$. Take $(s,E)$ already in the table
  and any $m\in H$ with $c(m)\subseteq c(s)$.
* For level 3 use **two simultaneous tables** $U_X,U_Y$.
  * In $U_Y$ take $(s,E)\in U_Y$, $m\in U_X$ with $c(m)\subseteq c(s)$.
  * In $U_X$ take $m\in H$ and require $(m,K)\in U_Y$ with $(s,E)\in K$.

In either case read subsets of the set coordinate of $X$. This uses ordinary
finite least closure, so stop when no table changes. At level 1 the one-table
rule is just unrestricted insertion from an available idempotent using any
middle in $H$. There is no need for content there.

In $Y$ the first scalar is the common lower image. The set is of **whole**
$X$ values, including their sets. This is how the algorithm preserves the
correlation left over after using (6).

### Proof

Soundness is the argument for (2). For the new test, take independent
realizations, power the first to an idempotent and apply (6) before (1).
For the joint test, one realization of $(m,K)$ supplies both witnesses.

Here is the exact structural fact used for completeness. A proof is included
in Appendix A. A family with one set at level $i$ and source $S$ is the least
closed submonoid of $U\times(H\times2^K)$ containing the unit and the letter
pairs, with an assigned collection of rules indexed by idempotent sets $E$.
Here $S(v)\subseteq K$ is either $\{\theta(v)\}$ or the values of an already
defined family. The letter value at $a$ is $(\theta(a),\{b(a)\})$ where $b(a)$
is the designated letter value of $S$. Its rule at $E$ is
$$
 h^2=h,\quad (s,E)^2=(s,E)\in P(h),\quad z\le_{i-1}h,\quad m\in S(z)
 \ \Longrightarrow\ (s,E\cup EmE)\in P(h).
$$
With all the rules, the greatest set at $u$ is
$$
                    D(u)=\bigcup_{u\le_i v}S(v). \tag{7}
$$
For one missing rule at $E$, every premise with this set survives at the
same word, as shown below.

**Deletion.** In the finite monoid $2^K$ put $d(E)=|E2^K|$. Then
$d(ABC)\le d(B)$ by image inclusion and counting. For a strict update
$G=E\cup EmE$, $EG=GE=G$. Thus $G2^K\subseteq E2^K$. If $E=GZ$,
right multiplication by $Z$ would shift the increasing chain
$E\subsetneq G\subseteq G^2\subseteq\cdots$ back one step, impossible
at eventual equality. Thus $d(G)<d(E)$. Adjoin to the family with the rule
removed all tuples with set of strictly smaller $d$ at every word. The
result is closed, multiplicative and satisfies all original rules, so
minimality proves the assertion for premises.

**Levels 1 and 2.** For the scalar source, the preimage of the finite
answer table contains the generators, is closed under products and limits
and satisfies all semantic insertion rules, by (6) at level 2. Apply (7).
For the original level-2 algorithm at cutoff 2 we instead use the actual
semantic premises and do not need a content component. For any level-2 family
$P$ on the original morphism, induct on its number of rules. For each
strict output delete its rule. The resulting $P^-$ is covered by the first
table by induction. The full level-1 family with source $P^-$ is covered
by the second table, since its test uses independent occurrences. In that
second table the inherited first set is kept at its canonical singleton.
By (7) at $z$ this supplies $q$ with scalar $\mu(z)$ and with last set
containing the premise at $h$, since $z\le_1h$. Thus the first table
contains the output. Products and limits of these generators suffice by
minimality. The empty rule set starts the induction. Taking the full family
proves $L_2=\mathcal T_2$. At cutoff 1 no level-2 insertion is possible,
and unary parity as in Section 2 shows failure.

**Level 3.** Use the same induction for an arbitrary level-3 family $P$
on $\theta$. Given a strict insertion at $h$ using $m=\theta(z)$, delete
the rule. Its premise $t$ is in $P^-(h)$, and $P^-$ is covered by $U_X$
by induction. Form the full level-2 family with source $P^-$. Every one
of its semantic rules is covered by the direct content test in $U_Y$,
by (6) and the induction hypothesis. Therefore (7) at $z$ gives
$(m,K)\in U_Y$ with $t\in K$ since $z\le_2h$. This gives the required
insertion in $U_X$. Closure under products and limits covers $P$. Apply
(7) once more with all level-3 rules. This proves exactness. The argument
uses only induction on the number of level-3 rules. The general selection
lemma is unnecessary here.

### What this changes

The two tables correspond to $3,32$. In the second table the older
level-3 set at its root has no rules and is the singleton of the scalar.
Dropping it gives exactly $Y$. The middle supplied by $U_X$ can itself
carry a nontrivial set. This is why the direct test breaks the lower bound
of Section 2. Appending a level-1 table in (2) would force the middle
to be obtained by a projection from a deeper table.

The modified proof does **not** assert that independent tests of content
work at every level. Already at level 3 take $h=(ab)^\omega$ and
$z=((ab)^\omega a)^\omega$. They have the same content, but $z$ contains
the factor $aa$ and $h$ does not. The factor test belongs to $\mathcal W_2$.
Use the syntactic morphism of $A^*aaA^*$ joined with content. Put
$e=\theta(h),m=\theta(z)$. The erroneous test would enlarge $\{e\}$ to
include $eme$. This is unsound since avoidance of $aa$ belongs to
$\mathcal W_3$. The distinction persists throughout both preimages.
More generally no single finite morphism decides $\le_2$ on all idempotent
words, since the words $(a^r b)^\omega$, $r\ge1$, are pairwise incomparable by the factor
tests $ba^r b$. This latter observation does not exclude tests depending on
a specific input and on what is asked of its witnesses.

If one makes **only** the level-2 substitution in (2), for $j\ge4$
the proof of (4) is unchanged. The two rules used there have levels $j$
and $j-1$, both at least 3. The availability proof uses direct premises
for level 2 just as for level 1, and content is preserved by erasure.
Thus this modification alone still has no uniform depth bound at level 4
or above.


## 4. Which sequences do work?

At a root of depth $n$ keep only positions $r=1,\ldots,n$ of the same
parity as $n$. Do this recursively inside each retained member, at its own depth.
The resulting finite monoid is
$$
   K_n=M\times\prod_{\substack{0\le k<n\\n-k\ \mathrm{odd}}}2^{K_k},
   \qquad K_{n+1}=K_{n-1}\times2^{K_n},\quad K_{-1}=K_0=M.
$$
This formula does not require content. A retained position $k+1$ has
$k\equiv n+1\bmod 2$. Hence $\pi_k$ from depth $n+1$ to depth $k$
is exactly the truncation needed by the second test. For level 1 use
the separate prefix table. Retain just the strings reached from $(j)$
by these tests, including the needed prefixes.

**Claim.** This preserves $L_N$ exactly for every $N$. The projection is
multiplicative. For a retained update project the test witness $q$, keeping
its last coordinate, whose members project to depth $n$. Its prefix of
length $k$ is exactly the projection at $k$. For a dropped update, or one
becoming nonstrict, use the projected old input, available at the preceding
stage by Section 1. This proves the forward simulation by induction on stages,
first with all strings. Conversely lift tuples by recursively lifting the
retained sets and filling each omitted set at position $k+1$ by the
singleton $\{b_k(s)\}$ of the scalar $s$'s canonical value. This is an
injective multiplicative section. It preserves the unit, letters, strict
updates and the two projections used in each test. Products and insertions
therefore lift. At depth one the maps are the identity. Removing tables
never consulted from the retained root computation changes nothing.

For $j=2$ the dependency is simply $2,21$. For $j=3$ it is
$$
                   3,\ 32,\ 321,\ 3212,\ 32121,\ldots
$$
Indeed at odd depth the retained positions have level 3 at the first
position and 1 thereafter. At even depth all retained positions have
level 2. Level-1 tests ask only for shorter prefixes. Thus one table per
depth suffices, and the corresponding monoid is substantially smaller.

| String | What is actually needed at its root |
|---|---|
| $32$ | Level 2 above the middle word, targeting whole level-3 tuples. |
| $321$ | Level 3 on the scalar and a level-1 set of $32$ tuples. |
| $322$ | Unneeded. The position that would request it is discarded at depth 2. |
| $3212$ | Two different level-2 sets, targeting $3$ and $321$ tuples. A projected target alone does not specify its other requirements. |
| $3222$ | Unreachable in the reduced computation. |

For instance, take the content monoid $\{1,x\}$ of a unary alphabet.
At $3212$ and root $a$, give the second set the single member $(x,\emptyset)$.
Give the fourth set the single member $(x,\emptyset,\emptyset,\emptyset)$
or $(x,\emptyset,\emptyset,\{(1,\emptyset,\emptyset)\})$.
Both members project to $(x,\emptyset)$. Only the first choice works because
the second demands a level-1 upper word of empty content above a word
containing $a$. This is a semantic example, not a reachability assertion.

In fact $L_{2r}=L_{2r-1}$ for $j=3$, $r\ge1$. At the last even depth
all retained positions are level 2, so every value is canonical. The
only possible new request at depth $2r-1$ is at the first position.
A canonical witness gives the scalar of the input as middle and forces a
canonical input, hence gives no strict increase. The shorter tables can
therefore make exactly the same derivations without the last depth.
Together with Section 2 this shows why equality across one step can be
misleading.

## 5. Identities for witnesses, and where they stop

A finite witness tree labels each vertex by a scalar and each edge by a
positive level. An assignment gives each vertex a profinite word of the
specified image and requires the indicated comparison on every edge.
For a fixed root word, a tree is true if an assignment exists. Children
are independent existential choices given their parent. Unfolding a tuple
gives this semantics. Empty sets impose no constraints. Conversely a tree
can be placed in a sufficiently long string, allocating positions to edges
with descendants before ancestors and leaving unused sets empty.

**Moving lower comparisons.** If $p\to_a v\to_b z$ with $a>b$, move the
edge to $z$, with its entire subtree, from $v$ to $p$. Indeed
$\uparrow_b p=\uparrow_b v$ for every assignment satisfying the first edge.
This preserves even the set of joint assignments. Repeating decreases the
sum of the vertex depths, until every branch has weakly increasing levels.
Identical sibling requirements can be merged for existential truth.
Reflexive requirements implied by the existing subtree at a vertex can
be dropped. A redundant direct edge along a path can use the minimum
level on that path, by inclusion and transitivity. This does not allow
deleting intermediate vertex requirements.

For instance $(s,F,\{(x,X)\})$ at $27$ has exactly the same root
realizations as $(s,F\cup X,\{(x,\emptyset)\})$. This includes arbitrary
subtrees as lower requirements when they occur in a longer prefix.
At $3212$, the level-1 obligations of the $321$ targets can move to
the root across the final 2-edge. In the parity-reduced calculation
this can be interpreted in the full representation, where the root
has that level-1 position. A new obligation there cannot simply be
ignored in the reduced representation.

**Two failures.** Put $h=(ab)^\omega$, $d=hah$. Then $h\le_2 d$ by
(1) and (6). A level-2 upper witness avoiding $aa$ exists at $h$ and
none exists at $d$, by the positive factor test for $aa$. Use a morphism
recognizing this test. Thus along equal levels the reverse transfer fails.
Also a root with two level-2 children of images $\mu(h),\mu(d)$ is feasible
at $h$, but demanding one word for those two children is impossible.

A stronger failure concerns multiplication. In the four-element free
semilattice with identity on $x,y$ take
$$
  A=(1,\{1\},\{(1,\{1,x\})\}),\qquad
  B=(1,\{1,y\},\{(1,\{1\})\})
$$
at $12$. Both are realized at the empty word under the content morphism.
Moving all inner level-1 obligations up **after** multiplication gives
$\{1,x,y\}$, whereas first moving and then multiplying gives
$\{1,x,y,xy\}$. Even if the two results happen to agree semantically
at a particular word, the displayed normalization is not multiplicative.
In fact replacing $A$ by its normalized form in the original product
and then normalizing already gives the larger set. Thus equality of these
normal forms is not a monoid congruence.

### Shared witnesses can reduce directed height

In the tables reached from $(j)$ all level-$j$ edges end at leaves.
For these trees there is an exact graph representation of directed
height at most two. Keep leaf edges. Connect the root to every other
internal vertex by a level-1 edge. Replace an edge $p\to_i v$ to an
internal child by two edges to one new sink $z$ of the same image as $v$
$$
                    p\to_i z,\qquad v\to_j z .
$$
Here $i<j$. Given the tree assignment, take $z=v$. The new root edges
follow by transitivity. Conversely $v\equiv_i z$ gives $p\le_i v$.
Thus projection onto the original vertices gives exactly the original
assignments. For general trees one may use level $j+1$ as the guard.
This is a bound on directed path length, not on the number of vertices.
The two incoming edges must have the **same** target witness. Unfolding
the graph can destroy the assertion because a common image alone need not
force agreement at a lower level. For a concrete
example, let the morphism identify all nonempty words. Fix $p=d$, $v=h$
as above, $i=2$, $j=3$. The extra edge $p\to_1 v$ holds. Two unrelated
sinks $d,h$ work. A shared one would give $d\le_2 h$, which is false.
This example concerns fixed assignments.

## 6. Repeated levels give a strict semantic depth hierarchy

There is one fixed finite transformation monoid for which no bounded
height of positive witness trees preserves all root realization sets.
In fact every bound $d\ge1$ is separated by a chain of $d+1$ level-2 edges.
This is a statement about semantic requirements, without any generability
assumption.

Take letters $a,b,c$. Use a six-state automaton with a parity bit and a flag
in {none, last letter was $a$, already seen $aa$}. The flag detects $aa$
since the last $c$ and stays set once detected. At $c$ flip the bit if $aa$
was detected and reset the flag. Let $\mu$ be the transition morphism.
Use $h,d'$ equal to $(ab)^\omega,hah$, respectively, and
$$
                         x_r=c(hc)^r .
$$
For words beginning and ending with $c$, call an interval between
consecutive $c$'s dirty if it contains $aa$. The transformation depends
only on the parity of the dirty intervals since the initial $c$ handles any
incoming flag and the final one resets it. Both parities give distinct
transformations.

Every level-2 successor of $x_r$ still begins and ends in $c$, has exactly
$r+1$ occurrences of $c$, and every interval contains all binary scattered
subwords. The endpoints are level-2 tests. Exact count and the scattered
tests localized with all $r+1$ markers are preserved by level-1 equivalence.
Dirtiness in an indicated interval is a level-2 test, using all the markers
and two adjacent $a$'s there. Thus dirty intervals persist at level 2 and
their entire pattern is frozen at levels at least 3. These assertions extend
to profinite words by the same regular tests. Each clean canonical interval
$h$ can independently be changed to $d'$ by a level-2 edge.

Every tree of height at most $d$ true at $x_{d+1}$ is true at $x_d$.
Follow a realizing assignment until the first level-1 edge on each branch.
At a vertex with $r$ steps left use on the smaller side $d$ canonical
intervals $h$ or $d'$, with matching dirty parity and at least $r$ still
clean. At a level-2 edge change just one clean interval if the parity
changes. At higher levels keep the smaller witness. All comparisons and
images are correct. At a level-1 edge the smaller parent is below the larger
one in $\le_1$ because its scattered subwords fit into the larger number of rich
intervals. Copy the larger child and its whole subtree. Different children
may make their choices independently.

But the alternating-parity chain of length $d+1$ starting with even
parity is true at $x_{d+1}$ and false at $x_d$. Each step must dirty a new
interval. This rules out even a union of shallower positive trees.
Repeated level 2 can be encoded under $3$ followed by repeated 2's using
unused empty coordinates. In the full $3212\ldots$ strings the intervening
level-1 positions can likewise be left empty. Consecutive 2-edges do not
have this encoding in the parity reduction at $j=3$. At $j=4$, however,
the reduced strings $4(32)^r$ allow the alternating chain with 3-edges
inserted between successive 2-edges. These can be realized by reflexivity
and cannot reset the dirty pattern. This still separates unbounded heights,
without asserting that the tuples occur in the finite saturation.

### Nonemptiness in a common context

Bare nonemptiness is weaker since $x_{d+1}$ already supplies the same scalar
as $x_d$. Here is a stronger obstruction when a replacement must work
inside arbitrary conjunctions at the root. We allow the morphism to
depend on $d$.

Add a letter $e$, which breaks adjacency but preserves an already detected
$aa$. Track in the morphism whether $e$ occurs and whether the word starts
and ends with $c$. Also include the transformations of an automaton
counting $c$'s up to $d+2$, with a flag for whether the preceding letter
was $e$. Overflow or any $c$ without preceding $e$ sends it to a permanent
sink. Use exactly these two transformations, the presence and endpoint
flags and an emptiness bit. On $e$-free words starting and ending with $c$ and having at least
two $c$'s, the whole counting transformation is constant sink.

For $r=d,d+1$ write $v_r=ec(hec)^r$. A level-1 child of image $\mu(v_r)$ limits the
number of $c$'s at the parent to $r+1$ because every representative has exactly
that count by the automaton from its initial state. This child works at
$x_r$. The alternating chain $T$ of length $d+1$ is labeled by the images
in the enlarged morphism along the canonical sequence of changes from
$x_{d+1}$.

Suppose $R$ of height at most $d$ could replace $T$ preserving nonemptiness
in every root context. First impose a second copy of $T$ at the root and
the child of image $\mu(v_{d+1})$. This is feasible with $T$, so also
with $R$, at some common root $u$. The spare chain forces at least $d+1$
intervals, and the child permits no more. All these intervals are initially
clean and each step dirties exactly one.

In the first $d$ steps of the spare chain delete the interval dirtied last
and its terminating $c$, at every vertex including the root. This gives
$w_0\le_2\cdots\le_2 w_d$ with the same transformations as the respective
original vertices. Indeed the deleted interval was clean and at least two
$c$'s remain. The comparisons split at corresponding $c$'s. To test any
factor language in $\mathcal W_2$ inside one interval, mark all $c$'s and
use that language in the chosen interval. Marked concatenation is closed
at this level and the decomposition is forced. Compatibility now gives
the comparisons after deletion. Also $w_0\le_1u$.

Simulate $R$ at $w_0$ as above, advancing along the $w$ chain only for a
parity change. Along edges of level at least 2 the two sides keep their
respective scattered-subword sets, so on a level-1 edge the original child
can again be copied. Thus $R$ is feasible with the smaller cap $\mu(v_d)$ by
inserting $e$ before every $c$ of $w_0$. The resulting word starts in $e$,
ends in $c$, has exactly $d+1$ markers and only clean intervals. It has
the same full transformation as $v_d$, including from noninitial states.
Yet $T$ is impossible with this cap. This proves the contextual claim,
also for unions of replacements. It does not rule out a different
algorithm answering a single existential question.


## 7. Storing fewer obligations

There is a multiplicative alternative to the nonmultiplicative union in
Section 5. Order scalars by equality. Recursively replace every power set
by the downsets of the ordered monoid from the preceding depth, ordered
by inclusion. Order products componentwise. A downset is determined by
its maximal elements, an antichain. Its product with another downset is
the downward closure of their setwise product. The unit is the principal
downset of the old unit. This is a monoid since multiplication is monotone
and $\downarrow((\downarrow F)(\downarrow G))=\downarrow(FG)$.
The letter maps use principal downsets in place of singletons.

Run (2) in this tower, interpreting multiplication by an individual
element through its principal downset. Equivalently a membership test
$t\in q_w$ asks whether some stored maximal member dominates $t$.
For every cutoff the answers satisfy
$$
             L_N\ \subseteq\ L_N^{\rm down}\ \subseteq\ \mathcal T_j .
$$
Indeed realization is inherited by smaller elements by induction on depth.
Thus the product and insertion proofs are unchanged, including the use of
arbitrary members below a maximum. Conversely the recursive map sending
a raw set to the downset generated by the images of its members is a
monoid morphism and preserves all positive tests. If projected growth
collapses, its input is available by Section 1. Induct on stages. At depth
one the scalar order is equality, so the whole requested root set is
preserved. This proves the sandwich and hence exactness in the limit.
It gives no new depth bound. In particular, there is no claim of equality
of intermediate tables or of a worst-case time improvement.

One can further allow weakening any stored tuple and adding implied
constraints given by Section 5, retaining the original operands for the
tests. Each such addition preserves soundness. Retaining the original
calculation proves completeness. This is an extra closure operation.
Erasing operands without a simulation argument is unsafe reasoning
because of the multiplication example.

## 8. What is missing at level 4?

The original rule asks for deeper tables because it has to *generate* a
joint occurrence. Moving an obligation is an identity on already given
witnesses. It does not generate that occurrence.

For example, the first four parity-reduced spaces along $4323$ are
$$
 A=M\times 2^M,\qquad B=M\times 2^A,\qquad
 C=A\times 2^B,\qquad D=B\times 2^C .
$$
At a root realizing $(b,V_3)\in D$, retain the entire $b\in B$.
Replace $V_3$ by a level-3 demand on its projection onto $A$
and a separate level-2 demand $\bigcup_{(x,L)\in V_3}L$ at the root.
This is exact by Section 5, in both directions. The next reversal of a
level-3 insertion compares by $\le_2$. The same transfer then fails
because equality of the two level-2 cones has been lost.

A particularly direct missing lemma can be stated **before** that transfer.
Take the full level-4 family $X$ with scalar source and the full level-3
family $Y$ with sole source $X$. Given $m,t$ with $t^2=t$, test whether
there exist $z,h$ with
$$
             m\in X(z),\quad t\in Y(h),\quad h^2=h,\quad z\le_2h
$$
using bounded nesting. Such a test suffices at level 4. Enumerate exactly
the strict outputs of $Y$ using this test and take product closure with
the seeds. This computes the occurrence table of $Y$ by the generator
argument in Appendix A. Read the level-4 tests from that table as in
Section 3. Indeed for any semantic level-4 insertion with premise $p\in X(v)$
and middle $\mu(u)$ with $u\le_3v$, the full $Y$ attains at $u$ a set
containing $p$. Conversely every member of such a set comes from $X$
above the very same $u$, by (7). This gives exactly the strict outputs
of $X$, so product closure with the seeds suffices again. The joint test
must be effective on the given finite descriptions, independently of the
level-4 result being sought. No test on arbitrary deleted families is needed
if this exact joint test is available.

A related approach after transfer needs a finite test of simultaneous occurrence
of $m\in S(z)$ and $t\in P(h)$ with $z\le_2h$, $h^2=h$, for the families
arising after that transfer. It must keep the level-4 requirements of $S$
on the **same** $z$ and the remaining level-3 and level-2 requirements of
$P$ on the **same** $h$. For a bounded-depth result its implementation
must not import the unbounded calculation through the descriptions of
$S,P$. Scalar level-2 pairs alone leave precisely that joint condition
unproved. The family of examples in Section 2 rules out solving this
by merely reordering the unchanged tests. It does not rule out a new
inductive invariant.

The graph representation gives a second precise question. Can a finite
saturation implement the shared targets of Section 5 while preserving
multiplication and idempotent insertion, with a bounded number of layers
and without unbounded auxiliary structures? Directed height two by itself
does not provide such an implementation.

All statements above about the shortcut (6) are for the ordinary hierarchy.
With a nontrivial group base it is possible for the first preorder to
distinguish group images even at equal content. The new algorithm has
not been justified for that setting.

## Appendix A. Why the greatest set is attained

For completeness this appendix supplies the structural argument used in
Section 3. It uses the standard compact free profinite monoid, Ramsey's
finite theorem and Simon's factorization forest theorem. It uses no
saturation-completeness theorem. We give the version with several coordinates
as well, so the dependence on the selection argument is clear.

A family at $w$ is the least closed submonoid of $U\times M_{|w|}$ containing
the letter pairs and satisfying specified insertion rules. At $w=xiy$ the
rules use a fixed family $S$ at $x$. For each chosen idempotent set $E$
at this position, insert as in Section 3 at $h^2=h$, $t^2=t\in P(h)$,
$t_x=E$, with $m\in S(z)$, $z\le_{i-1}h$. The empty-string family is
the original morphism. The same arguments work for a single power factor
whose source is any already constructed family. The scalar of each tuple
is the image of its word, by minimality.

For a position with all its rules chosen define
$D(u)=\bigcup_{u\le_i v} S(v)$. We prove
$$
       t\in P(u)\quad\Longrightarrow\quad
       t_x\subseteq D(u),\qquad t[x\mapsto D(u)]\in P(u). \tag{8}
$$
Deleting one rule at any position preserves its premises by the proof in
Section 3, since other insertions leave that position unchanged.

### Splitting and the upper bound

Every family $P$ satisfies $P(uv)=P(u)P(v)$. For the reverse inclusion
in the sense of splitting, retain exactly the pairs $(w,t)\in P$ splittable
in $P$ at every factorization of $w$. This condition is closed since cuts of a
limit can be approximated by cuts of an approximating sequence, and the
factor witnesses then have a convergent subsequence. Indeed products of
recognizable neighborhoods are open, since the concatenation of regular
languages is regular and its closure equals the product of their closures
by compactness. Products preserve the condition by comparing the given cut
with the product cut. Two cuts of one profinite word are comparable. Approximate
both cuts simultaneously on finite words using those open products and pass
to a subsequence with the same order and a convergent intervening factor.

The unit and letters split. For an insertion with output $r$ at
$h=uv=hh$, one has $tr=rt=r$. If $h=ux,v=xh$, split $t=t't''$ at $u,x$
and use $r=t'(t''r)$. In the other order split the second copy and use
$r=rt$. Thus the retained set satisfies the rules, proving splitting by
minimality.

Upper cones at level $i$ split at ordinary and marked cuts. For instance
if $uv\le_i z$, the closed sets of cuts of $z$ satisfying finitely many
level-$i$ tests of $u$ and $v$ have the finite intersection property.
Indeed concatenate the finite intersections, using that polynomial
closure of a quotienting lattice is closed under both concatenation and
marked concatenation. For ordinary concatenation one may separate the
empty second factor and mark its first letter otherwise, using left
quotients. Compactness gives the required cut. The converse uses
compatibility. The same proof with a specified letter gives the marked
form. Consequently
$$
        D(uv)=D(u)D(v),\qquad D(a)=I b(a) I,\qquad I=D(\varepsilon),
$$
where $b(a)$ is the source letter value. For the letter formula,
$S(a)=S(\varepsilon)b(a)S(\varepsilon)$ since the family is generated under
products and limits by the unit, letters and strict insertion outputs.
Indeed their closed generated submonoid satisfies every rule. A finite
product tending to the isolated letter $a$ eventually has precisely one
letter generator and all other factors over $\varepsilon$, since an
idempotent profinite word cannot be a letter. This also explains the
formula when $I$ is larger than the source unit.

Membership $m\in D(u)$ is closed in $u$ by compact projection.
The condition $t_x\subseteq D(u)$ is therefore closed, contains seeds and
is multiplicative. At a rule on this position, (1) gives
$D(h)D(z)D(h)\subseteq D(h)$, using multiplicativity and
$\uparrow_i(hzh)\subseteq\uparrow_i h$. Other positions do not change it.
Minimality proves the first assertion in (8).

### Replacement for generators

Suppose replacement fails at $(u_0,t_0)$ with $|t_0K|$ largest possible,
where $K$ is the full tuple monoid of $P$. This size cannot increase in a
product containing the given factor. It strictly decreases in any strict
insertion, by Section 3 and the product structure of right ideals.

The generating set just described is compact as a finite union of projections of the
closed sets of possible strict inputs and witnesses for each fixed finite
choice of values. For each generator $(u,t)$ with $|tK|\ge |t_0K|$,
replacement holds. For the unit, insert each member of $I$ separately
using the unit input and multiply. Such a member has a source above
$\varepsilon$ at level $i$ and hence satisfies the rule's required
comparison in $\mathcal V_i$. The product gives exactly $I$ because it
is a submonoid. Sandwiching the letter by these units treats letters.
For a strict output its premise admits replacement by maximality. If
the insertion is on the distinguished position we already have the desired
tuple. Otherwise repeat the insertion since $D(h)^2=D(h)$.

### A finite approximation preserving the distinguished rule

Fix a finite quotient $\gamma$ of $U$. Project $P$ to the product of this
quotient and $K$, then close under products and the following rule to form
$P^\gamma$ using the implication
$$
 (e,t)^2=(e,t)\in P^\gamma,\quad \gamma(z)=e,\quad m\in D(z)
 \quad\Longrightarrow\quad
 (e,t[x\mapsto E\cup EmE])\in P^\gamma,\qquad E=t_x .
$$
Every refinement projects into the coarser result. We claim
$$
 (u,t)\in P\quad\Longleftrightarrow\quad
            (\gamma(u),t)\in P^\gamma\text{ for every }\gamma . \tag{9}
$$
If false choose a counterexample to the reverse implication maximizing
$|tK|$. Separate it from $P$ by some finite quotient $\alpha$. Along a
cofinal increasing sequence of refinements $\gamma$ of $\alpha$, express the pair
as a product of original projected pairs and strict outputs. An output
$(\gamma(z),r)$ must project outside $\alpha P$, since $\alpha P$ is a
submonoid. Its input $(\gamma(z),s)$ satisfies
$|sK|>|rK|\ge |tK|$. Pass to fixed $s,r,m$ and $z\to h$. Idempotence
in the refinements gives $h^2=h$, and closedness gives $m\in D(h)$.
The inputs belong in every fixed approximation at $h$ by refinement.
Maximality gives $s\in P(h)$. Insert there, since a witness above $h$
at level $i$ passes the $\mathcal V_i$ test. Then $r\in P(h)$, contradicting
the choice of output since eventually $\alpha(z)=\alpha(h)$. This proves (9).

### Passing replacement through limits of products

Approximate $(u_0,t_0)$ by finite products of generators. Eventually the
tuple product is $t_0$, so every factor satisfies the size bound above.
Fix $\gamma$. Apply Simon's theorem to these products via the finite
monoid of pairs $(\gamma(u),t)$. There are trees of uniformly bounded height
with binary nodes and nodes whose children all have a common idempotent
image. Only the finite image labels matter for choosing the trees.

Induct on height to show that at each limit $(u,t)$ of node products
there exists $F\supseteq D(u)$ with $(\gamma(u),t[x\mapsto F])\in P^\gamma$.
Leaves use compactness of the generators and their replacement. Binary nodes
use convergent subsequences and multiplication. For higher arities fix the
common idempotent $(e,t)$ along a subsequence. On the compact closure of
all possible child products of smaller height with this image, choose bounds
constant on finitely many clopen pieces. Indeed $D(v)\subseteq F$ is an open
condition, and the other condition on the bound depends only on the common
image. Use a finite subcover refined into disjoint clopen pieces. The assigned
bounds are therefore valid also at limits.

Here are details for unbounded arity. Group consecutive children into
fixed-length blocks and a short tail. Choose the length so that each block
has a nonempty interval with idempotent product of its assigned bounds.
This follows by coloring every pair of cuts by the interval product and
taking a monochromatic triangle by finite Ramsey. Color a block by one
such idempotent $E$. Its chosen interval has a bound $E$ in the approximation,
with all other components unchanged by idempotence of the common image.

Proceed by induction on the number of block colors in the sequence.
With no blocks the tail has bounded length, so take child limits.
Otherwise keep the first block and the last block of its color. Pass to
subsequences fixing the color, chosen cuts and whether intervening pieces
are empty. If there is only one block of this color, keep it whole and
recurse on the suffix. With two distinct blocks, pass to limits child by
child in the retained blocks. The two chosen intervals both have bound $E$.
If the part between them is nonempty, take its limit $z$, with $\gamma(z)=e$.
In the approximation insert each $m\in D(z)$ separately from the same
idempotent input with set $E$, then multiply these outputs. The result
contains $ED(z)E$ because every factor contains $E$, and $E^2=E$. If there is
no intervening part use $E^2=E$ directly. Multiply by the bounded outer
pieces of the retained blocks and the result for the suffix, which has
fewer colors. This bounds $D$ of the whole limit by multiplicativity.
All empty pieces can simply be omitted.

Thus a bound exists at $(u_0,t_0)$ for every $\gamma$. The finite sets of
possible bounds decrease under refinement, so some single $F$ works for
all $\gamma$. By (9) the replacement by $F$ belongs to $P(u_0)$.
The upper inclusion already proved forces $F=D(u_0)$, a contradiction.
This proves (8), in particular (7).


## Appendix B. Completeness of (2) with level strings

For clarity, here is why the one-factor formulation used in the lower bound
is a complete algorithm in the limit. It needs no unproved commutation of
insertions. Use the families in Appendix A with the following convention.
When extending a family $S$ at string $x$ using a family $T$ at a strictly
longer string $w$ having prefix $x$, keep the rules of $S$, give the
intervening positions no rules, and add all rules at the last position of
$w\ell$ using $T$ for a chosen level $\ell$. The old prefix and its assigned
families stay unchanged.

**Selection.** From a nonempty set $B$ of families with their chosen rules
select $P$ such that for each rule at $w=xiy$ using $S$, neither $S$ nor
the deletion $P^-$ belongs to $B$. When $i>1$, the extension of $S$ by
$P^-$ at level $i-1$ must also be outside $B$.

To prove this, call $S$ admissible at $i$ if it lies outside $B$ and every
compatible extension at $\ell<i$ using a family admissible at $\ell$ also
lies outside $B$. This definition proceeds by increasing $i$. Choose a
least-depth family inadmissible somewhere. Its rules all use families
admissible at their respective levels. Either it or an extension witnessing
inadmissibility is in $B$ with this property. Among **all** such members
of $B$ minimize the numbers of chosen rules, lexicographically from $j$
down to 1. Deleting a level-$i$ rule leaves $P^-$ admissible at $i$.
Otherwise the deletion or a witnessing extension would still have the
property and a smaller count vector since only levels below $i$ can gain rules.
In particular $P^-$ is admissible at every smaller level. Admissibility
of $S$ at $i$ now excludes both $S$ and the indicated extension.

Apply this to families having some value missing at every cutoff from
the appropriate table. A strict semantic insertion at $h$ using $m\in S(z)$
has its premise $t$ at $h$ in $P^-$ by deletion. At level 1 the two smaller
claims give the first test. At $i>1$ the selected extension contains at $z$
the tuple $m$ padded by canonical singleton coordinates, by minimality of
$S$ (padding is multiplicative and preserves its rules). By (8) its last set
can be replaced by $\bigcup_{z\le_{i-1}v}P^-(v)$, containing $t$. This gives
the second test at some finite cutoff. There are only finitely many output
values for the fixed family. Success persists as the cutoff increases,
so a common cutoff suffices. Products and limits of generators then give
the whole family, a contradiction. At string $(j)$ apply (8) to the full
family with scalar source. This proves $\bigcup_N L_N=\mathcal T_j$.
Finiteness implies eventual equality for each fixed input. For $j\ge3$, Section 2
shows that the cutoff cannot be chosen before the input morphism.

The selection argument applies to the original system. The two-table
construction at level 3 needs only deletion and ordinary induction as in
Section 3. The tree identities alone change neither of these arguments.
