# Boolean separation using attainment at the root

Under the hypotheses of the positive transfer theorem, separation and
covering by each Boolean level are decidable uniformly in the level.
The [revised Paperman VI](../clean-13/paperman-vi.tex) states the results
used in [Paperman VII](../clean-13/paperman-vii.tex). VI §4 supplies cut
lifting and attainment at the root. VI §3 supplies the comparison and
§3.1 the insertion identity. VII keeps regular substitution and the
original multiplicity bounds. It uses the same argument on consecutive
blocks for agreement in §1 and for the two factors of a cut in §2.

The argument below was first worked out for [Paperman V](../clean-13/paperman-uniformity.tex)
with the [local revision of §§3–4](paperman-v-root.pdf) ([patch](paperman-v-root.patch)).
The positive paper [v68](../clean-14/paper.pdf) does not state this generality
of Theorem 5.12. For that paper the analogous change belongs at the start
of §7. State cut lifting there before the product argument of Lemma 7.6.
In §6 isolate the comparison from Lemma 6.5 and the insertion identity
from the calculation of powers of products. The trace variant below only
needs ordinary generation by limits of products, as in Lemma 5.5.
The generality concerns the mathematical proof of attainment alone.
It gives no separation procedure for arbitrary sets of permitted entries.

## What the half levels supply

In V, fix a root. For each root edge to $S$ the possible middles form
$R_\rho(u)=\bigcup_{u\le_k v}D_S(v)$ in the finite power $K_S$ of $M$.
Lifting a cut along $\le_k$ and splitting the child tuple give
$$
 R_\rho(xby)=R_\rho(x)\operatorname{diag}_S(b)R_\rho(y)
 \qquad(b\in A\cup\{\varepsilon\}).
$$
The sets contain the diagonal and membership passes to limits. The
unmarked equality already gives products.

These are the three assumptions on the sets needed at the root. Keep
each assignment fixed as other edges are removed or multiplicities
change. Use $m\in R_\rho(h)$ in the merge at $h^2=h$ and retain the
bound $|K_S|$. We get deletion, entry membership, generation, splitting
and, for any fresh edge with one position,
$$
 D_{\rm new}(u)=D_{\rm old}(u)\times R_{\rm new}(u).
$$

The proof in V uses these properties at three places.

* Projection drops both flanks of a discarded merge. A retained one has
  its new entry in $R_\rho(h)^3\subseteq R_\rho(h)$. Projecting away one
  flank gives the absorptions used for generation and splitting.
* The arbitrary merge argument in §4.1 needs only products of allowed
  entries at the idempotent root. The simultaneous equations use the
  monoid of a single position, which gives the original bound.
* The factorization identity above gives the product argument in §4.3.
  For limits in §4.4 one needs preservation under limits to exclude
  unwanted entries by finitely many morphisms. When a list grows,
  induction gives an exact solution at the smaller remaining multiplicity
  deficit. If it does not grow, the original exclusions still hold on
  the entire finite class. Neither step inspects the subtree.

There is a useful consequence already for the half levels. For two such
assignments on the same power of $M$ with the same diagonal,
$$
 (\forall h=h^2)\ R(h)\subseteq R'(h)
 \quad\Longrightarrow\quad
 (\forall u)\ R(u)\subseteq R'(u).
$$
Indeed attach one edge to a leaf. Every merge for the first assignment
is allowed for the second, by induction on remaining increases.
Attainment recovers the full sets at multiplicity one. Thus the possible
entries at idempotent roots determine those at every root.

## The Boolean step uses one observation twice

Consider an infinite ascending sequence for $\le_i$, grouped into blocks of
the same finite length. Take a convergent subsequence of whole blocks.
Every coordinate of one selected block precedes every coordinate of
the next. In the limit any two coordinates therefore compare in both
directions. The same holds componentwise for pairs of factors.

**Agreement.** A list $a_1,\ldots,a_r$ of images occurs in one
$\equiv_k$-class iff arbitrarily long ascending paths repeat the list.
In one direction repeat the representatives. In the other extract an
infinite path by successive subsequences on finite prefixes, then apply
the observation. V's common witnesses theorem checks each finite path.

This suffices for Boolean covering. A class meeting all the profinite
closures of $X_1,\ldots,X_r$ forbids a Boolean cover of $X_1$ against
the others. Conversely, partition by membership in the first $s$ languages
of level $k-\tfrac12$. If no cell meets all $X_j$, those meeting $X_1$
give the cover. Otherwise take simultaneous limits of words in one cell
from each $X_j$ as $s$ grows. For separation take $r=2$.

**Splitting a position.** For the edge in VII §1 take $R_\rho=E_T$
in the monoid $J_T$ of a single position. This is a finite power of $M$.
Containment of the diagonal, products and passage to limits follow by
using the same profinite word everywhere, multiplying representatives, and taking
simultaneous subsequences, respectively. It remains to split an entry
of $E_T(xby)$ at the prescribed cut.

