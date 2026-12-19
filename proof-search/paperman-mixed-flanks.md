# Paperman III · When two covering sets cannot be mixed

Follow-up to the [prefix product proof](../clean-13/paperman-ideals.tex)
in Section 4.3. Fix the finite quotient $\gamma$ and an old pair
$s=(c,t)$, with $s^2=s$. The proof uses $P\gamma^{-1}(c)P$ with the
**same** covering set at both ends. Could we take two arbitrary pieces
$P,Q$ for $s$, and use $P\gamma^{-1}(c)Q$? Even a single reading from
$R(P)J_cR(Q)$ may be impossible. The examples also rule out using the
union with $R(P)R(Q)$. The obstruction applies at a fixed finite quotient.
In particular $s$ is idempotent there, while the individual profinite
roots need not be idempotent. Attainment itself remains valid.

## A stronger assertion at a prescribed root

If $t\in D_T(u)$ then $R(u)$ works at $(\gamma(u),t)$ for **every**
$\gamma$ in Section 4.2. In fact any nonempty list
$$
 y_i\in x_i R(u),\qquad y_j\notin x_i R(u)\quad(i<j)
$$
admits readings $p_i$ with $x_i p_i=y_i$ **jointly at the exact root**
$u$, with the old tuple $t$ unchanged.

