# Paperman III · Why refine before merging?

In [Paperman III, §4.2](../clean-13/paperman-ideals.tex) a tuple is
sought modulo a prescribed finite quotient $\alpha$. We use a finer
$\gamma$ to decide when roots are close enough to merge. The direct
substitution $\gamma=\alpha$ in the assertion about merging split pairs
can fail for a single merge, even for idempotent roots and an aperiodic
ten-element monoid satisfying $x^2=x^3$.

## Two roots with the same image

Take $A=\{a,b,c\}$. Let $\alpha=\mu$ be the joint transition morphism
for the two languages

* words containing neither $b$ nor the factor $aa$,
* words containing the factor $bb$.

For the first automaton, states $0,1$ remember whether the last letter
was $a$, and $2$ records a violation. For the second, $0,1$ remember
whether the last letter was $b$, and $2$ records success. Both start
at $0$, and $2$ is absorbing in each.

Put $h=a^\omega$, $g=(aba)^\omega$, and
$$
e=\mu(h)=\mu(g),\qquad t=\mu((ac)^\omega),\qquad
m=\mu(gbbg).
$$
Writing a transformation by its values on $0,1,2$, the images are
$e=(222,002)$, $t=(022,002)$ and $m=(222,222)$.
In particular $e^2=e$, $t^2=t$ and $eme=m$.

Use a level-one edge to a leaf and a level-two edge to a leaf with
two positions. At $h$ the tuple $(e,t,e,e)$ is in the exact family.
Indeed insert $c$ at the unit on the first edge, multiply on the left
by the diagonal $a$, then take the idempotent power. The second edge
has stayed diagonal. Meanwhile $bb\le_1 g$, so $g\le_2 gbbg$ by the
unmarked-copy argument. Thus $m\in R(g)\subseteq J_e$ for the second
edge when $\gamma=\alpha$.

Merging the two $e$'s around $m$ would give $(e,t,m)$. No root $u$
can realize this tuple. The level-one reading $t$ forces $u$ to omit
$b$ since containing $b$ is a level-one language. The level-two reading
$m$ forces $u$ to contain $b$ since omitting $b$ is a level-two language.
The finite merge can thus produce a tuple absent even from the projection
of the exact graph over **all** roots.

This rules out the unrestricted transfer of a merge using a middle from
$J_e$ at the same quotient. The middle here comes from a root that
cannot carry the old reading $t$. It leaves open a different argument
requiring the middle root to carry the old tuple as well. In particular
the example does not refute the finite corollary, which compares two
finite derivation systems.

## Checking the monoid

The following Python computes the image with multiplication in reading
order. The first component of $\mu(a)$ sends $0$ to $1$ and $1$ to $2$.
The first component of $\mu(b)$ sends both to $2$.

```python
one = (0, 1, 2, 0, 1, 2)
a = (1, 2, 2, 0, 0, 2)
b = (2, 2, 2, 1, 2, 2)
c = (0, 0, 2, 0, 0, 2)

def mul(x, y):
    return tuple(y[3 * (i // 3) + x[i]] for i in range(6))

M = {one}
while True:
    N = M | {mul(x, y) for x in M for y in (a, b, c)}
    if N == M:
        break
    M = N
assert len(M) == 10
assert all(mul(x, x) == mul(mul(x, x), x) for x in M)
e = mul(a, a)
assert e == mul(mul(a, b), a) == (2, 2, 2, 0, 0, 2)
t = mul(a, c)
assert mul(t, t) == t == (0, 2, 2, 0, 0, 2)
m = mul(mul(e, mul(b, b)), e)
assert mul(mul(e, m), e) == m == (2, 2, 2, 2, 2, 2)
```

## Even a request from an actual block can have a bad choice of flanks

Here the middle root **does** carry the old tuple. Both requested steps
occur at a product $hgh$ of three factors of the same idempotent image.
The obstruction is to retaining an arbitrary joint solution of the
split list. Another joint solution works.

Take $A=\{a,b,c,d,X\}$ and the joint transition morphism for

* $H$, the words avoiding $d$ and every factor in $X(ab)^*X$,
* the words containing the factor $dd$.

The first automaton has states $0,1,2,3$. Before a violation, states
$1,2$ record a suffix in $X(ab)^*$ or $X(ab)^*a$ respectively, and $0$
means neither. State $3$ is the absorbing violation. For the second
automaton use the preceding three-state construction with $d$ replacing
$b$. Both start at $0$. The image has 19 elements and satisfies $x^2=x^3$.

