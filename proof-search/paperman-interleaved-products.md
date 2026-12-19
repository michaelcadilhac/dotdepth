# Paperman III · Attaining a single interleaved product

Implemented in the seven-page revision of III (source `fef5d3cf`).
The [current III](../clean-13/paperman-ideals.tex) uses simultaneous
equations instead. See the [comparison with IV](../clean-13/paperman-iii-iv.md).

## Review

The independent audit accepted the product proof and the finite corollary.
The student compared the trial PDF against revision `2ff794ec` and preferred
the single product. Its prefix bound and the reason for expanding are
more immediate. The two successive substitutions need greater care.
In the trial, TeXcount counted 913 prose words in the replacement of
Sections 4.2–4.6, against 1,144 in the manuscript. Both complete PDFs
ran to seven pages. With the student’s three clarifications the trial
below also compiles to seven pages and counts 933 prose words for the
same passage, a reduction of 211 words (18.4%).

The student requested an explicit tuple type to distinguish Cartesian
and setwise powers, a reminder of the change of root before the right
substitution, and motivation for treating limits after the generators.
The passage below includes these. The stronger arbitrary-list extension
is separate.

## The object

Given an old tuple at a prescribed root, can one new tuple supply the
variable factors in a product with prescribed intervening elements?
Only the value of the whole product matters. Require the sequence of
intervening elements to be minimal under deletion for that value.
This suffices for attainment since a single reading has no intervening
elements. The [earlier product calculation](paperman-idempotent-roots.md)
uses successive substitutions. Here minimality lets us perform them at
fixed width even when each substitution can move the root.

For a sequence $d=(d_1,\ldots,d_{n-1})$ in $K$, write
$F[d]=F d_1 F\cdots d_{n-1}F$, and write $p[d]$ for the corresponding
product with $p_1,\ldots,p_n$ in the variable positions. Write $e<d$
for a proper subsequence. The exact statement is
$$
\forall T,S,k,u\ \forall t\in D_T(u)\ \forall n\ge1\quad
\forall d\in K^{n-1}\ \forall m\in R(u)[d]\setminus
\bigcup_{e<d}R(u)[e]\quad
\exists p\in K^n\quad (t,p)\in D_n(u),\quad p[d]=m.
$$
The trees and lattices satisfy Section 4's hypotheses. The premise forces
$n\le |K|$. The tuple may depend on the product. This proves the
attainment theorem with its original bound. The trial passage omits the
claim about arbitrary lists of requests. The last section explains how
to recover it if needed. The existing list theorem
implies this statement by requesting each step of a chosen factorization
at its prefix product. A forward shortcut would delete intervening elements.

The [obstruction for two distinct flanks](paperman-request-paths.md)
does not apply here. To expand a product we still use the same set
$F$ at both ends, as guaranteed by the local criterion.

## Trial replacement for Sections 4.2–4.4

