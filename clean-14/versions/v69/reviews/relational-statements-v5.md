# Proposed statement sequence • revised structured note

LaTeX fragments. V,W,G are calligraphic. eps is the empty word, diag is diagonal, mrg is merge, Im is image. Local reference labels are symbolic. Standard background in algebraic language theory.
~~~tex
\setlength{\abovedisplayskip}{6pt plus 2pt minus 2pt}
\setlength{\belowdisplayskip}{6pt plus 2pt minus 2pt}
{\centering\Large Separation in concatenation hierarchies\\
over bases of finite idempotent index\par}

\section{Separation and tuples of witnesses}\label{sec:trees}
\noindent
Fix a finite alphabet \(A\) and a quotienting Boolean algebra \(\V\) of regular languages.
Let \(\pi\colon\widehat{A^*}\twoheadrightarrow P\) be the quotient by agreement on \(\V\).
Put
\[
   \W_1=\Pol(\V),\qquad \W_{j+1}=\Pol(\co\W_j)\quad(j\ge1).
\]
Thus \(\W_j\) is level \(j-\tfrac12\) over \(\V\). Indeed \(\V\subseteq\co\W_1\)
gives \(\W_1\subseteq\W_2\), hence \(\W_j\subseteq\W_{j+1}\) by induction.
So \(\W_{j+1}\) contains the Boolean closure of \(\W_j\) and is the polynomial
closure of that Boolean algebra.

The base has \emph{finite idempotent index} if \(P\) has finitely many idempotents.
A language \(X\) is \(\mathcal L\)-separable from \(Y\) if some language in
\(\mathcal L\) contains \(X\) and is disjoint from \(Y\).

\begin{theorem}[Transfer]\label{thm:transfer}
Suppose \(\V\) has finite idempotent index. If \(\V\)-separation is decidable,
a single algorithm, given \(j\ge1\) and two regular languages over \(A\),
decides whether the first is \(\W_j\)-separable from the second.
Decidable \(\W_1\)-separation also suffices.
\end{theorem}

Work in \(\widehat{A^*}\), omitting hats on morphisms.
For a quotienting lattice \(\mathcal L\) of regular languages, write
\(u\le_{\mathcal L}v\) if \(u\in\overline H\) implies \(v\in\overline H\)
for every \(H\in\mathcal L\). Write \(\le_j\) for \(\le_{\W_j}\).
In particular \(u\le_\V v\) iff \(\pi(u)=\pi(v)\).

\begin{lemma}[Pairs]\label{lem:pairs}
For regular languages \(X\) and \(Y\), \(X\) is inseparable from \(Y\)
by \(\mathcal L\) iff \(u\le_{\mathcal L}v\) for some \(u\in\overline X\)
and \(v\in\overline Y\).
\end{lemma}

For a common recognizing morphism \(\mu\colon A^*\twoheadrightarrow M\)
into a finite monoid, it thus suffices to compute the pairs
\((\mu(u),\mu(v))\) with \(u\le_j v\). Separate pairs can use different
profinite words with the same image. We need several comparisons with
the same first profinite word.

\begin{definition}[Trees and realizations]\label{def:tree}
In a finite rooted tree \(T=(V,E,\lambda)\), each edge \(\rho\in E\)
points from parent to child and has label \(\lambda(\rho)=(k,n)\)
with level \(k\ge1\) and multiplicity \(n\ge1\). An \emph{input tree}
has \(n=1\) throughout. The recursion will use extra copies to form products.

