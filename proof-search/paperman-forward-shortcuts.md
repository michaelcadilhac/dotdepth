# Paperman III · Keeping the bound throughout Section 4.3

This proof replaces the [shortest walk proof](paperman-shortest-walks.md)
of source `ae9e0517` in [Paperman III](../clean-13/paperman-ideals.tex).
Source `c2716b1a` updates the preview and Section 4.3. It preserves
the rooted rules, recovery, the algorithm, the group extension, the
bound and the corollary at a finite quotient.

An independent auditor accepted the implemented proof. A fresh student
read all six pages of PDF `6fc5ed18` before comparing the two versions
and preferred the new argument. The implemented passage has 463 prose
words, including an expanded proof of the corollary. See also the
[exact-root extension and the obstruction to mixing flanks](paperman-mixed-flanks.md).

## What must a reading do?

The final request is a prescribed reading $m$. At the start of a product
this asks to send $1$ to $m$. Inside a product, with prefix product $x$,
it can suffice to reach $y$ by **any** reading $p$ with $xp=y$.
A shortest path cannot have an earlier step whose source reaches a
later target in one step of the same kind.

For $F\subseteq K=K_S$ draw $x\to y$ when $y\in xF$. At a fixed
$s=(c,t)$ ask to realize each nonempty ordered list

$$
 y_i\in x_i F\quad(1\le i\le n),\qquad y_j\notin x_i F\quad(i<j)
$$

by **one** bounded derivation of $(c,t,p_1,\ldots,p_n)$ with
$x_i p_i=y_i$. No condition $p_i\in F$ is needed. In particular all
targets are distinct, so the number of positions never exceeds $|K|$.

The two places a forward shortcut could occur explain the condition.

* **Products.** Split the requested steps into $F$ then $G$. A shortcut
  in either list would give a shortcut in the original $FG$ list.
* **Merges.** For $c^2=c$ and $B\subseteq J_c$ expand each request for
  $F(BF)^*$ as a shortest alternating path, starting and ending with
  $F$. A shortcut among the $F$-steps of one path shortens it. Between
  paths it splices a prefix of the earlier path to a suffix of the later
  one, which the original list forbids. Thus all the $F$-steps together
  can be requested at once. Each path uses a consecutive group of positions.
  Merge within it around the chosen $B$-labels, which are in $J_c$.
  Neither the quotient image $c$ nor the old coordinates change.

The star describes the paths in this proof. Each application of the
finite rule still replaces two adjacent entries by one. At a Simon node
$F=R(P)\subseteq J_c$ and $J_c$ is a semigroup, so
$F(J_cF)^*=F\cup FJ_cF=R(P\cup PCP)$ for $C=\gamma^{-1}(c)$.
The proof never has to infer that the condition passes to subsets.
In particular the unit uses $B=R(\varepsilon)$ so that the exact set
needed is obtained there too.

For the finite corollary, fix every other bound (possibly absent) and
the original $D,R,J$. At each node of a finite derivation without a
bound on the chosen edge, keep a set $F$ containing the readings on it
and satisfying the condition for the remaining tuple with the bound
restored. A leaf uses a singleton, a product uses $FG$, an old merge
keeps $F$, and a merge on the chosen edge uses $F(J_cF)^*$. It contains
the unchanged entries and the merged one. At a one-position conclusion
$1\to m$ forces the exact reading $m$. Repeat one edge at a time.

## What can go wrong?

**Distinct sources and distinct targets do not suffice.** Take the unary
parity morphism $\gamma=\mu$ into the additive group of order two.
Take $T,S$ leaves and attach one level-one edge at the unit.
Here $R(\varepsilon)=K$. The requests $0\to1$ and $1\to0$ have
distinct sources and distinct targets. They require the readings
$(1,1)$ together at root image $0$. The cap is two, so a merge into
this pair of positions would require an unavailable third position.
Only diagonal tuples occur at that width. The two requests have
cross-transitions, so the condition above correctly excludes the list.

**A stronger conclusion.** One can instead ask for every list in which
no two requests admit both cross-transitions. This is the fooling-set
condition for the relation $y\in xF$. Both crosses in either product
factor imply both original crosses. Within one shortest path the forward
cross is impossible, and between paths the two crosses would splice
both ways. This tests more lists. For $K=\mathbb Z/3$, $F=\{0,1\}$
and $x_i=y_i=i$, the off-diagonal arrows form a directed cycle, so no
ordering avoids all forward shortcuts. The student preferred the ordered
version because one splice suffices and it follows the order of merges.

**Why arbitrary overlapping returns are unsafe.** In the earlier graph
proof, allowing a return across every idempotent interval of a word
would lose the nesting given by the derivation. Let $\mu$ recognize
the occurrence of $ca$ as a scattered subword, over $\{a,b,c\}$, by
its five-element syntactic monoid. Take one level-two edge to a leaf.
All its two-sided quotients and their complements belong to $\mathcal W_2$
as Boolean combinations of scattered-subword languages. Hence
$u\le_2v$ forces $\mu(u)=\mu(v)$. For any $\gamma$ refining $\mu$,
each $J_e$ is just the singleton image of $e$ under the projection.
All derivations are diagonal.

