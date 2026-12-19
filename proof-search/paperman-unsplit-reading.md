# Paperman III · Reselecting the flanks does not suffice

Follow-up to the [19-element example](paperman-quotient-merge.md) for
[Section 4.2](../clean-13/paperman-ideals.tex). Take the quotient used to
identify factors to be the target quotient itself, $\gamma=\alpha=\mu$.

In the previous example one joint solution at the lower-height center
could be merged successfully, although a second could not. Here **every**
choice at the center fails if we retain the unsplit reading.
A different reading is needed for the second request. The two
endpoints of its requested action stay fixed.

## Construction

Use $A=\{a,b,c,d,X\}$. Let $P$ be the language avoiding the factors
$X(ab)^*X$, and $H=P\cap(A\setminus\{d\})^*$. Use the joint transition
morphism for $H,P$ and occurrence of $dd$, in that order. The automata
are given below. The monoid has 44 elements and satisfies $q^2=q^3$.

For $P$, state 1 remembers a suffix $X(ab)^*$, state 2 a suffix
$X(ab)^*a$, state 0 neither, and state 3 a violation. The automaton
for $H$ additionally sends every state to 3 on $d$. For occurrence
of $dd$, state 1 remembers a trailing $d$ and state 2 records success.
All three start at 0.

Use a leaf and a new level-two edge to a leaf. Put
$$
 s=(ab)^\omega,\qquad h=(XsXc)^\omega,\qquad g=(XsXdc)^\omega .
$$
Write $h',g'$ for the results of replacing $s$ by $sas$.
Then $h\le_2 h'$ and $g\le_2 g'$ because $a\le_1 s$, by the
unmarked-copy argument. Likewise $g\le_2 gddg$ since $dd\le_1g$.
The following strings list the images of successive states.

| Image | $H$ | $P$ | $dd$ |
|---|---|---|---|
| $e=\mu(h)=\mu(g)$ | 3333 | 3333 | 002 |
| $t=\mu(h')$ | 0303 | 0303 | 002 |
| $w=\mu(g')$ | 3333 | 0303 | 002 |
| $m=\mu(gddg)$ | 3333 | 3333 | 222 |
| $x=\mu(cdc)$ | 3333 | 0003 | 002 |

At the actual block $hgh$ ask for
$$
             \mu(d)\to m,\qquad x\to x .
$$
The readings are $m$ via $h(gddg)h$ and $w$ via $h'g'h'$, since
$eme=m$, $\mu(d)m=m$, $twt=w$ and $xw=x$. There is no forward shortcut
even in the whole monoid. Every $\mu(d)q$ sends state 1 of the last
automaton to 2, whereas $x$ sends it to 0.

This is a possible Simon block. The three factors have the same idempotent
image $e$. Approximate them by finite words of that image, take forests
of uniformly bounded height for those words, then join the three children.
In the limit we can use $h$ as the center at both ends.

## Why the merge fails for every solution

Every reading in $F=R(h)$ comes from a word omitting $d$, beginning with
$X$ and ending with $c$. All three conditions belong to $\mathcal W_2$.
In fact $F=\{e,t\}$. The initial $X$ sends states 0 and 2 to
the same state and kills state 1. The final $c$ resets all surviving
states, and both images occur via $h,h'$.
Consequently $\mu(d)\to m$ has no $F$-step, whereas $xt=x$.
The usual expansion uses $eme=m$ and gives
$$
       \mu(d)\to\mu(d)e,\qquad m\to m,\qquad x\to x .
$$
It has no forward $F$-shortcut. At $h$ the tuple $(e\,;e,e,t)$ realizes
it. Begin at $s$ with four diagonal positions and merge the last two
around $\mu(a)$ by Section 2. Multiply by diagonal $X$ on the left and
$Xc$ on the right, then take the idempotent power.

Now take **any** solution of the second request in $F$. Its reading $p$
satisfies $xp=x$. Since $x$ resets the live states of $P$, the word
yielding $p$ must satisfy $P$. It also omits $d$, hence satisfies $H$.
Every representative of $p$ therefore omits $d$. Conversely, for **any**
$q$ with $\mu(d)q=m$, every representative of $q$ must contain $d$.
The extra $d$ is needed to produce $dd$ from the initial state.
No root can have both readings, since occurrence and absence of $d$
are both in $\mathcal W_2$.

Changing either flank or the middle cannot help while retaining $p$.
The same incompatibility holds at any center whose readings include
$t$, since that center must omit $d$.

## Why splitting both is a different argument

Suppose $x f_1 b f_2=x$ with $f_1,f_2\in F$ and any middle $b$.
The first flank cannot send the initial state of $P$ to the absorbing
violation. Since it ends in $c$, it resets that state to 0.
It preserves the reset of the $dd$ automaton and $x$ already kills $H$.
Hence $x f_1=x$. Both flank requests have target $x$, so both cross
transitions exist. Neither reversing the order nor forbidding only
pairs of mutual shortcuts makes the inductive statement applicable.

The new choice $w$ nevertheless works at $hgh$. This can even be
checked without invoking attainment. At $h$ use $(e\,;e,t)$, and at
$g$ first construct $(e\,;e,e,w)$ by the same insertion at $s$ as
above, this time using $Xdc$ on the right. Merge the two diagonal
positions around $m$ at $g$. Multiplication gives $(e\,;m,w)$ at
$hgh$. Thus the example challenges the proposed proof with a fixed
quotient, not the theorem or the algorithm.

## Finite verification

```python
from functools import reduce

# H excludes d and X(ab)*X. P excludes only X(ab)*X. Last tracks dd.
reset = (0,0,2)
a = ((0,2,0,3),)*2+(reset,)
b = ((0,0,1,3),)*2+(reset,)
X = ((1,3,1,3),)*2+(reset,)
c = ((0,0,0,3),)*2+(reset,)
d = ((3,3,3,3),(0,0,0,3),(1,2,2))
one = ((0,1,2,3),)*2+((0,1,2),)

def mul(u, v):
    return tuple(tuple(t[i] for i in s) for s,t in zip(u,v))
def prod(*word):
    return reduce(mul,word,one)
def closure(gens):
    M = {one}
    while True:
        N = M | {mul(p,q) for p in M for q in gens}
        if N == M:
            return M
        M = N
M = closure((a,b,X,c,d))
assert len(M) == 44
assert all(prod(p,p) == prod(p,p,p) for p in M)
s = prod(a,b)
e = prod(X,s,X,c)
t = prod(X,s,a,s,X,c)
w = prod(X,s,a,s,X,d,c)
m = prod(e,d,d,e)
x = prod(c,d,c)
assert e == prod(X,s,X,d,c)
assert all(mul(p,p) == p for p in (s,e,t,w,m,x))
assert prod(e,m,e) == m == mul(d,m)
assert prod(t,w,t) == w != t
assert mul(x,t) == mul(x,w) == x != mul(x,e)
assert all(mul(d,p) != x for p in M)
# L includes every reading above h since those omit d, begin in X and end in c.
L = {prod(X,p,c) for p in closure((a,b,X,c))}
assert L == {e,t}
assert t == ((0,3,0,3), (0,3,0,3), reset)
assert w == ((3,3,3,3), (0,3,0,3), reset)
assert {p for p in L if mul(x,p)==x} == {t}
assert all(mul(d,p) != m for p in L)
assert all(mul(x,p)==x for p in L for q in M if prod(x,p,q)==x)
```
