# Claims for the complete proof · revision 17

The agreed background is standard algebraic language theory. All lattices contain the empty and full languages, quotienting is two-sided, and polynomial closure of a quotienting lattice of regular languages is such a lattice closed under both marked and ordinary products. The quotient P is profinite. All finite morphisms extend continuously. Powers are defined by factorial limits. A recognizable set of profinite words is a clopen, equivalently the closure of its regular trace. A presentation of a finite Boolean algebra here yields a complete finite list with recognizers. These are statement extracts with local definitions. The two proposed conclusions and the local product identity are included without proofs.

~~~tex
\DeclareMathOperator{\mrg}{merge}
\newcommand{\eps}{\varepsilon}
\newcommand{\Pol}{\operatorname{Pol}}
\newcommand{\co}{\operatorname{co}}
\newcommand{\V}{\mathcal V}
\newcommand{\W}{\mathcal W}
\newcommand{\G}{\mathcal G}
\DeclareMathOperator{\diag}{diag}
\DeclareMathOperator{\im}{Im}
\newcommand{\relto}{\rightsquigarrow}

\section{Separation and tuples of witnesses}\label{sec:trees}
\noindent
Fix a finite alphabet \(A\) and a quotienting Boolean algebra \(\V\) of regular languages.
Let \(\pi\colon\widehat{A^*}\twoheadrightarrow P\) be the quotient by agreement on \(\V\).
Put
\[
   \W_1=\Pol(\V),\qquad \W_{j+1}=\Pol(\co\W_j)\quad(j\ge1).
\]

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

Let \(\mu\colon A^*\twoheadrightarrow M\) be a morphism onto a finite monoid.
\begin{definition}[Trees and realizations]\label{def:tree}
In a finite rooted tree \(T\), each edge points from parent to child
and has label \((k,n)\)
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