Fix the representatives witnessing the entry. Starting at $xby$, lift
the cut along the root list repeatedly, always using the same representatives.
The return to the first is possible because all agree at level $i$.
The left and right factors increase componentwise. Apply the observation
to whole passes through the list. Each limiting cut still factors its
original representative. The left factors all agree at level $i$, and
so do the right factors. Start each child from any one of the parent
cuts. Equivalence ensures that the child factors lie above every parent
factor on the corresponding side.

Split the labels at these final cuts by induction on the inner types,
starting with $\mu$. This gives
$$
 E_T(xby)\subseteq E_T(x)\operatorname{diag}(b)E_T(y).
$$
Products give the converse. Apply V §4 at the common root, simultaneously
on all present edges. The hypotheses at this stage depend only on the
already constructed inner types. In particular all bounds $|J_T|$,
deletions, costs, and ranks of VII remain unchanged. This replaces the
appeal to the proof of v68 §7 in VII §2, including the passage through
Simon's theorem. No extra alphabet, auxiliary lattice or unused positions
are required.

## The two calculations used by the certificate

Keep VII's sequential finiteness lemma, check of every occurrence and numerical
rank. Use V §3, with $\mathcal W_j$ denoting VII's $\mathcal V_j$.
For any comparison supplied by the induction of VII §5 we have
$$
 v^\omega\le_j v^{\omega-1}zv^\omega
$$
directly by the comparison statement in V. This uses equality of the base
$(\omega+1)$-powers at $j=1$, and $z\le_{j-1}v$ otherwise.

There are two ways to compute the regular languages used in the certificate.

### Keeping the substitutions of VII and the full paper

Use the single product from [the earlier search](boolean-uniform.md).
For a merge factor $w'\in L_p$, let $v'$ realize the doubled premise by
induction. Form
$$
 (v')^{\omega+1}h_1\cdots h_s,
$$
where $h_\nu=v_\nu^\omega$ is supplied for requested tree $\nu$. Use the
left flank before that tree's own factor and the right flank afterwards,
giving $e^\nu(emf)f^{s-\nu}=emf$. The other positions use the premise
throughout. For $s=0$ no node asks for the merged value and the initial
factor suffices. Each $h_\nu$ has the same base image as $(v')^\omega$
since both are idempotents with the same $\mu$-image. The displayed
product therefore has base image $\pi((w')^{\omega+1})$.

In the product of substitution factors each changed $a$ thus contributes
$\pi(a a^\omega)$. Since $\mu(a)$ is idempotent, insertion of $a^\omega$
just after $a$ preserves the current prefix image. Apply V §3.1 to remove
each such power in context, preserving the base $(\omega+1)$-power of the
entire product. This replaces the reference to the proof in v68 §6.4.

### Alternatively, using V's insertion rule throughout

For each guessed type use V §3.1 with the outputs of the chosen merges of
that type. Read diagonal letters and allow a chosen output $g$ without
reading a letter when multiplication by $g$ preserves the current root
entry. Let $L_t$ be the regular language of words giving $t$. Require
$L_p\ne\varnothing$ for each selected merge with premise $p$, in addition
to VII's checks.

For completeness choose all genuine merges. The generation assertion
of V §2, valid in §4, gives $u\in\overline{L_t}$ for $t\in D(u)$ by
reading the letter factors alone. This proves the extra check as well.

For soundness follow any accepting run. At each insertion of $g$ choose
its checked premise $p$. Use a word of $L_p$ to realize the doubled
request by lower rank and take the idempotent power $h_0$ of its root.
Insert $h_0h_1\cdots h_s$ there, with the same tree assignments as above.
Each factor realizes the unchanged positions by idempotence of $p$.
Each $h_\nu$ is idempotent with image $g_0$, so the transition condition
permits every insertion in succession. Apply V §3.1 **one factor at a time**.
The product need not be idempotent. No case distinction for an empty forest
is needed. Thus the accepting run supplies VII's invariant, and limits give
the same conclusion for $\overline{L_t}$.

Both variants still use VII's finite certificates for the positive direction
and V's common witnesses theorem for the missing-path search. The first
keeps the regular languages of the current full paper. The second eliminates
recursive substitution at the price of one extra nonemptiness check per merge.
For arbitrary guesses one cannot assume V's equality of power images
with the genuine $D$. The proof only transfers the insertion rule.

## Scope of verification

The proposed revision applies to Paperman V at eeb8153 (source f99510c2).
The other inputs are VII at 4a11d418 and the positive paper at 4f8e995c,
using SHA-256 prefixes. Independent mathematical checks covered the use of
the three properties throughout V's proof, cycling through fixed
representatives, the two power calculations, and the insertion alternative.
The proposed revision leaves V's algorithm, input hypotheses, and numerical
bounds unchanged. Keeping the substitutions is the closest fit to v68.
The modification to V only supplies the cited statements. The proof of
finite domination and the induction on requests are still specific to VII.

For VI (source 407bf7e8, PDF 97ae061a) the generator limit argument
in §4.3 now fixes the finite premise and middle on a subsequence and
uses preservation under limits for both assignments at the same root.
VII (source ada8e14d, PDF 721e32e7) applies the result to all edges at
that root together. Section 5 uses the single product above, including
the empty forest, and applies the insertion identity in context.
