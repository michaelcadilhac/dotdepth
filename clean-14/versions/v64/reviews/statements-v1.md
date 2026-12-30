# Statement sequence 1 • Separation in concatenation hierarchies over bases of finite idempotent index
Sections 1–5 in order. TeX notation \V, \W, \G for calligraphic V,W,G, \eps for the empty word, \mrg for merge. \head marks a run-in heading.
~~~tex

\section{Separation and tuples of witnesses}\label{sec:trees}
\noindent
Fix a finite alphabet \(A\) and a quotienting Boolean algebra \(\V\) of regular languages.
Let \(\pi\colon\widehat{A^*}\twoheadrightarrow P\) be the quotient by agreement on \(\V\).
Put
\[
   \W_1=\Pol(\V),\qquad \W_{j+1}=\Pol(\co\W_j)\quad(j\ge1).
\]
Thus \(\W_j\) is level \(j-\tfrac12\) over \(\V\).
\head{Transfer theorem.}
Suppose the base has \emph{finite idempotent index}, i.e., \(P\) has finitely many idempotents.
If \(\V\)-separation is decidable, a single algorithm, given \(j\ge1\) and two regular
languages over \(A\), decides whether the first is \(\W_j\)-separable from the second.
Decidable \(\W_1\)-separation also suffices.

\head{Pairs.}
Work in \(\widehat{A^*}\), omitting hats on morphisms.
For a quotienting lattice \(\mathcal L\), write \(u\le_{\mathcal L}v\) if \(u\in\overline H\)
implies \(v\in\overline H\) for every \(H\in\mathcal L\).
Write \(\le_j\) for \(\le_{\W_j}\). In particular \(u\le_\V v\) iff \(\pi(u)=\pi(v)\).
By compactness, regular \(X,Y\) fail to be \(\mathcal L\)-separable iff
\(u\le_{\mathcal L}v\) for some \(u\in\overline X,\ v\in\overline Y\).
For a common recognizing morphism \(\mu\colon A^*\twoheadrightarrow M\) into a finite monoid,
it thus suffices to compute the pairs \((\mu(u),\mu(v))\) with \(u\le_j v\).

\head{Trees and realizations.}
Separate pairs can use different profinite words with the same image.
We need several comparisons with the same first profinite word. View \(u\le_j v\) as a level-\(j\) edge. In a finite rooted tree \(T=(V,E,\lambda)\),
each edge \(\rho\in E\) points from parent to child and has label \(\lambda(\rho)=(k,n)\)
with level \(k\ge1\) and multiplicity \(n\ge1\). On input \(n=1\) throughout. The recursion will use extra copies to form products.
Unfold each edge of multiplicity \(n\) into \(n\) copies of the entire subtree below it,
with a common parent. A \emph{realization at \(u\)} assigns profinite words to the vertices
of the unfolded tree, independently in each copy, with \(u\) at the root and
\(x\le_k y\) along each level-\(k\) edge from \(x\) to \(y\).
Apply \(\mu\) vertex by vertex to get its image.
For root edges \((k_i,n_i)\) to \(S_i\) the image lies in
\(K_T=M\times\prod_i K_{S_i}^{n_i}\).
Each of the \(n_i\) \emph{positions} on that edge holds an entire element of \(K_{S_i}\).

\head{Common witnesses.}
For a base of finite idempotent index and either separation procedure,
we can compute all realization images given \(\mu\) and an input tree \(T\).
A single edge gives the pairs above.