\begin{definition}[Merge]\label{def:merge}
On a root edge \(\rho\) of \(T\) to \(S\), decrease the multiplicity
from \(n\ge2\) to \(n-1\) to obtain \(T'\). For \(1\le i<n\) define
\[
                 \mrg_{\rho,i}\colon K_T\times K_S\longrightarrow K_{T'}.
\]
In \(\mrg_{\rho,i}(p,m)\) replace the entries \(e,f\) of \(p\) at \(i,i+1\)
on \(\rho\) by \(emf\) at \(i\), keeping the other entries in order.
\end{definition}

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
\begin{equation*}\tag{*}\label{eq:bound}
  n\le |K_S|\qquad\text{on every edge \((k,n)\) to \(S\)}.
\end{equation*}
This includes all input trees. Section~\ref{sec:proof} justifies the bound.

We use Tilson's notion of a \emph{relational morphism} (Chapter~XII of
Eilenberg, 1976). For monoids \(M,N\), a relational morphism
\(\tau\colon M\relto N\) assigns to each \(m\in M\) a nonempty subset
\(\tau(m)\subseteq N\) so that its graph is a submonoid of \(M\times N\).
Thus \(1_N\in\tau(1_M)\) and \(\tau(m)\tau(m')\subseteq\tau(mm')\).
Write \(\im\tau=\bigcup_{m\in M}\tau(m)\).

Let \(\diag_T\colon\widehat{A^*}\to K_T\) be the continuous morphism
whose value at \(u\) has \(\mu(u)\) at every vertex of the unfolded tree.
To describe merges \emph{into} \(T\), take a root edge \(\rho\) labelled
\((k,n)\) to \(S\) with \(n<|K_S|\). Write \(T^+\) for \(T\) with
\(n\) increased by one. At any \(1\le i\le n\) we can merge from
\(T^+\) into \(T\) on this edge.

\begin{definition}[Tuples at a prescribed root]\label{def:family}
Define \(D_T\colon\widehat{A^*}\relto K_T\) recursively.
Its graph is the closed submonoid generated by the diagonal letter pairs
\((a,\diag_T(a))\), \(a\in A\), and all \emph{rooted merge outputs}
\((h,g)\) given by
\begin{equation}\label{eq:rooted}
 g=\mrg_{\rho,i}(p,m),\qquad
 h^2=h,\quad p^2=p\in D_{T^+}(h),\quad h\le_k z,\quad m\in D_S(z),
\end{equation}
over all \(\rho,i\) as above and profinite words \(h,z\).
\end{definition}

\begin{corollary}\label{cor:projection}
The finite monoid \(\im D_T\) is generated by \(\diag_T(A)\) and the
tuples \(g\) in~\eqref{eq:rooted}, forgetting the profinite roots.
\end{corollary}

For a root edge \(\rho\) of level \(k\) to \(S\), put
\[
                    R_\rho(u)=\bigcup_{u\le_k v}D_S(v).
\]
A projection retains any subsequence of positions on each root edge,
erasing the edge for an empty subsequence.

\begin{lemma}[Deletion]\label{lem:deletion}
Let \(t\in D_T(u)\). Every projection to a tree \(Q\), including the
identity, gives a tuple in \(D_Q(u)\) with root entry \(\mu(u)\) and
each entry on a root edge \(\rho\) in \(R_\rho(u)\). In particular
\(t\) is a realization image at \(u\).
\end{lemma}

\begin{lemma}[Splitting]\label{lem:split}
At every marked or unmarked cut,
\[
 u=xby,\quad b\in A\cup\{\eps\}
 \qquad\Longrightarrow\qquad
 D_T(u)\subseteq D_T(x)\diag_T(b)D_T(y).
\]
In particular \(D_T(xy)=D_T(x)D_T(y)\).
\end{lemma}

\begin{lemma}[Appending an idempotent root]\label{lem:append}
For a merge~\eqref{eq:rooted} with rooted output \((h,g)\) and any
\(v\) with \(p\in D_{T^+}(v)\),
\[
 g\in D_T(vh),\qquad
 \pi(vh)=\pi(v)^{\omega+1}.
\]
\end{lemma}

\section{Computing the image}\label{sec:algorithm}

\begin{proposition}\label{prop:compute}
Under the hypotheses of Theorem~\ref{thm:transfer}, given \(\mu\) and
any tree \(T\) satisfying~\eqref{eq:bound}, we can compute \(\im D_T\).
\end{proposition}

\begin{theorem}[Attainment]\label{thm:attain}
Let \(T,S\) be any trees satisfying~\eqref{eq:bound} and let \(k\ge1\).
Attach \(S\) to the root of \(T\) by a new level-\(k\) edge \(\rho\)
of multiplicity one, giving \(T'\). For every \(u\in\widehat{A^*}\),
\[
 \boxed{D_{T'}(u)=D_T(u)\times R_\rho(u)},\qquad
 R_\rho(u)=\bigcup_{u\le_k v}D_S(v).
\]
\end{theorem}

\begin{corollary}[Input trees]\label{cor:input}
For an input tree \(T\) and every \(u\in\widehat{A^*}\), \(D_T(u)\)
is exactly the set of realization images at \(u\).
\end{corollary}

For \(t\in K_T\), write
\[
             D_T^{-1}(t)=\{u\in\widehat{A^*}:t\in D_T(u)\}
\]

We give a recognizable subset of \(\widehat{A^*}\) by a continuous morphism
to a finite monoid (multiplication table and letter images) and an
accepting subset.

\begin{lemma}\label{lem:roots}
Under the hypotheses of Proposition~\ref{prop:compute}, given also
\(t\in K_T\), we can construct a recognizable set \(C\supseteq D_T^{-1}(t)\)
such that
\begin{equation}\label{eq:powers}
\{\pi(u)^{\omega+1}:u\in C\}
=
\{\pi(u)^{\omega+1}:u\in\widehat{A^*},\ t\in D_T(u)\}.
\end{equation}
In particular \(C\ne\varnothing\) iff \(t\in\im D_T\), since an empty
preimage forces \(C=\varnothing\).
\end{lemma}

\subsection{The recursive calls}\label{sec:construction}
\noindent

For each root edge \(\rho\) labelled \((k,n)\) to \(S\) with \(n<|K_S|\),
recall that \(T^+\) increases \(n\) by one. Compare each idempotent
\(p\in K_{T^+}\) with each \(m\in K_S\).
\begin{itemize}
\setlength\itemsep{2pt}
\item For \(k=1\), use Lemma~\ref{lem:roots} recursively for \(p\) on
\(T^+\) and \(m\) on \(S\). Test whether the regular trace of the
first neighborhood is inseparable from that of the second by the base
\(\V\), or by its polynomial closure \(\W_1\) if that is the procedure supplied.
\item For \(k>1\), attach \(T^+\) to the root of \(S\) by a new edge
\((k-1,1)\), giving \(S'\) with all old labels unchanged.
Compute \(\im D_{S'}\) recursively and test \((m,p)\in\im D_{S'}\).
\end{itemize}
On success use \(g=\mrg_{\rho,i}(p,m)\) for every \(1\le i\le n\).
To construct a neighborhood we also request one for \(p\) on \(T^+\)
for each success, even when \(k>1\).

\begin{lemma}[Termination]\label{lem:termination}
For every \(T\) satisfying~\eqref{eq:bound}, the recursion terminates.
\end{lemma}

\subsection{The merge outputs}\label{sec:outputs}

The induction hypothesis here is that the answers to all recursive child calls are correct.
\begin{lemma}\label{lem:outputs}
Under this induction hypothesis, fix an edge \(\rho\) as in
Section~\ref{sec:construction}, a position \(1\le i\le n\) and an
idempotent \(p\in K_{T^+}\).
As \(m\) ranges over the elements of \(K_S\) for which the comparison
with \(p\) succeeds, the tuples \(\mrg_{\rho,i}(p,m)\) are exactly the
outputs of merges~\eqref{eq:rooted} from \(p\) at \(\rho,i\), forgetting
the profinite root.
\end{lemma}

\subsection{Regular substitution}
Fix a requested tuple \(t\). For each letter \(g\in K_T\) substitute the union
of the singleton languages of all \(a\) with \(\diag_T(a)=g\) and the following
regular languages for all successful comparisons yielding \(g\), at any position.
For a success with premise \(p\) take any recursive neighborhood for \(p\)
on \(T^+\) as in Lemma~\ref{lem:roots}, intersect it with the inverse image
under \(\mu\) of the root coordinate of \(p\), and use its trace.
Choices can be independent. Apply this substitution to all sequences in \(K_T^*\)
whose product is \(t\). The closure of the resulting language is claimed to
meet precisely the two guarantees of Lemma~\ref{lem:roots}, even for arbitrary
recursive choices satisfying only those guarantees.

Local product claim. For all \(x,w,y\in\widehat{A^*}\), if \(\mu(w)^2=\mu(w)\) then
\[
\pi(xw^{\omega+1}y)^{\omega+1}=\pi(xwy)^{\omega+1}.
\]
Question. Do arbitrary recursive choices still suffice for this substitution
if the stated intersection is omitted?

\section{Proof of the attainment theorem}\label{sec:proof}

\begin{remark}
Here each \(\W_k=\Pol(\V_k)\) may use any quotienting lattice \(\V_k\)
of regular languages. No comparison between levels is needed.
\end{remark}

Fix \(k\ge1\) and a tree \(S\) satisfying~\eqref{eq:bound}. Write \(K=K_S\).
For a tree \(T\) satisfying~\eqref{eq:bound} and \(1\le n\le |K|\), write
\(D_n\colon\widehat{A^*}\relto K_T\times K^n\) for the relational morphism
obtained by adding \emph{one} new level-\(k\) edge \(\rho\) from the root
of \(T\) to \(S\) with multiplicity \(n\).
Write \(R(u)=R_\rho(u)=\bigcup_{u\le_k v}D_S(v)\).

\begin{lemma}\label{lem:arbitrary}
Let \(h^2=h\) and let \(T^+\) have one extra position on a root edge
\(\rho\) of \(T\), within~\eqref{eq:bound}. For any \(p\in D_{T^+}(h)\),
\(m\in R_\rho(h)\) and consecutive positions \(j,j+1\) on that edge,
\(\mrg_{\rho,j}(p,m)\in D_T(h)\).
\end{lemma}

Fix \(h^2=h\) and put \(B=R(h)\), so \(B^2\subseteq B\).
Suppose we have entries in \(F\subseteq B\) and can insert middles from \(B\).
Write \(x\xrightarrow{F}y\) if \(y\in xF\).
Given \(y\in xFBF\), keep the equation if \(y\in xF\).
Otherwise write \(y=xadb\) with \(a,b\in F\), \(d\in B\).

For the two outer steps we need consecutive entries \(p,q\) of
\emph{one tuple} satisfying
\[
                  xp=xa,\qquad (xad)q=y .
\]

A forward shortcut in \(F\) is \(y_j\in x_i F\) for some \(i<j\).
\begin{lemma}[Expansion]\label{lem:expand}
Let \(F\subseteq B=R(h)\) with \(h^2=h\). Given a list of equations in \(K\)
individually solvable in \(FBF\) with no forward shortcut in \(B\),
keep or split each equation as above, preserving the order. The expanded
list is individually solvable in \(F\), has no forward shortcut in \(F\)
and has length \(r\le |K|\).
\end{lemma}

\begin{proposition}[Simultaneous solution of the equations]\label{prop:joint}
Let \(t\in D_T(u)\), \(1\le n\le |K|\), and \(x_i,y_i\in K\) with
\[
  y_i\in x_iR(u)\quad(1\le i\le n),\qquad
  y_j\notin x_iR(u)\quad(1\le i<j\le n).
\]
Some tuple \((t,p_1,\ldots,p_n)\in D_n(u)\)
satisfies \(x_ip_i=y_i\) for every \(i\).
\end{proposition}

For a prescribed \(u\) take \(\alpha\) a finite quotient of \(\widehat{A^*}\) recognizing a clopen neighborhood of \(u\) satisfying the following condition at \(z=u\). For general \(z\), the condition on a neighborhood is that every \(w\) in it satisfies
\begin{equation}\label{eq:neighborhood}
 R(w)\subseteq R(z),\qquad D_r(w)\subseteq D_r(z)
 \quad(1\le r\le |K|).
\end{equation}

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

\begin{lemma}[Products near an idempotent]\label{lem:many}
Let \(h^2=h\) and let \(V\) be a clopen neighborhood of \(h\)
contained in its \(\alpha\)-class. Assume~\eqref{eq:neighborhood}
holds for \(z=h\) and every \(w\in V\).
Fix an idempotent \(t\in K_T\). Let \(L\) be a compact set of roots
\(v\) with \((v,t)\) good. If \(L^+\subseteq V\), then \((w,t)\) is good
for all \(w\in C=\overline{L^+}\).
\end{lemma}

\begin{lemma}[Limits of products of generators]\label{lem:forest}
Every limit of products of the pairs in Lemma~\ref{lem:generators} is good.
\end{lemma}

\section{Uniformity and applications}\label{sec:uniform}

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
\(\mathrm{MOD}\) the languages determined by length modulo a positive integer,
\(\mathrm{AMT}\) those determined by the letter counts modulo a positive integer,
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