Unfold each edge of multiplicity \(n\) into \(n\) copies of the entire subtree
below it, with a common parent. A \emph{realization at \(u\)} assigns profinite
words to the vertices of the unfolded tree, independently in each copy,
with \(u\) at the root and \(x\le_k y\) along each level-\(k\) edge from \(x\) to \(y\).
Apply \(\mu\) vertex by vertex to get its \emph{image}.
\[
\underbrace{\begin{tikzpicture}[baseline=(a.base),>=stealth,inner sep=1.5pt]
  \node (a) at (0,0) {\(\bullet\)};
  \node (b) at (1.55,0) {\(\bullet\)};
  \node (c) at (3.1,0) {\(\bullet\)};
  \draw[->] (a) -- node[above] {\(\scriptstyle(j,2)\)} (b);
  \draw[->] (b) -- node[above] {\(\scriptstyle(k,1)\)} (c);
\end{tikzpicture}}_{\text{tree}}
\qquad
\underbrace{\begin{tikzpicture}[baseline=(u.base),>=stealth,inner sep=1.5pt]
  \node (u) at (0,0) {\(u\)};
  \foreach \i/\y in {1/0.36,2/-0.36}{
    \node (v\i) at (1.45,\y) {\(v_{\i}\)};
    \node (w\i) at (2.9,\y) {\(w_{\i}\)};
    \draw[->] (u) -- node[fill=white] {\(\scriptstyle j\)} (v\i);
    \draw[->] (v\i) -- node[fill=white] {\(\scriptstyle k\)} (w\i);
  }
\end{tikzpicture}}_{\text{one realization}}
\quad\xrightarrow{\ \mu\ }\quad
\underbrace{(\mu(u),(\mu(v_1),\mu(w_1)),(\mu(v_2),\mu(w_2)))}_{\text{image}}.
\]
For root edges \((k_i,n_i)\) to \(S_i\) the image lies in the finite monoid
\(K_T=M\times\prod_i K_{S_i}^{n_i}\) with coordinatewise multiplication.
Each of the \(n_i\) \emph{positions} on that edge holds an entire element of \(K_{S_i}\).
\end{definition}

\begin{theorem}[Common witnesses]\label{thm:witnesses}
Under the hypotheses of Theorem~\ref{thm:transfer}, given \(\mu\) and an input
tree \(T\), we can compute the set of all realization images over all profinite roots.
\end{theorem}

We prove Theorem~\ref{thm:witnesses} in Section~\ref{sec:algorithm},
using the attainment theorem proved in Section~\ref{sec:proof}.

For \(h^2=h\) and \(h\le_k v_1,z,v_2\), compatibility gives
\(h=h^3\le_k v_1zv_2\). Keep the two flanks \(v_1,v_2\) above the same \(h\)
and supply the middle \(z\) separately.