\head{Merge.}
For \(h^2=h\) and \(h\le_k v_1,z,v_2\), compatibility gives
\(h=h^3\le_k v_1zv_2\). Keep the two flanks \(v_1,v_2\) above the same \(h\)
and supply the middle \(z\) separately.
On a root edge \(\rho\) to \(S\), decrease \(n\ge2\) to \(n-1\) to obtain \(T'\).
For \(1\le i<n\) define
\[
                 \mrg_{\rho,i}\colon K_T\times K_S\longrightarrow K_{T'}.
\]
In \(\mrg_{\rho,i}(p,m)\) replace \(e,f\) at \(i,i+1\) on \(\rho\) by \(emf\) at \(i\), keeping the other entries in order.

\head{Why not merge three children of \(h\)?}
Idea: use a separate middle. Merging three positions of an idempotent diagonal tuple keeps it diagonal.
\head{Recording idempotent roots.}
At level one we will compare an idempotent root with the root of a middle by their images in \(P\).
\(P\) is profinite. Fix a morphism \(\delta\colon A^*\to N\) to a finite monoid such that
For idempotent profinite words \(g,h\),
\(\delta(g)=\delta(h)\) implies \(\pi(g)=\pi(h)\).
Fix this \(\delta\) for \(A,\V\).

\section{Generating tuples at a prescribed root}\label{sec:rooted}
\noindent
Replace \(\mu\) by \((\mu,\delta)\) onto its image,
still denoted by \(\mu\colon A^*\twoheadrightarrow M\), before forming \(K_T\).
Section~\ref{sec:proof} justifies the bound
\[
  n\le |K_S|\qquad\text{on every edge \((k,n)\) to \(S\)}. \tag{*}
\]

Let \(D_T(u)\subseteq K_T\) be the least family over all such trees and roots
given by four rules on pairs \((u,t)\) with \(t\in D_T(u)\).
Start with each letter paired with its diagonal tuple and \(\eps\) with the unit.
Close under products and limits of pairs for the same tree.
Finally, on a root edge \(\rho\) labelled \((k,n)\) to \(S\), decrease \(n\ge2\) by one
to obtain \(T'\). For \(1\le i<n\) use
\begin{equation}\label{eq:rooted}
 \frac{p\in D_T(h)\qquad (h,p)^2=(h,p)\qquad h\le_k z\qquad m\in D_S(z)}
      {\mrg_{\rho,i}(p,m)\in D_{T'}(h)} .
\end{equation}
The root stays fixed. Write \(G_T\) for the set of output tuples of all
merges~\eqref{eq:rooted} into \(T\), forgetting the profinite root.
When we keep the root, the corresponding generator is the pair \((h,g)\)
with \(g\in G_T\) obtained at \(h\).

\head{Deletion, generation and splitting.}
To split a merge we shall need its premise with one flank deleted.
For \(t\in D_T(u)\), retain any subsequence of positions on each root edge,
erasing the edge for an empty subsequence. Write \(Q,q\) for the resulting
tree and tuple. The following hold for every such projection, including the identity.
\begin{enumerate}
\setlength\itemsep{2pt}
\item \(q\in D_Q(u)\) and its root entry is \(\mu(u)\).
Each entry on a level-\(k\) root edge \(\rho\) to \(S\) belongs to
\(R_\rho(u)=\bigcup_{u\le_k v}D_S(v)\).
Thus \(q\) is a realization image at \(u\), by induction on height.
\item Products of diagonal letter pairs and rooted merge outputs into \(Q\)
approximate \((u,q)\). We can choose them so that each merge factor leaves
the root entry of the preceding product unchanged and the words formed
from the letter factors alone still tend to \(u\).
\item At every marked or unmarked cut,
\[
 u=xby,\quad b\in A\cup\{\eps\}
 \qquad\Longrightarrow\qquad
 q\in D_Q(x)\operatorname{diag}_Q(b)D_Q(y),
\]
where \(\operatorname{diag}_Q(b)\) has \(\mu(b)\) at every vertex.
\end{enumerate}

Ideas: leastness, flank projections, equidivisibility and openness of cuts. Also \(D_T(xy)=D_T(x)D_T(y)\).
\head{Forgetting the root.}
Projecting the products in part 2 to the finite \(K_T\) gives
\[
 U(T)=\bigcup_u D_T(u)=\langle\operatorname{diag}_T(A)\cup G_T\rangle.
\]

\section{The algorithm}\label{sec:algorithm}
\noindent
We compute \(G_T\) recursively. To avoid calling the same level again,
we compare roots at level \(k-1\) for \(k>1\) and use separation at level one.

\head{Which entries can a merge produce?}
Fix a root edge \(\rho\) labelled \((k,n)\) to \(S\) with \(n<|K_S|\).
Write \(T^+\) for \(T\) with \(n\) increased by one. Fix \(p^2=p\in K_{T^+}\)
with entries \(e,f\) at positions \(i,i+1\) on this edge.
A merge from \(p\) can replace \(e,f\) by \(d\in K_S\) iff \(edf=d\) and
\begin{equation}\label{eq:criterion}
 \exists v,z\qquad p\in D_{T^+}(v),\quad d\in D_S(z),\quad
 \begin{cases}
       \pi(v)^{\omega+1}=\pi(z)^{\omega+1} & k=1,\\
       z\le_{k-1}v & k>1.
 \end{cases}
\end{equation}
Idea: use an idempotent power and replacement of an unmarked interior copy.
\head{Why prove attainment?}
For arbitrary trees \(T,S\) and \(k\ge1\), attach \(S\) to the root of \(T\)
by a new edge \(\rho\) of level \(k\) and multiplicity one, giving \(T'\).
\(T^\prime\) denotes the result of this attachment. The comparison with the very same root must be obtained by the existing rules.
\head{Attainment theorem.}
For this new edge with one position,
\[
                  \boxed{D_{T'}(u)=D_T(u)\times R_\rho(u).}
\]
Deletion and taking tuples apart give inclusion from left to right.
The converse, proved in Section~\ref{sec:proof}, amounts to attaching the new entry at the prescribed root.
\head{The recursive call.}
Return to the level-\(k\) edge of \eqref{eq:criterion}, \(k>1\).
The comparison \(z\le_{k-1}v\) is itself an edge.
Attach \(T^+\) to the root of \(S\) by a new edge of level \(k-1\) and
multiplicity one, giving \(S'\). By attainment,
\[
        D_{S'}(z)=D_S(z)\times\bigcup_{z\le_{k-1}v} D_{T^+}(v).
\]
Thus \((d,p)\in U(S')\) tests \eqref{eq:criterion}. All inherited multiplicities are preserved.

\head{The input tree.}
For input trees, \(D_T(u)\) consists of all realization images at \(u\) by attachment from leaves.
\head{Why restrict this last claim to input trees?}
Example statement: one edge (1,2) can give a strict subset even when two separate (1,1) edges give equality.

\subsection{Computing the level-one comparison by separation}\label{sec:levelone}
\noindent
For level one, \eqref{eq:criterion} only needs the possible values of
\(\pi(u)^{\omega+1}\) at roots of each tuple. We show how to preserve
exactly these values using the finite set \(G_T\) of merge outputs.

\head{Inserting merge outputs.}
For a word \(w=a_1\cdots a_n\), let \(B_T(w)\) consist of the products
\[
       \operatorname{diag}_T(a_1)\cdots\operatorname{diag}_T(a_n)
\]
with any number of elements of \(G_T\) inserted, including at either end.
An insertion is allowed precisely when it leaves the current root entry unchanged.
That is, starting at \(1\) we may multiply \(s\) by \(\operatorname{diag}_T(a)\)
on reading \(a\), or by \(g\in G_T\) without reading a letter if
\(s\) and \(sg\) have the same root entry.

These transitions on \(K_T\) make each condition \(t\in B_T(w)\) regular.
Extend \(B_T\) continuously to profinite words. We claim
\[
 D_T(u)\subseteq B_T(u),\qquad
 \boxed{\{\pi(u)^{\omega+1}:t\in D_T(u)\}
       =\{\pi(u)^{\omega+1}:t\in B_T(u)\}.}
\]
\head{What does an insertion preserve?}
Idea: restore actual idempotent roots. Use \(\delta\) and cyclic rotations.
\head{Why can the inclusion be strict?}
Example statement: the finite/cofinite base admits strict inclusion at a prescribed word.
\head{The separation test.}
Return to the candidate \(p,d\) in~\eqref{eq:criterion} at level one.
Compute \(G_{T^+}\) and \(G_S\) recursively. Test whether
\[
 \{x\in A^*:p\in B_{T^+}(x)\}\quad\text{is inseparable from}\quad
 \{y\in A^*:d\in B_S(y)\}
\]
by \(\V\), or alternatively by \(\W_1\).
With \(edf=d\), passing either test characterizes an actual output.
\head{Computing \(G_T\).}
For each eligible edge and position \(i\), try idempotents \(p\) with flanks
\(e,f\) at \(i,i+1\) and entries \(d\) satisfying \(edf=d\).
Use the separation test at level one and only the call to \(S'\) at higher levels.
Keep each successful \(\mrg_{\rho,i}(p,d)\). By induction on the calls
these are exactly the elements of \(G_T\).

\head{Termination.}
For this proof only, allow more moves. Record each edge by its level and
its remaining count \(|K_S|-n\). Erasing edges changes the subtree monoids,
so allow arbitrary nonnegative counts, even on new edges.
At a root edge of positive count allow descent to \(S\) and decrement
to \(T^+\) at every level. For \(k>1\) also allow attachment to \(S'\),
obtained by joining \(T^+\) to \(S\) at level \(k-1\).
Termination for these enlarged moves by induction on maximum level and erasure. This gives common witnesses and transfer subject to attainment.

\section{Proof of the attainment theorem}\label{sec:proof}
\noindent
Here each \(\W_k=\Pol(\V_k)\) may use any quotienting lattice \(\V_k\)
of regular languages. No comparison between levels is needed.
Fix a new level-\(k\) edge to \(S\). Write \(K=K_S\) and \(D_n\) for the
family obtained by adding this \emph{one} edge to \(T\) with multiplicity \(n\).
Recall the possible readings \(R(u)=\bigcup_{u\le_k v}D_S(v)\) on this edge.
The graph of \(R\) is compact. Our goal is
\[
                t\in D_T(u),\quad m\in R(u)
                \quad\Longrightarrow\quad (t,m)\in D_1(u).
\]
\subsection{At an idempotent root the input tuple need not be idempotent}\label{sec:split}
\noindent
Fix \(h^2=h\). Let \(T^+\) have one extra position on an existing root edge
\(\rho\) of \(T\), within \((*)\).
At \(h\) any \(p\in D_{T^+}(h)\) can be merged around any middle in \(R_\rho(h)\) into \(D_T(h)\). Idea: factor through an idempotent.
\subsection{Which equations must one tuple solve?}\label{sec:attach}
\noindent
We want one new entry \(p\) with \(1p=m\). More generally, after a prefix
with product \(x\), we want \(xp=y\). When does a merge force us to ask
for two entries?

Fix \(h^2=h\) and put \(B=R(h)\), so \(B^2\subseteq B\).
Suppose we have entries in \(F\subseteq B\) and can insert middles from \(B\).
Write \(x\xrightarrow{F}y\) if \(y\in xF\).
Given \(y\in xFBF\), keep the equation if \(y\in xF\).
Otherwise write \(y=xadb\) with \(a,b\in F\), \(d\in B\).
\[
  \underbrace{x\xrightarrow{F}xa}_{x_1\to y_1}
  \xrightarrow{\ d\ }
  \underbrace{xad\xrightarrow{F}y}_{x_2\to y_2}
\]
For the two outer steps we need consecutive entries \(p,q\) of
\emph{one tuple} satisfying
\[
                  xp=xa,\qquad (xad)q=y .
\]
In a list \(x_i\xrightarrow{F}y_i\), call a step
\(x_i\xrightarrow{F}y_j\) with \(i<j\) a \emph{forward shortcut}.
With no forward shortcut the targets are distinct.
\head{Expansion.}
Take equations individually solvable in \(FBF\) with no shortcut in \(B\).
Keep or split each equation as above, preserving the order.
The expanded list has no shortcut in \(F\).
Expanded length \(r\le |K|\).
\head{Claim.}
Given \(t\in D_T(u)\) and \(x_i,y_i\in K\) with
\[
  y_i\in x_iR(u)\quad(1\le i\le n),\qquad y_j\notin x_iR(u)\quad(i<j),
\]
some \((t,p_1,\ldots,p_n)\in D_n(u)\) solves all \(x_ip_i=y_i\).
The single equation \(1p=m\) gives attainment.

\subsection{Attainment modulo a finite quotient}\label{sec:precision}
\noindent
Fix \(k,S\). Induct simultaneously for all \(T,n,u\) on the sum of the
remaining increases on the root edges, including \(|K|-n\) on the new one.
For smaller sums the exact claim holds at every root.

Around each \(z\) choose a clopen neighborhood on which
\(R(w)\subseteq R(z)\) and \(D_r(w)\subseteq D_r(z)\) for \(1\le r\le |K|\).
Each excluded value occurs on a closed set missing \(z\).
Fix a finite quotient \(\alpha\) recognizing such a neighborhood of \(u\).

Call \((v,t)\), \(t\in D_T(v)\), \emph{good} if every list of \(n\) equations
individually solvable in \(R(v)\) with no shortcut anywhere in the
\(\alpha\)-class of \(v\) has a joint solution there. Explicitly, if
\[
 y_i\in x_iR(v)\quad(1\le i\le n),\qquad y_j\notin x_iR(w)
 \quad(i<j,\ \alpha(w)=\alpha(v)),
\]
we require some \(w\) in this class and
\((t,p_1,\ldots,p_n)\in D_n(w)\) with \(x_ip_i=y_i\) for all \(i\).
At \(u\) this gives the exact claim since throughout its class
\(R(w)\subseteq R(u)\) and \(D_n(w)\subseteq D_n(u)\).

\head{Products.}
For \(b\in A\cup\{\eps\}\), recall that \(\operatorname{diag}_T(b)\)
has \(\mu(b)\) at every vertex. For good \((v,t),(w,s)\) we show
\((vbw,t\operatorname{diag}_T(b)s)\) good.
Put \(a=\operatorname{diag}_S(b)\). Then \(R(vbw)=R(v)aR(w)\).
Depends on marked and unmarked product closure and splitting.
\head{Generators.}
Unit and rooted merge generators are good. Ideas: expand at the unit, induct at an old edge, use arbitrary merges. The generator set is compact.
\subsection{Limits of products}\label{sec:local}
\noindent
For nodes of arity greater than two in Simon's factorization forest we need the following case.
At \(h^2=h\) choose a neighborhood \(V\) as in Section~\ref{sec:precision}
inside its \(\alpha\)-class. Fix \(t^2=t\in K_T\).
Let \(L\) be a compact set of roots \(v\) with \((v,t)\) good.
If all nonempty products over \(L\) lie in \(V\), we show that
\((w,t)\) is good throughout \(C=\overline{L^+}\).
\head{The equations.}
Idea: use expansion with \(F=R(v)\subseteq B=R(h)\) for a representative of a relatively clopen piece of \(L\), induct for longer lists.
\head{The products.}
Idea: a bounded number of blocks with endpoints in the same piece.
\head{Simon’s factorization forest theorem.}
All pairs are good by bounded height with labels \((\beta(v),t)\) for a finite quotient recognizing neighborhoods as above. Use the preceding limit statement at high arity.

\section{Uniformity and applications}\label{sec:uniform}
\noindent
For fixed alphabet \(A\) and base \(\V\) the algorithm is uniform in the level, the tree and the
input morphism. Its dependence on \(A,\V\) consists of the separation
procedure and the morphism \(\delta\) from Section~\ref{sec:trees} (multiplication table and
letter images). Given these data effectively, it is uniform in
the alphabet and base as well.

\head{An exact count suffices.}
Let \(k=|E(P)|\) count the idempotents in the quotient \(\pi\) by agreement on \(\V\).
Given \(k\) and \(\V\)-separation, we can compute such a \(\delta\).
\head{Eight standard hierarchies.}
Separation is decidable at every positive half-level over each of
\[
\begin{array}{cccc}
 \mathrm{ST}&\mathrm{MOD}&\mathrm{AMT}&\mathrm{GR}\\
 \mathrm{ST}^+&\mathrm{MOD}^+&\mathrm{AMT}^+&\mathrm{GR}^+ .
\end{array}
\]
In the first row take respectively the trivial base \(\{\varnothing,A^*\}\),
languages determined by length modulo an integer, languages determined
by the letter counts modulo an integer, and all group languages.
Known separation for these group bases. Use trivial \(\delta\) for any group base \(\G\), nonemptiness for its well-suited extension \(\G^+\) allowing modification at \(\eps\).
In particular \(\mathrm{ST}\) gives the Straubing--Th\'erien hierarchy
and \(\mathrm{ST}^+=\{\varnothing,\{\eps\},A^+,A^*\}\) gives dot-depth.

\head{A finite Boolean base.}
For an effectively given finite quotienting Boolean algebra \(\mathcal F\),
take the joint recognizing morphism of its languages. Separation is immediate
by enumeration. The same morphism serves as \(\delta\) for \(\G\vee\mathcal F\).
\(\G\)-separation suffices on the join.
\head{Two further bases.}
In both cases take \(\delta\) mapping a word to its set of letters.
\begin{itemize}
\setlength\itemsep{2pt}
Piecewise testable languages and commutative regular languages have finite idempotent index and decidable separation (known separation results, via recognizable separation of semilinear Parikh images in the second case).
~~~