```tex
\subsection{Prescribing one product}\label{sec:attach}
\noindent
To obtain \(m=adb\) by a merge we need two entries in one tuple.
Any \(p,q\) with \(pdq=m\) suffice. For tuples
\(p=(p_1,\ldots,p_n)\) and \(d=(d_1,\ldots,d_{n-1})\) over \(K\) put
\[
  p[d]=p_1d_1p_2\cdots d_{n-1}p_n,\qquad
  F[d]=\{p[d]:p_i\in F\text{ for all }i\}\quad(F\subseteq K).
\]
Call \(d\) minimal for \(m\) in \(F\) if \(m\in F[d]\) and no proper
subsequence works. Then \(n\le |K|\). Equal prefix products ending
at \(p_i,p_j\) for \(i<j\) would allow deletion of \(d_i\) through
\(d_{j-1}\) with their following factors.

\head{Claim.}
For \(t\in D_T(u)\) and \(d\) minimal for \(m\) in \(R(u)\),
some \((t,p)\in D_n(u)\) has \(p[d]=m\).
Take the empty sequence for attainment.

\head{Expansion.}
Let \(F\subseteq B,\ B^2\subseteq B,\ H=F\cup FBF\).
If \(d\) is minimal for \(m\) in \(H\), insert as few elements of
\(B\) as possible into \(d\) to obtain \(e\) with \(m\in F[e]\).
This is possible by expanding each \(H\)-factor.
Mark the inserted occurrences, even when their values repeat.
Then \(e\) is minimal for \(m\) in \(F\).
Indeed, if a shorter subsequence worked, contract the surviving
insertions with their flanks using \(HBH\subseteq H\).
Losing an original occurrence would contradict minimality of \(d\).
Keeping them all would use fewer insertions.

\subsection{Attainment modulo a finite quotient}\label{sec:precision}
\noindent
Induct on the total remaining root increases, including \(|K|-n\)
on the new edge. For smaller totals the exact claim holds at every root.

Around each \(z\) choose a clopen neighborhood on which
\(R(w)\subseteq R(z)\) and \(D_r(w)\subseteq D_r(z)\)
for \(1\le r\le |K|\). Each excluded value occurs on a closed set missing \(z\).
Fix a finite quotient \(\alpha\) recognizing such a neighborhood of \(u\).

In the graph \(X\) of \(D_T\) let \(G\) consist of pairs \((v,t)\)
such that for every \(d\in K^{n-1}\) and \(m\in R(v)[d]\)
some \(v'\) with \(\alpha(v')=\alpha(v)\) gives
\[
  m\in R(v')[e]\text{ for a proper subsequence }e\text{ of }d
  \quad\text{or}\quad
  (t,p)\in D_n(v'),\quad p[d]=m .
\]
Call the first outcome a shortening. At \(v=u\) both outcomes transfer
to \(u\), so \(G=X\) suffices. Also \(G\) is open since nearby pairs
keep \(t,\alpha(v)\) and can only lose readings.

\head{Products.}
Take \((v,t),(w,s)\in G\) and \(b\in A\cup\{\eps\}\).
Put \(a=\operatorname{diag}_S(b)\). We have \(R(vbw)=R(v)aR(w)\).
Indeed for \(vbw\le_k q\), compactness applied to \(LbL'\) for finite
intersections of languages in \(\W_k\) containing the respective flanks
in their closures gives \(q=xby\) with \(v\le_k x,w\le_k y\).
Here \(\W_k\) is closed under marked and unmarked products.
Split at \(b\). The converse follows by compatibility and products.

Write \(m=f_1ag_1d_1f_2ag_2\cdots d_{n-1}f_nag_n\)
with \(f_i\in R(v),g_i\in R(w)\).
First set aside the final \(ag_n\) and apply \(G\) at \((v,t)\)
to the preceding product with intervening elements \(ag_i d_i\).
In both substitutions retain the indices of surviving occurrences.
A shortening extends by \(ag_n\) to a shortening at \(v'bw\).
Otherwise substitute the joint solution \(p_i\) for the \(f_i\).

The left root has moved to \(v'\), so the right substitution must use
the new entries \(p_i\in R(v')\).
Set aside the initial \(p_1a\) and apply \(G\) at \((w,s)\)
to the remaining product with intervening elements \(d_i p_{i+1}a\).
A shortening extends by \(p_1a\) to one at \(v'bw'\).
Otherwise multiply the two tuples
around the diagonal of \(b\). Thus \((vbw,t\operatorname{diag}_T(b)s)\in G\).
Take \(b=\eps\) for products and \(v=w=\eps\) with unit tuples for letters.

\head{Generators.}
A shortening at the root suffices, so assume \(d\) minimal there.
At \(\eps\) expand with \(F=\{1\}\) and \(B=R(\eps)\), so \(H=B\).
Start with the unit at the expanded width and merge around each insertion
by Section~\ref{sec:split}. At an old merge apply exact induction to
its premise, which has one extra old position, then Section~\ref{sec:split},
preserving all new positions. Thus \(G\) is a submonoid containing
the generators of \(X\) from Section~\ref{sec:algorithm}, a compact set
by the closed merge conditions.
It remains to handle limits of products, where new readings can appear.
```

## Application in Section 4.5

Keep the local criterion and its proof. Replace its application by

```tex
\head{Application to attainment.}
Near an idempotent \((h,t)\in X\) keep the tuple and \(\alpha\)-image fixed
and take roots in the neighborhood of \(h\) from Section~\ref{sec:precision}.
Let \(a=(v,t)\in G\) and \(b=(w,t)\) lie there.
Put \(F=R(v), B=R(h)\). Then \(F\subseteq B,\ B^2\subseteq B\) and
\[
                  R(vwv)\subseteq FBF\subseteq H=F\cup FBF\subseteq B .
\]
For \(m\in R(vwv)[d]\) a shortening in \(B\) suffices at \(h\).
Otherwise \(d\) is minimal for \(m\) in \(H\). Expand as in
Section~\ref{sec:attach}. If nothing is inserted, use \(a\in G\)
since \(\alpha(v)=\alpha(vwv)\).

Otherwise \(e\) is minimal in \(F\) and the new width \(r=|e|+1\)
satisfies \(n<r\le |K|\). Exact induction at \(v\) gives
\((t,p)\in D_r(v)\subseteq D_r(h)\) with \(p[e]=m\).
Merge at \(h\) around each insertion by Section~\ref{sec:split}.
The product remains \(m\) and \(\alpha(h)=\alpha(vwv)\).
Thus \(aba\in G\). The criterion gives \(G=X\), proving the claim.
```