Take $\gamma=\alpha=\mu$. Put
$$
s=(ab)^\omega,\quad h=(XsXc)^\omega,\quad g=(XsXdc)^\omega,
\qquad e=\mu(h)=\mu(g)=\mu(XX).
$$
Let $t=\mu((XsasXc)^\omega)$ and $m=\mu(gddg)$.
In the two automata $e=(3333,002)$, $t=(0303,002)$ and $m=(3333,222)$.
In particular $et=e$, $eme=m$, and $e,t,m$ are idempotent.

Use a leaf as the old tree, so the old tuple at both roots is $e$.
Add a single level-two edge to a leaf. Since $dd\le_1 g$ we have
$g\le_2 gddg$, whence $m\in R(g)$. At $hgh$ consider
$$
 \mu(d)\longrightarrow m,\qquad e\longrightarrow e.
$$
They use $m$ via $h(gddg)h$ and the diagonal reading $e$, respectively.
There is no forward shortcut even in $J_e$. Every transformation in
$\mu(d)M$ sends state $1$ of the second automaton to $2$, whereas $e$
sends it to $0$.

These factors can occur at a Simon node in the limit. Approximate
each of $h,g,h$ by finite words of common idempotent image $e$.
Join their bounded-height forests under one node. The center $h$ is
a lower-height limit, and $hgh\in UCU$ for every neighborhood $U$
of that center in the class $C$.

No reading at $h$ contains $d$, since absence of $d$ is in $\mathcal W_2$.
Thus the first request cannot be met there directly. Split it into
two steps around $m$ using $eme=m$. The requested steps at $h$ are
$$
 \mu(d)\to\mu(d)e,\qquad m\to m,\qquad e\to e.
$$
There is no forward shortcut in $R(h)$. A word beginning with a single
$d$ followed by a $d$-free word cannot contain $dd$. Also
$e\notin\mu(d)M$ and $mM=\{m\}$.

The split list admits $(e\,;e,e,t)$ at $h$. To see this directly,
start at $s$ with four diagonal positions. Since $a\le_1s$, Section 2
permits merging the last two around $\mu(a)$, giving $\mu(sas)$ there.
Multiply by the diagonal $X$ and $X$ followed by $c$ on the two sides
and take the idempotent power. The last step is met because $et=e$.
Merging the first two positions around $m$ would now give
$(e\,;m,t)$, impossible at any root. The $m$-reading forces $d$
to occur and the $t$-reading forces it to be absent. Both occurrence
and absence of $d$ belong to $\mathcal W_2$.

In contrast the diagonal $(e\,;e,e,e)$ also solves the split list.
The resulting tuple $(e\,;m,e)$ is attainable at $hgh$. For a direct
derivation, merge a diagonal pair around $m$ at $g$, keeping one
diagonal position. Then multiply by diagonal tuples at $h$ on both sides.

Thus dropping the refinement from the rule in §4.2 is invalid **even
when the original requests come from the block and the old tuple is
shared**. This does not exclude an argument that selects flanks more
carefully or recomputes the unsplit entries while preserving their
prescribed actions.

### Reproduction of the 19-element calculation

```python
from functools import reduce
unit = (0,1,2,3,0,1,2)
reset = (0,0,2)
a = (0,2,0,3)+reset
b = (0,0,1,3)+reset
X = (1,3,1,3)+reset
c = (0,0,0,3)+reset
d = (3,3,3,3,1,2,2)

def mul(x,y):
    return tuple(y[j] for j in x[:4]) + tuple(y[4+j] for j in x[4:])
def prod(*w):
    return reduce(mul,w,unit)
M = {unit}
while True:
    N = M | {mul(x,y) for x in M for y in (a,b,X,c,d)}
    if N==M: break
    M=N
s = prod(a,b)
e = prod(X,s,X,c)
t = prod(X,s,a,s,X,c)
m = prod(e,d,d,e)
print(len(M),s,e,t,m)
assert all(mul(x,x)==prod(x,x,x) for x in M)
assert e==prod(X,s,X,d,c)
assert all(mul(x,x)==x for x in (s,e,t,m))
assert mul(d,m)==m and prod(e,m,e)==m
assert t==(0,3,0,3,0,0,2) and m[4]==2
assert all(mul(d,x)!=t for x in M)
assert all(x[0]==3 for x in M if mul(d,x)==m)
assert prod(X,X)==e
assert prod(e,t)==e
assert all(mul(d,x)!=e for x in M)
assert all(mul(d,x)!=m for x in M if x[5]!=2)
assert all(x[4]!=2 for x in M if x[0]!=3)
```