\begin{definition}[Merge]\label{def:merge}
On a root edge \(\rho\) of \(T\) to \(S\), decrease the multiplicity
from \(n\ge2\) to \(n-1\) to obtain \(T'\). For \(1\le i<n\) define
\[
                 \mrg_{\rho,i}\colon K_T\times K_S\longrightarrow K_{T'}.
\]
In \(\mrg_{\rho,i}(p,m)\) replace the entries \(e,f\) of \(p\) at \(i,i+1\)
on \(\rho\) by \(emf\) at \(i\), keeping the other entries in order.
\end{definition}

Idea: a separate middle permits non-diagonal tuples.

At level one we will compare an idempotent root with the root of a middle
by their images in \(P\).

\begin{lemma}[Recording idempotent roots]\label{lem:delta}
For a base of finite idempotent index there is a morphism
\(\delta\colon A^*\to N\) into a finite monoid such that, for all
idempotent profinite words \(g,h\),
\[
                \delta(g)=\delta(h)\implies\pi(g)=\pi(h).
\]
\end{lemma}

Assume henceforth that \(\V\) has finite idempotent index and fix such
a \(\delta\) for \(A,\V\). We return to the effective choice of
\(\delta\) in Section~\ref{sec:uniform}.

\section{Generating tuples at a prescribed root}\label{sec:rooted}
\noindent
Replace \(\mu\) by \((\mu,\delta)\) onto its image,
still denoted by \(\mu\colon A^*\twoheadrightarrow M\), before forming
\(K_T\). We consider trees satisfying
\begin{equation}\tag{*}\label{eq:bound}
  n\le |K_S|\qquad\text{on every edge \((k,n)\) to \(S\)}.
\end{equation}
This includes all input trees. Section~\ref{sec:proof} justifies the bound.

Relational morphism τ:M⇸N on semigroups: nonempty values in N with τ(x)τ(y)⊆τ(xy); for monoids require 1∈τ(1). Im τ is the union of the values.
diag_T(u) repeats μ(u) at every unfolded vertex.
Take D_T: profinite words ⇸ K_T simultaneously least over trees satisfying (*), with closed graphs containing the diagonals, subject to rule (1): 
Finally, on a root edge \(\rho\)
labelled \((k,n)\) to \(S\), decrease \(n\ge2\) by one to obtain \(T'\).
For \(1\le i<n\) use
\begin{equation}\label{eq:rooted}
 \frac{p\in D_T(h)\qquad (h,p)^2=(h,p)\qquad h\le_k z\qquad m\in D_S(z)}
      {\mrg_{\rho,i}(p,m)\in D_{T'}(h)} .
\end{equation}
The root stays fixed. A \emph{rooted merge output} into \(T'\) is the
pair \((h,\mrg_{\rho,i}(p,m))\) obtained in this way.
Write \(G_T\) for the set of output tuples of all merges~\eqref{eq:rooted}
\emph{into} \(T\), forgetting the profinite root.

For a root edge \(\rho\) of level \(k\) to \(S\), put
\[
                    R_\rho(u)=\bigcup_{u\le_k v}D_S(v).
\]
To split a merge we shall need its premise with one flank deleted.
A projection retains any subsequence of positions on each root edge,
erasing the edge for an empty subsequence.

For each actual merge into T at h with output g, write L,R for the T-tuples obtained by deleting the right or the left flank respectively in the premise. Lg=g=gR.
Lemma (Deletion and induction for a fixed tree).
(i) Every projection of t in D_S(u) to Q belongs to D_Q(u), with root entry μ(u) and each root-edge entry in R_ρ(u). In particular every tuple is a realization image at its prescribed root.
(ii) Fix T. If C:profinite words ⇸ K_T is a relational morphism with closed graph containing the diagonal and, for every actual merge into T at h, L,R∈C(h) entails g∈C(h), then D_T⊆C.
Idea: impose conditions on all root-edge projections in the simultaneous family.
Lemma (Splitting). For b a letter or ε and all profinite x,y,
D_T(xby) ⊆ D_T(x)diag_T(b)D_T(y). In particular D_T(xy)=D_T(x)D_T(y).
Depends on (ii), cut alignment, openness.
Proposition (Generation). The graph of D_T is the closed submonoid generated by diagonal letter pairs and rooted merge outputs into T. Im D_T=⟨diag_T(A)∪G_T⟩. Direct from simultaneous leastness. The algorithm computes this finite image.
\section{The algorithm}\label{sec:algorithm}
\noindent
We compute \(G_T\) recursively. On an edge of level \(k>1\) we shall compare
roots at level \(k-1\). The other edges retain their levels. At level one
we use separation.

Fix a root edge \(\rho\) of \(T\) labelled \((k,n)\) to \(S\) with
\(n<|K_S|\). Write \(T^+\) for \(T\) with \(n\) increased by one.
Fix \(1\le i\le n\) and an idempotent \(p\in K_{T^+}\) with entries \(e,f\)
at positions \(i,i+1\) on this edge.

At level one, which part of the base image \(\pi(v)\) of a root \(v\)
do we need? In a profinite group the idempotent power identifies all elements,
since \(x^\omega=1\). One more factor gives \(x^{\omega+1}=x\) there,
while in an aperiodic profinite monoid \(x^{\omega+1}=x^\omega\).
This power suffices for the merge. Section~\ref{sec:levelone} shows why
inserting merge outputs preserves it.

\begin{lemma}[Possible entries of a merge]\label{lem:criterion}
A merge~\eqref{eq:rooted} from \(p\) can replace \(e,f\) by \(d\in K_S\)
iff \(edf=d\) and
\begin{equation}\label{eq:criterion}
 \exists v,z\in\widehat{A^*}\qquad p\in D_{T^+}(v),\quad d\in D_S(z),\quad
 \begin{cases}
       \pi(v)^{\omega+1}=\pi(z)^{\omega+1} & k=1,\\
       z\le_{k-1}v & k>1.
 \end{cases}
\end{equation}
\end{lemma}

To test the comparison at higher levels, we need to append one entry
to a tuple at a prescribed root. One could ask for a fifth rule appending
any entry available above that same root. But if \(T\) and \(S\) each
consist of a single vertex, forgetting the profinite root in the conclusions
of this rule would already ask for all \(\W_k\)-pairs. The defining conditions suffice.

\begin{theorem}[Attainment]\label{thm:attain}
Let \(T,S\) be any trees satisfying~\eqref{eq:bound} and let \(k\ge1\).
Attach \(S\) to the root of \(T\) by a new level-\(k\) edge \(\rho\)
of multiplicity one, giving \(T'\). For every \(u\in\widehat{A^*}\),
\[
                  \boxed{D_{T'}(u)=D_T(u)\times R_\rho(u).}
\]
\end{theorem}

Section~\ref{sec:proof} proves the reverse inclusion.
We use the theorem twice.

\begin{corollary}[The recursive call]\label{cor:recursive}
For \(k>1\) in~\eqref{eq:criterion}, attach \(T^+\) to the root of \(S\)
by a new edge of level \(k-1\) and multiplicity one, giving \(S'\).
Preserve all inherited multiplicities. Then~\eqref{eq:criterion} holds
iff \((d,p)\in \operatorname{Im}D_{S'}\).
\end{corollary}

\begin{corollary}[Input trees]\label{cor:input}
For an input tree \(T\) and every \(u\in\widehat{A^*}\), \(D_T(u)\)
is exactly the set of realization images at \(u\).
\end{corollary}

Example: One edge with two positions

\subsection{Computing the level-one comparison by separation}\label{sec:levelone}
\noindent
For level one, \eqref{eq:criterion} only needs the possible values of
\(\pi(u)^{\omega+1}\) at roots of each tuple. We show how to preserve
exactly these values using the finite set \(G_T\) of merge outputs.

\begin{definition}[Inserting merge outputs]\label{def:insert}
For a word \(w=a_1\cdots a_n\), let \(B_T(w)\subseteq K_T\) consist of the products
\[
       \diag_T(a_1)\cdots\diag_T(a_n)
\]
with any number of elements of \(G_T\) inserted, including at either end.
An insertion is allowed precisely when it leaves the current root entry
unchanged. Starting at \(1\) we may multiply \(s\) on the right by
\(\diag_T(a)\) on reading \(a\), or by \(g\in G_T\) without reading
a letter if \(s\) and \(sg\) have the same root entry.
\end{definition}

These transitions on \(K_T\) make each condition \(t\in B_T(w)\) regular.
Extend \(B_T\) continuously to profinite words. It is a relational morphism with closed graph. The next inclusion uses fixed-tree induction and appending one insertion.

\begin{lemma}[Powers of the base images]\label{lem:powers}
For every profinite word \(u\), \(D_T(u)\subseteq B_T(u)\).
For each fixed tuple \(t\in K_T\),
\[
 \boxed{\{\pi(u)^{\omega+1}:t\in D_T(u)\}
       =\{\pi(u)^{\omega+1}:t\in B_T(u)\}.}
\]
\end{lemma}

Example: Strict inclusion at a prescribed root

\begin{lemma}[The separation test]\label{lem:test}
For \(k=1\) in Lemma~\ref{lem:criterion}, suppose \(edf=d\).
Then~\eqref{eq:criterion} holds iff
\[
 \{x\in A^*:p\in B_{T^+}(x)\}\quad\text{is inseparable from}\quad
 \{y\in A^*:d\in B_S(y)\}
\]
by \(\V\). The same equivalence holds with \(\W_1\) in place of \(\V\).
\end{lemma}

\subsection{Computing the merge outputs and termination}\label{sec:termination}
\noindent
Assume we have a procedure for \(\V\)-separation or \(\W_1\)-separation.
For each root edge \(\rho\) of \(T\) labelled \((k,n)\) to \(S\)
with \(n<|K_S|\) and each
\(1\le i\le n\), enumerate the idempotents \(p\in K_{T^+}\).
With \(e,f\) the entries of \(p\) at \(i,i+1\), try all \(d\in K_S\)
satisfying \(edf=d\). Keep \(\mrg_{\rho,i}(p,d)\) on success.
\begin{itemize}
\setlength\itemsep{2pt}
\item For \(k=1\), compute \(G_{T^+}\) and \(G_S\) recursively, then
apply the separation test of Lemma~\ref{lem:test}.
\item For \(k>1\), make only the call for \(G_{S'}\) with \(S'\) as in
Corollary~\ref{cor:recursive}. Form \(\operatorname{Im}D_{S'}\) by Corollary~\ref{cor:forget}
and test \((d,p)\in \operatorname{Im}D_{S'}\).
\end{itemize}

\begin{lemma}[Termination]\label{lem:termination}
For every \(T\) satisfying~\eqref{eq:bound}, the recursion terminates.
\end{lemma}

\begin{proposition}\label{prop:compute}
For each \(T\) satisfying~\eqref{eq:bound} the procedure computes precisely
\(G_T\), hence also \(\operatorname{Im}D_{T}\).
\end{proposition}

\section{Proof of the attainment theorem}\label{sec:proof}

\begin{remark}
Here each \(\W_k=\Pol(\V_k)\) may use any quotienting lattice \(\V_k\)
of regular languages. No comparison between levels is needed.
\end{remark}

Fix \(k\ge1\) and a tree \(S\) satisfying~\eqref{eq:bound}. Write \(K=K_S\).
For a tree \(T\) satisfying~\eqref{eq:bound} and \(1\le n\le |K|\), write
\(D_n(u)\subseteq K_T\times K^n\) for the family obtained by adding
\emph{one} new level-\(k\) edge from the root of \(T\) to \(S\) with
multiplicity \(n\). Write \(R(u)=\bigcup_{u\le_k v}D_S(v)\).
Its graph is compact by closedness
of \(\le_k\) and of the graph of \(D_S\).
We have to prove the reverse inclusion of Theorem~\ref{thm:attain},
\[
                t\in D_T(u),\quad m\in R(u)
                \quad\Longrightarrow\quad (t,m)\in D_1(u).
\]

\subsection{At an idempotent root the input tuple need not be idempotent}\label{sec:split}
\noindent
We shall merge two positions while preserving all other entries of a
tuple. The tuple may fail the idempotence requirement of~\eqref{eq:rooted}.

\begin{lemma}\label{lem:arbitrary}
Let \(h^2=h\) and let \(T^+\) have one extra position on a root edge
\(\rho\) of \(T\), within~\eqref{eq:bound}. For any \(p\in D_{T^+}(h)\),
\(m\in R_\rho(h)\) and consecutive positions \(j,j+1\) on that edge,
\(\mrg_{\rho,j}(p,m)\in D_T(h)\).
\end{lemma}

\subsection{Which equations must one tuple solve?}\label{sec:attach}
\noindent
We want one new entry \(p\) with \(1p=m\). More generally, after a prefix
with product \(x\in K\), we want \(xp=y\) for a given \(y\in K\).
When does a merge force us to ask for two entries?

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
At \(h\) merge these entries around \(d\) by Lemma~\ref{lem:arbitrary}.
Indeed \(x(pdq)=(xa)dq=y\).

We split precisely because \(y\notin xF\), or equivalently
\(y_2\notin x_1F\). In a list of equations \(x_ip_i=y_i\), a
\emph{forward shortcut} in \(F\) is a step \(x_i\xrightarrow{F}y_j\)
with \(i<j\). If every equation is solvable in \(F\) and there is no
such shortcut, the targets are distinct, since \(y_i=y_j\) would give
a shortcut from \(x_i\) to \(y_j\).

\begin{lemma}[Expansion]\label{lem:expand}
Let \(F\subseteq B=R(h)\) with \(h^2=h\). Given a list of equations in \(K\)
individually solvable in \(FBF\) with no forward shortcut in \(B\),
keep or split each equation as above, preserving the order. The expanded
list is individually solvable in \(F\), has no forward shortcut in \(F\)
and has length \(r\le |K|\).
\end{lemma}

This bound lets us use one position per equation within~\eqref{eq:bound}.

\begin{proposition}[Simultaneous solution of the equations]\label{prop:joint}
Let \(t\in D_T(u)\), \(1\le n\le |K|\), and \(x_i,y_i\in K\) with
\[
  y_i\in x_iR(u)\quad(1\le i\le n),\qquad
  y_j\notin x_iR(u)\quad(1\le i<j\le n).
\]
There is a single tuple \((t,p_1,\ldots,p_n)\in D_n(u)\)
with \(x_ip_i=y_i\) for every \(i\).
\end{proposition}

The equation \(1p=m\) gives attainment. We prove
Proposition~\ref{prop:joint} in Sections~\ref{sec:precision} and~\ref{sec:local}.

\subsection{Attainment modulo a finite quotient}\label{sec:precision}
\noindent
Keep \(k,S\) fixed. Induct simultaneously for all \(T,n,u\) on the sum
of the remaining increases on the root edges. A root edge of \(T\) to
\(S_i\) of multiplicity \(n_i\) contributes \(|K_{S_i}|-n_i\), and
the new edge contributes \(|K|-n\). For smaller sums we have the exact
statement of Proposition~\ref{prop:joint} at every root.

For the present \(T,n\), choose around each \(z\in\widehat{A^*}\)
a clopen neighborhood on which
\begin{equation}\label{eq:neighborhood}
 R(w)\subseteq R(z),\qquad D_r(w)\subseteq D_r(z)
 \quad(1\le r\le |K|).
\end{equation}
Each excluded value occurs on a closed set missing \(z\).
Fix a finite quotient \(\alpha\) of \(\widehat{A^*}\) recognizing such
a neighborhood of the prescribed root \(u\).

\begin{definition}[Goodness modulo \(\alpha\)]\label{def:good}
Call \((v,t)\), \(t\in D_T(v)\), \emph{good} if every list of \(n\)
equations individually solvable in \(R(v)\) with no forward shortcut
anywhere in the \(\alpha\)-class of \(v\) has a joint solution there.
Explicitly, for every \(x_i,y_i\in K\) satisfying
\[
 y_i\in x_iR(v)\quad(1\le i\le n),\qquad y_j\notin x_iR(w)
 \quad(1\le i<j\le n,\ \alpha(w)=\alpha(v)),
\]
we require one \(w\) in this class and one tuple
\((t,p_1,\ldots,p_n)\in D_n(w)\) with \(x_ip_i=y_i\) for all \(i\).
\end{definition}

At \(u\), goodness gives the exact statement. Throughout its class,
\(R(w)\subseteq R(u)\) excludes every shortcut already excluded at \(u\),
and \(D_n(w)\subseteq D_n(u)\) brings the joint tuple back to \(u\).
We prove goodness first for products and generators, then for limits
of products as in the generation proposition.

\begin{lemma}[Products]\label{lem:products}
For profinite words \(v,w\) and \(b\in A\cup\{\eps\}\),
\[
                    R(vbw)=R(v)\diag_S(b)R(w).
\]
If \((v,t),(w,s)\) are good, so is \((vbw,t\diag_T(b)s)\).
\end{lemma}

\begin{lemma}[Generators]\label{lem:generators}
The unit pair, the diagonal letter pairs and all rooted merge outputs
into \(T\) are good. They form a compact set.
\end{lemma}

Taking \(b=\eps\) in Lemma~\ref{lem:products} gives goodness of products.
It remains to handle their limits, where new readings can appear.

\subsection{Limits of products}\label{sec:local}
\noindent
For nodes of arity greater than two in Simon's factorization forest
we need the following case.

\begin{lemma}[Products near an idempotent]\label{lem:many}
Let \(h^2=h\) and let \(V\) be a clopen neighborhood of \(h\)
inside its \(\alpha\)-class satisfying~\eqref{eq:neighborhood} at \(z=h\).
Fix an idempotent \(t\in K_T\). Let \(L\) be a compact set of roots
\(v\) with \((v,t)\) good. If \(L^+\subseteq V\), then \((w,t)\) is good
for all \(w\in C=\overline{L^+}\).
\end{lemma}

\begin{lemma}[Limits of products of generators]\label{lem:forest}
Every limit of products of the pairs in Lemma~\ref{lem:generators} is good.
\end{lemma}

\section{Uniformity and applications}\label{sec:uniform}
\noindent
For fixed \(A,\V\) the algorithm is uniform in the level, the tree and
the input morphism.

\begin{proposition}[Varying the alphabet and base]\label{prop:vary}
For bases of finite idempotent index, the algorithms of
Theorems~\ref{thm:transfer} and~\ref{thm:witnesses} are uniform in
\(A,\V\) as well, given effectively a procedure for \(\V\)-separation
or \(\W_1\)-separation and, in either case, a morphism \(\delta\) as
in Lemma~\ref{lem:delta} (multiplication table and letter images).
\end{proposition}

\begin{proposition}[An exact count suffices]\label{prop:count}
Given the exact number \(k=|E(P)|\) of idempotents in \(P\) and a
procedure for \(\V\)-separation, we can compute such a \(\delta\).
\end{proposition}

Let \(\mathrm{ST}\) be the trivial base \(\{\varnothing,A^*\}\),
\(\mathrm{MOD}\) the languages determined by length modulo an integer,
\(\mathrm{AMT}\) those determined by the letter counts modulo an integer,
and \(\mathrm{GR}\) all group languages. For a quotienting Boolean algebra
\(\G\) of group languages, the well-suited extension \(\G^+\) allows
insertion or removal of \(\eps\) from each language in \(\G\).

\begin{corollary}[Eight standard hierarchies]\label{cor:eight}
Separation is decidable at every positive half-level over each of
\[
\begin{array}{cccc}
 \mathrm{ST}&\mathrm{MOD}&\mathrm{AMT}&\mathrm{GR}\\
 \mathrm{ST}^+&\mathrm{MOD}^+&\mathrm{AMT}^+&\mathrm{GR}^+ .
\end{array}
\]
\end{corollary}

In particular \(\mathrm{ST}\) gives the Straubing--Th\'erien hierarchy
and \(\mathrm{ST}^+=\{\varnothing,\{\eps\},A^+,A^*\}\) gives dot-depth.

\begin{corollary}[A finite Boolean base]\label{cor:finite}
For an effectively given finite quotienting Boolean algebra \(\mathcal F\),
separation is decidable at every positive half-level over \(\mathcal F\).
The same holds over \(\G\vee\mathcal F\) for any quotienting Boolean algebra
\(\G\) of group languages with decidable separation.
\end{corollary}

\begin{corollary}[Two further bases]\label{cor:other}
Separation is decidable at every positive half-level over the piecewise
testable languages and over the commutative regular languages.
\end{corollary}

~~~