Choose a large factorial $N$ giving idempotent $\gamma$-images to
$(ab)^N$ and $(bc)^N$, and put $w=(ab)^N c(bc)^{N-1}$.
The blocks share the last $b$ of the first block. Traverse $w$, return
across the right block, traverse the shared $b$, return across the left
block, then traverse $w$ again. The return labels give the reading of
$w(bc)^N b(ab)^N w$, which contains $ca$ as a scattered subword whereas
$w$ does not. No leaf is used more than three times. Even the profinite
root can be fixed as $(ab)^\omega c(bc)^{\omega-1}$ since each quotient
admits such an $N$. This rules out that relaxation of the graph proof.

## Trial passage

The student preferred this version after the explanation of prefix
products was added. One auditor checked the direct two-step version
and another checked the shortest-path form below. Both Section 4.1 and
Section 4.2 are still needed in this proof. TeXcount gives 417 prose
words here against 557 in the previous Section 4.3, excluding headings
and mathematics. The trial has more inline formulas (79 versus 45).
No saving in pages is claimed.

The implemented preview explains that we prescribe the action of each
reading on a prefix product and keep the multiplicity bound throughout.

```tex
\subsection{Appending one reading within the bound}
Fix \(\gamma\), and write \(K=K_S,\ J_c=J_{\rho,c}\) for the new edge.
For \(F\subseteq K\) write \(x\xrightarrow{F}y\) if \(y\in xF\).
To prescribe \(m\), send \(1\) to \(m\) by right multiplication.
Splitting at intermediate products gives transitions \(x\to y\).
Given the prefix product \(x\), only \(xp=y\) is required of the reading \(p\).
We will use shortest paths, so it suffices to handle lists with no forward shortcut.

Say \(F\) works at \(s=(c,t)\) if for every nonempty list of pairs in \(K^2\)
\[
 x_i\xrightarrow{F}y_i\quad(1\le i\le n),\qquad y_j\notin x_iF\quad(i<j),
\]
we can derive within \((*)\) \((c,t,p_1,\ldots,p_n)\) with \(x_ip_i=y_i\).
Targets are distinct, hence \(n\le |K|\).

\head{Products.}
If \(F,G\) work at \(s,s'\), then \(FG\) works at \(ss'\).
Split each transition through \(z_i\in x_i F\) with \(y_i\in z_i G\).
Either shortcut \(z_j\in x_iF\) or \(y_j\in z_iG\) would give
\(y_j\in x_iFG\). Realize both lists and multiply.

\head{Merges.}
If \(F\) works, \(c^2=c\) and \(B\subseteq J_c\), then \(H=F(BF)^*\) works.
Expand each requested \(H\)-transition into a shortest alternating path
of \(F\)- and \(B\)-steps beginning and ending with \(F\).
List all \(F\)-steps in order. An \(F\)-shortcut within one path shortens it.
Between paths \(i<j\) it joins a prefix of \(i\) to a suffix of \(j\),
giving \(y_j\in x_iH\).
Realize this list jointly and merge within each path around the chosen \(B\)-labels.

\head{Covering the roots.}
For each \(s\), cover the roots \(u\) with \(\gamma(u)=c,\ t\in D_T(u)\)
by finitely many compact \(P\subseteq\gamma^{-1}(c)\) for which
\(R(P)=\bigcup_{x\in P}R(x)\) works.
Covers multiply since \(R(PQ)=R(P)R(Q)\).
Indeed for \(b\in A\cup\{\eps\}\) we have
\(R(xby)=R(x)\operatorname{diag}_S(b)R(y)\).
For \(xby\le_k w\), compactness applied to \(XbY\) for finite intersections
of languages in \(\W_k\) containing the respective flanks in their closures
gives \(w=x'by'\) with \(x\le_k x',y\le_k y'\). Now split at \(b\).
The converse follows by products.

Induct on remaining root increases of \(T\).
Each actual merge inherits the premise cover since it leaves the new positions untouched.
There are finitely many choices of edge, position, premise image and middle.
Use singletons at \(\eps,a\). Diagonal readings may be repeated.
At the unit take \(F=\{1\},\ B=R(\eps)\) in the merge argument
to obtain \(R(\eps)\), a submonoid. For \(a\) apply the marked identity with \(x=y=\eps\).

By Section~3 it remains to cover the closure of products of these generators.
Apply Simon's theorem to their images \((\gamma(u),t)\) and induct on height.
Binary nodes multiply covers. At higher arity all children have the same
idempotent image \(s=(c,t)\). Put \(C=\gamma^{-1}(c)\).
Enlarge each of the \(N\) covering sets \(P\) for smaller heights at \(s\)
to \(P\cup PCP\), since
\(R(P\cup PCP)=R(P)(J_cR(P))^*\) by \(P\subseteq C,\ C^2\subseteq C\).
In a shortest nonempty product of the enlarged sets containing the node's root,
two nonadjacent occurrences of the same set would collapse with everything
between them to one \(PCP\). Thus \(2N\) factors suffice.
The finite compact cover passes to the closure.
Take \(1\to m\) at each quotient and apply recovery.

\head{Corollary.}
At a finite quotient keep \(D,R,J\) fixed and impose \((*)\) one root edge at a time when the
conclusion has one position per edge. Indeed in any finite derivation with that
edge unrestricted and all other bounds unchanged, its readings lie in a common \(F\) working for the
remaining tuple with the bound restored, by the same leaf, product and
merge arguments. Again apply \(1\to m\).
```