Indeed, refine $\gamma$ until $J_{\rho,\gamma'(u)}=R(u)$, where the
left side uses the refinement $\gamma'$. For every reading outside
$R(u)$ its closed set of possible roots misses $u$. One finite
quotient excludes all these finitely many sets from the preimage of
$\gamma'(u)$. Now a covering set $P$ at the refinement containing $u$
satisfies $R(u)\subseteq R(P)\subseteq J_{\rho,\gamma'(u)}=R(u)$.
Section 4.3 therefore gives the desired list, and derivations project.
The sets of possible lists of readings for the fixed requests are
finite, nonempty and decreasing under refinement. Take one common list
and apply recovery. This argument does not assume that a subset of a
working set works.

For the examples we use this consequence of the existing proof solely
to certify the two endpoints. It does not give any way to infer a common
list at several different roots.

## Five letters suffice

Use one old level-one edge and one new level-two edge to leaves. On
$\{a,b,A,B,C\}$ call $A,B,C$ markers. A good block is $XwX$ with
$X$ a marker and $w\in\{a,b\}^*\setminus(ab)^*$. Let $L$ consist
of three good blocks with markers $A,C,B$ respectively. Let $H$ consist
of the words avoiding $C$ and every factor $X(ab)^*X$. Take
$\mu=\gamma$ to be the product of the syntactic morphisms of $L,H$,
restricted to its image.

Set $h=(ab)^\omega$, $u_X=XhX$ and $v_X=XhahX$. Each $u_X$ has
the same idempotent image $c=(0,0)$, since it fits in no accepting
context for either language. For $L$, interiors of the form $(ab)^n$ with $n>0$
between two identical markers cannot be part of a good block or
straddle different consecutive blocks. As $a\le_1 h$, the insertion
argument of Section 2 gives $u_X\le_2 v_X$.

Put $d=\mu((v_Av_B)^\omega)$ and $t=(c,d)$. This tuple is available
at both $u_A$ and $u_B$ on the old edge. Indeed the upper word factors as
$$
 A h (a h) A [v_B(v_Av_B)^{\omega-1}]
 \quad\text{and}\quad
 [(v_Av_B)^{\omega-1}v_A] B h (a h) B.
$$
Insert the parenthesized and bracketed factors at the empty
root using the level-one merge. The old reading
$d$ lies in $\mu(H)$, since consecutive blocks have different boundary
markers and each interior contains $aa$. These claims follow by replacing each infinite power with
sufficiently large finite powers along the defining sequences.

Thus $P=\{u_A\},Q=\{u_B\}$ both work at $s=(c,t)$ in the sense that
their reading sets work there. Yet
$$
 m=\mu(v_Av_Cv_B)\in R(P)J_cR(Q)\cap\mu(L)
$$
cannot be appended to $s$.

To see this, spell each finite derivation by concatenating its diagonal
letters, ignoring merges. Its spelling has the prescribed root image.
If every old reading lies in $\mu(H)$ and every new reading is the
image of a factor of $L$, the same conditions hold at each premise
by factoriality. In particular no leaf is $C$. An $L$-factor's
marker sequence is fixed by its image, since any accepting context
determines the missing part of $AACCBB$.

Every new reading contains at least the spelling's occurrences of $A$
and $B$, and no $C$. Induct on the derivation. Products concatenate,
old merges do not change new readings, and merging retains both
flanks. At a new merge, if the spelling is outside $H$ it contains
two equal markers. Each flank would contain both, impossible since
an $L$-factor has at most two of each. Otherwise all roots in the
quotient preimage lie in $\overline H$, and level two preserves the
alphabet, so the middle has a representative without $C$ (take a
finite approximation on the same alphabet with the same image). Its
marker sequence as an $L$-factor is therefore free of $C$.
This proves the induction,
contradicting the $C$ in $m$. The argument allows unbounded positions.

## Recording the entire alphabet still does not suffice

Recording the alphabet in the quotient separates the roots of the
five-letter example. Here is a second example with that refinement
already in place. Both edges are now at level two, both to leaves.

Take letters $a,b,\#$ and markers $0,1,2,3$. Put
$$
   A=0123,\qquad B=3021,\qquad C=1032.
$$
Project a word onto its markers and contract consecutive equal markers.
Call the result its path. A transition is a pair of consecutive markers
in this path. The path of $ABC$ uses no transition twice. The lists
are $01,12,23$, $30,02,21$ and $10,03,32$, with equal markers
at the two boundaries. Only $B$ has the transition $02$.

Write $D=\{a,b\}^*aa\{a,b\}^*$ and let
$$
  L=\#D A\,\#D B\,\#D C.
$$
Let $H$ consist of words whose path avoids $02$ and which have no factor
$\#(ab)^*i$ for any marker $i$. Let $\gamma=\mu$ be the joint morphism
onto its image of the syntactic morphisms of $L,H$ and the alphabet map.
In particular every representative of a given image has the same alphabet.

For $h=(ab)^\omega$ and $X\in\{A,B,C\}$ put
$$
  u_X=\#hX,\qquad v_X=\#hahX,\qquad w_X=\#hbhX .
$$
We have $u_X\le_2 v_X,w_X$ by the unmarked-copy argument, since
$a,b\le_1 h$. All $u_X$ have the same idempotent image $c$. Their
alphabet is full, and their two syntactic components are zero, since
$\#(ab)^n X$ fits in no accepting context for either language.

Moreover $d=\mu(w_A)=\mu(w_C)$ is idempotent and belongs to $\mu(H)$.
Indeed for positive finite powers in place of $h$, the displayed
interior of $w_X$ has $bb$ and no $aa$, so the $L$-component is zero.
For $X=A,C$ each such word belongs to $H$, begins with $\#$ and ends
with a marker. Thus no forbidden $\#(ab)^*i$ can straddle either
boundary. Its first marker differs from $2$ and its last differs from
$0$, so no forbidden transition can cross either boundary. In an
arbitrary context it is therefore accepted by $H$ exactly when both
context words belong to $H$. This description also holds for its
square. Passing to factorial powers gives the assertions.

Take $t=(c,d)$, $P=\{u_A\}$, $Q=\{u_C\}$. The old reading $d$ occurs
at both roots by single-edge attainment (or directly by a rooted merge
of two diagonal copies of $h$ around $b$ using the weakened comparison
$b\le_1 h$ of §2). Thus $s=(c,t)$ is an actual
idempotent image. By the stronger assertion above, the sets
$F=R(u_A)$ and $G=R(u_C)$ work at $s$.

Now $m=\mu(v_Av_Bv_C)\in FJ_cG$ and $m\in\mu(L)$, since the three
interiors have $aa$ for positive finite powers. Recognition forces every
finite representative of $m$ into $L$ and every representative of $d$
into $H$.

### Why the request $1\to m$ fails

Lift a finite derivation to word representatives. At letters and units
take the corresponding words, at products concatenate, and at a merge
concatenate the two flank words around any finite representative of the
chosen middle. Every old and new reading has the root alphabet throughout.
This holds at a merge because $\le_2$ preserves the alphabet and the
quotient records it, so every middle in $J_{\rho,c'}$ has the alphabet of
$c'$.

Whenever all new words are factors of words in $L$, we claim that

1. all new words have the same path,
2. every old word has the same first and last markers as that path and
   contains all its transitions, with the empty path meaning no markers.

Induct on the derivation. The factor hypothesis passes to each premise
because every input new word survives as a factor of an output new word.
The assertions hold on letters and units. At products concatenate paths
and contract any equal boundary markers. All old words acquire the same
boundary transition when there is one, and keep all internal transitions.
An old merge preserves the assertions since both flanks already have
the required endpoints and transitions, and a marker-free root allows
only a marker-free middle.

At a new merge, if the common input path has a transition, both flanks
contain it. It survives twice in their concatenation around any middle,
impossible for a factor of an $L$-word. Otherwise the root alphabet
contains at most one marker. The middle uses the same alphabet, so the
merged path stays unchanged. This proves the claims.

A new word of image $m$ must itself belong to $L$, hence has transition
$02$. The old word would then have that transition, contradicting its
image $d\in\mu(H)$. Thus even the singleton request fails. This example
uses two level-two edges. It makes no claim for an old level-one edge
with a quotient recording the alphabet.


## A uniform version of recovery

The proof of Section 4.2 gives a useful strengthening. For any **fixed**
finite quotient $\alpha$ refining $\mu$, some refinement $\gamma$ gives
the correct projection to $\alpha$ of **all** derivable pairs for $T$
at once. All further refinements do too. Indeed all actual pairs always
project into the finite construction. For each pair in the finite
$\alpha$-space outside the image of the compact graph, its preimages
that pass a given refinement form a compact set of rooted pairs.
These sets decrease under refinement, and their intersection is empty by
recovery. Take a common refinement over the finitely many excluded pairs.
This gives no effective way to identify such a refinement.

A trial combined the arbitrary-merge lemma and recovery, taking the
intersection of the lifted compact generator sets over refinements.
The new distinction between surviving generators and pairs passing
every quotient outweighed the small saving. The student preferred
the current separate arguments.