## The finite corollary in Section 4.6

Keep the finite rules and the statement. Replace the proof starting at
“At each node” by

```tex
At each node of an unrestricted derivation choose on every root edge
\(\rho\) a set \(F_\rho\subseteq J_{\rho,c}\) containing its entries.
For any simultaneous choice on these edges of \(d_\rho\) minimal for
\(m_\rho\) in \(F_\rho\), require one bounded derivation with the same
\(c\) and root entry giving tuples \(p_\rho\) with entries in \(F_\rho\)
and \(p_\rho[d_\rho]=m_\rho\).

Start with diagonal singletons. At products multiply sets edgewise.
Use the product argument above with \(b=\eps\), making all left
substitutions jointly, then all right substitutions jointly.
Each intervening sequence is minimal since a shortening on either
side would shorten the original, using membership of the substituted
left entries in the left sets. At a merge on \(\rho\) replace only
\(F_\rho\) by \(F_\rho\cup F_\rho J_{\rho,c}F_\rho\).
Expand there, apply induction once to all edges and merge around
each insertion. Closure under these merges keeps the entries
in the enlarged set. For the final entries take empty sequences.
```

## Checks on occurrences and quantifiers

* In the product proof retain indices $i_1<\cdots<i_\ell$ of the
  intervening elements. On the left a shortened product, extended
  on the right, is
  $f'_1 a g_{i_1}d_{i_1} f'_2 a g_{i_2}d_{i_2}\cdots
  f'_\ell a g_{i_\ell}d_{i_\ell} f'_{\ell+1} a g_n$.
  All $f'_j$ come from one $R(v')$. On the right the extended product is
  $p_1 a g'_1 d_{i_1} p_{i_1+1}a g'_2\cdots
  d_{i_\ell}p_{i_\ell+1}a g'_{\ell+1}$.
  All $g'_j$ come from one $R(w')$. For $\ell=0$ the expressions are
  $f'_1 a g_n$ and $p_1 a g'_1$. Each choice of indices works, even
  for coincident intervening values. Both replacement roots stay in
  the required product class by compatibility of $\alpha$.
* Each application to one side uses the value of the indicated
  subproduct before substitution. The other side is fixed during that
  application. Equality of the full product follows by multiplication.
  No cancellation or preservation of partial products is assumed.
* In the expansion, record an embedding of $d$ into the chosen $e$.
  Mark the complementary occurrences as insertions, including at
  either end. For any shorter subsequence of $e$ choose an embedding
  back into $e$ and inherit these marks. Between consecutive retained
  originals, and at both ends, the surviving factors and insertions
  form a nonempty alternating product starting and ending in $F$.
  This lies in $H$ since $HBH\subseteq H$ follows from $F\subseteq B$
  and $B^2\subseteq B$. The argument covers adjacent insertions and
  repeated values, even when an inserted element equals an original.
  Actual merges consume only marked occurrences. Each replaces
  $p_i,b,p_{i+1}$ by $p_i b p_{i+1}$ and retains all other occurrences.
* The finite proof requires the extra membership $p_{\rho,i}\in F_\rho$.
  At products it follows by multiplication, and at a merge by $HBH\subseteq H$.
  If no expansion is necessary at that node, the premise derivation
  already has the requested widths and the merge can be skipped.
  The finite rules allow arbitrary premise tuples there. In the exact
  proof Section 4.1 supplies this freedom only at an idempotent root.

## Optional extension to recover every original list

Start at an arbitrary $x\in K$ and let each $d_i$ be a partial map
$K\rightharpoonup K$. Read $p$ by successively multiplying on the right
by $p_i$ and applying $d_i$ before the next multiplication. Require a
defined run ending at $m$. Minimality still bounds the width since
two equal states just after multiplications would permit deletion.
Use right multiplication by elements of $B$ for inserted maps. The
expansion argument applies unchanged, distinguishing occurrences as above.

For a product, first run the left substitutions from $x$ to the state
just before the final multiplication by $ag_n$. Each intervening map
sends $z$ to $d_i(zag_i)$ when defined. Next run the right substitutions
from $xp_1a$ to $m$ using the maps $z\mapsto d_i(z)p_{i+1}a$.
Shortenings extend by the same final or initial multiplications as before.
The other arguments only use the prescribed product through feasibility,
minimality and merging an insertion. Thus the extension holds at the same
width bound, without changing $K$ or any tuple rule.

For a feasible list $x_i\to y_i$ in $R(u)$, start at $x_1$, end at
$y_n$ and take $d_i$ defined only at $y_i$ with value $x_{i+1}$.
Any deletion of one or more maps would force some multiplication to
send $x_i$ to $y_j$ with $i<j$. Hence absence of forward shortcuts gives
minimality, and every successful run realizes the entire list.
