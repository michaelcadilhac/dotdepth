# How long can a chain be inside one idempotent class?

Fix the trivial base on \(A=\{a,b,c,d,\#\}\). Write
\(\mathcal V_1=\operatorname{Pol}(\{\varnothing,A^*\})\) and
\(\mathcal V_{i+1}=\operatorname{Pol}(\operatorname{Bool}(\mathcal V_i))\).
For profinite words, \(u\le_i v\) means that every \(H\in\mathcal V_i\)
with \(u\in\overline H\) also satisfies \(v\in\overline H\).
Write \(\equiv_i\) for mutual comparison. In particular,
\(u\le_3 v\) implies \(u\equiv_2 v\).

**Proposition.** There is a single morphism \(\mu:A^*\to M\) into a finite
monoid and there are distinct idempotents \(e_0,e_1\in M\) with the
following property. For every \(r\ge1\) there is an idempotent profinite
word \(h_r\) such that the longest \(\le_3\)-chain in
\([h_r]_{\equiv_2}\) whose \(\mu\)-images alternate between \(e_0\) and
\(e_1\) has \(r+1\) vertices. A chain of this length starts at \(h_r\)
and consists entirely of idempotent profinite words.

The construction uses the parity of the gaps between successive
occurrences of \(c\), as in [the level-two example](nesting-depth.md#6-repeated-levels-give-a-strict-semantic-depth-hierarchy).
Here a gap can change at level three. We count only the gaps before the
first \(\#\), so we can take an idempotent power without changing the
number of gaps being counted.

## Two possible gaps

We use the elementary facts on profinite words in
[the paper](../clean-14/paper.tex). Comparisons are compatible with
products and simultaneous limits. The closure of a regular language
is determined by any finite morphism recognizing it. In particular,
closures respect Boolean operations. We also use the lemma
[An unmarked copy](../clean-14/paper.tex#L1783). If \(h^2=h\),
\(hvh=v\) and \(h\equiv_i v\), then \(h\le_{i+1}v\).
Indeed \(h,v\) agree on \(\operatorname{Bool}(\mathcal V_i)\), so we
can apply the lemma to this Boolean algebra.

Put
\[
 b_0=(ab)^\omega,\qquad b_1=b_0 a b_0 .
\]
Both have every finite word over \(\{a,b\}\) as a scattered subword
and no other scattered subwords. Thus \(b_0\equiv_1 b_1\).
Since \(b_0b_1b_0=b_1\), the lemma gives \(b_0\le_2 b_1\).
Only \(b_1\) belongs to the closure of \(A^*aaA^*\), as is seen on
replacing each \(b_0\) by \((ab)^{n!}\).

Let \(B=\{a,b,d\}\) and put
\[
 p=b_1d,\qquad q=b_0d,\qquad U=p^\omega,\qquad V=p^{\omega-1}q p^\omega .
\]
Here \(p^{\omega-1}\) is the limit of \(p^{n!-1}\). Eventual periodicity
in each finite monoid gives \(p^{\omega-1}p=p^\omega\) and
\(p^\omega p^{\omega-1}=p^{\omega-1}\). In particular \(UVU=V\).
Both \(U,V\) have exactly \(B^*\) as their set of finite scattered
subwords, since \(p^\omega\) occurs in each and \(p\) contains all
letters of \(B\). Thus \(U\equiv_1V\) and the lemma yields \(U\le_2V\).
Conversely \(q\le_2p\), so
\[
 V\le_2 p^{\omega-1}p p^\omega=U .
\]
We now have \(U\equiv_2V\). A second application at \(U\) gives
\(U\le_3 V\).

We distinguish the gaps by the language
\[
 D=B^*d\bigl(B^*\setminus A^*aaA^*\bigr)d B^* .
\]
This language is in \(\mathcal V_3\). Indeed \(B^*\) and
\(\{\varepsilon\}\) are Boolean combinations of letter occurrence
languages, and \(A^*aaA^*=A^*a\{\varepsilon\}aA^*\) belongs to
\(\mathcal V_2\). We have \(U\notin\overline D\) and \(V\in\overline D\).
To see both assertions take
\[
 b_{0,n}=(ab)^{n!},\qquad b_{1,n}=b_{0,n}a b_{0,n},
 \qquad p_n=b_{1,n}d,\qquad q_n=b_{0,n}d .
\]
Every two occurrences of \(d\) in \(p_n^{n!}\) have an \(aa\) between
them. In \(p_n^{n!-1}q_n p_n^{n!}\), for \(n\ge2\), the last \(d\)
before \(q_n\) and the \(d\) of \(q_n\) have just \(b_{0,n}\) between
them. These sequences tend to \(U,V\), respectively, by eventual
agreement under each finite morphism.

## A fixed morphism

Use a deterministic automaton with a parity bit, initially zero, and
a deterministic automaton for \(D\) on \(B\). Before the first \(c\)
the latter is inactive. On reading \(c\), toggle the parity bit if the
automaton for \(D\) is active and in a final state. Then make it active
in its initial state. Letters of \(B\) act only on the active automaton.
On reading \(\#\), go to one of two absorbing states according to the
current parity bit. Take \(\mu\) to be the transition morphism on all
these states, with multiplication in reading order.

On a word of the form
\[
              c w_1 c \cdots w_r c\# z,\qquad w_i\in B^*,\quad z\in A^*,
\]
the transformation depends only on the parity of the number of \(w_i\)
in \(D\). Indeed, from any nonabsorbing state the first \(c\) completes
the incoming partial gap if there is one. Its contribution depends
only on that state, and the automaton for \(D\) starts afresh.
Each of the next \(r\) occurrences of \(c\) contributes exactly the
bit for its gap. The first \(\#\) then fixes the result for good.
Call the two transformations \(e_0,e_1\). They are distinct on the
initial state, and both are idempotent since their images consist
of absorbing states. Neither depends on \(r\).

## The exact length

For \(S\subseteq\{1,\ldots,r\}\), take \(Z_i=V\) for \(i\in S\)
and \(Z_i=U\) otherwise. Set
\[
       h_{r,S}=(c Z_1 c\cdots Z_r c\#)^\omega,\qquad
       h_r=h_{r,\varnothing}.
\]
Using the approximating gaps above and taking factorial powers shows
that \(\mu(h_{r,S})=e_{|S|\bmod 2}\). If \(S\subseteq S'\), then
\(h_{r,S}\le_3 h_{r,S'}\) by \(U\le_3V\), compatibility with products
and preservation under limits. Hence all these idempotents belong to
\([h_r]_{\equiv_2}\). Adding the indices one at a time gives the
claimed \(r+1\) vertices.

For the upper bound consider
\[
       X_r=\{\varepsilon\}c(B^*c)^r\# A^* .
\]
This marked product is in \(\mathcal V_2\). Since
\(h_r\in\overline{X_r}\), the entire class \([h_r]_{\equiv_2}\)
lies in \(\overline{X_r}\). For \(1\le i\le r\), let \(X_{r,i}\)
be the language obtained by replacing the \(i\)-th \(B^*\) by \(D\).
It belongs to \(\mathcal V_3\) by closure under marked products.
For \(u\in\overline{X_r}\) put
\[
                S(u)=\{i:u\in\overline{X_{r,i}}\}.
\]
On words of \(X_r\) the positions of the \(c\)'s and the first
\(\#\) determine the gaps uniquely. Therefore
\(\mu(u)=e_{|S(u)|\bmod 2}\) on these words. The same holds throughout
\(\overline{X_r}\) by taking a sequence in \(X_r\) converging to \(u\)
and using eventual agreement for \(\mu\) and the finitely many
languages \(X_{r,i}\).

If \(u\le_3 v\) in this class then \(S(u)\subseteq S(v)\).
When the two images differ the inclusion is strict. There can be at
most \(r\) strict increases, which proves the upper bound even for
chains with arbitrary profinite vertices.

## Consequence for finite descriptions

Suppose a fixed coarser class is described by a family of finite
partially ordered sets. Each vertex represents one \(\equiv_3\) class
and offers the images found there. Suppose every such description is
realizable in the coarser class, and every realizable finite chain can
be read along a nondecreasing sequence of vertices in some description.
In \([h_r]_{\equiv_2}\) one vertex cannot offer both images, since
all \(X_{r,i}\) are constant on an \(\equiv_3\) class. Reading the
alternating chain therefore requires \(r+1\) distinct vertices in
strictly increasing order. This applies in particular to rooted trees
ordered by ancestry, even when the reading may skip vertices or reuse
a vertex.

Thus the heights of these descriptions cannot be bounded uniformly over
idempotent \(\equiv_2\) classes for the fixed \(\mu\).

If we can choose the coarser class together with the witnesses, a single
\(\equiv_3\) class already offers both images. Indeed, list the languages
of \(\mathcal V_3\) and take the chain above with \(r=n+1\). Membership
in the closure of each of the first \(n\) languages can change at most
once. Two consecutive vertices therefore agree on all \(n\) languages.
Order the two vertices by their images \(e_0,e_1\) and take a subsequence
along which both converge. The limits are idempotents with these images
and agree on every language in the list. Thus the obstruction concerns
the requirement to work inside each given coarser class. It also leaves
open the case of a particular finite collection of further conditions
on that class.
