# Paperman III · One quotient in the induction

Implemented in [Paperman III](../clean-13/paperman-ideals.tex), source
`7be45314`, following the [local neighborhood argument](paperman-local-attainment.md)
in `b447c882`. The independent audit accepted the proof. After a first
reading the student asked why the root could move and what decreased
in each inductive call. With those points explicit the student slightly
preferred this version. The finite corollary writes $J_{\rho,c}$ for
its own quotient $\gamma$.

## Why it works

Use the same quotient $\alpha$ for testing shortcuts and accepting outputs.
At a root $v$, take steps from $R(v)$, and exclude shortcuts available
**anywhere in its $\alpha$-class**. This asks for fewer lists than the
test using a finer quotient. At the prescribed root $u$ no list is lost,
by the choice of $\alpha$. The induction still returns one joint tuple.

The other quotient $\beta$ enters only in applying Simon's theorem.
It places siblings in a neighborhood of an idempotent $h$ at which their
readings and the longer tuples are available. Now use $B=R(h)$ in the
two-step argument. At a lower-height center $v$ put $F=R(v)$. Then
$$
 F\subseteq R(h),\qquad
 F\cup FR(h)F\subseteq R(h)\subseteq J_{\alpha(v)} .
$$
Here $R(h)$ is a semigroup by compatibility and $h^2=h$.
If the list does not split it retains its original $\alpha$-class
condition. If it splits, the longer list needs only the $F$ condition.
Outer induction solves it **exactly** at $v$. The tuple belongs to
$D_r(h)$ and the middles are in $R(h)$, so Section 4.1 applies at $h$.

The center need not share the children's $\beta$-image. It need only
be in their $\alpha$-class. Nor need $\beta$ refine $\alpha$ globally.
The proof still uses an auxiliary finite quotient to get an idempotent
neighborhood. It never attempts to merge using arbitrary middles of
$J_{\alpha(v)}$. This distinction avoids the
[obstruction involving an unsplit reading](paperman-unsplit-reading.md).

## Original trial replacement

Replace “Choosing the quotients” and “Attainment modulo” by

```tex
\head{Attainment modulo a finite quotient.}
Induct on remaining root increases, including \(|K|-n\) on the new edge.
Every \(z\) has a clopen neighborhood on which
\(R(w)\subseteq R(z)\) and \(D_r(w)\subseteq D_r(z)\) for \(1\le r\le |K|\),
since each excluded value occurs on a closed set missing \(z\).
Fix a finite quotient \(\alpha\) recognizing such a neighborhood of \(u\).
Put \(J_c=\bigcup_{\alpha(v)=c}R(v)\).
For each \(t\in D_T(v)\) and \(n\) steps in \(R(v)\)
without forward shortcuts in \(J_{\alpha(v)}\), we seek
\[
 \alpha(w)=\alpha(v),\qquad (t,p_1,\ldots,p_n)\in D_n(w),\qquad x_ip_i=y_i\quad(1\le i\le n).
\]
At \(u\) this suffices since \(J_{\alpha(u)}=R(u)\) and
\(D_n(w)\subseteq D_n(u)\) throughout its \(\alpha\)-class.
```

Use $\alpha$ in place of $\gamma$ in the marked-product paragraph. The
needed inclusion follows from multiplication and the diagonal reading
of $b$.
$$
 J_{\alpha(v)}\operatorname{diag}_S(b)J_{\alpha(w)}
 \subseteq J_{\alpha(vbw)} .
$$

Replace “Limits of products” by

```tex
\head{Limits of products.}
Cover the idempotent roots by finitely many neighborhoods as above,
each centered at an idempotent and inside its center's \(\alpha\)-class.
Apply Simon to products of generators at images \((\beta(v),t)\),
where \(\beta\) recognizes these neighborhoods.
Induct on forest height, including limits. Generators are compact by the
closed merge conditions. Binary nodes follow by compactness.

At higher arity let \(C\) be the full preimage in the graph of \(D_T\)
of the children's common idempotent image. All its roots lie in one
chosen neighborhood centered at \(h\), since they share their
\(\beta\)-image with their \(\omega\)-powers.
Cover the lower-height limits in \(C\) by finitely many relatively clopen
\(U\subseteq C\), each about such a limit \((v,t)\) with all readings on \(U\)
in \(F=R(v)\).

On \(U\cup UCU\) all readings lie in
\(H=F\cup FR(h)F\subseteq R(h)\subseteq J_{\alpha(v)}\).
Thus no \(H\)-shortcut is possible. Use the two-step argument with \(B=R(h)\).
If nothing splits, use height induction at \((v,t)\).
Otherwise exact induction on the longer list at \(v\) gives a tuple
also available at \(h\). Merge there by Section~\ref{sec:split} with middles in \(R(h)\). This suffices
since \(\alpha(h)=\alpha(v)\).

In a shortest product of sets \(U\cup UCU\) containing the node,
two nonadjacent occurrences of the same set would collapse to one \(UCU\).
Thus twice the cover size suffices and compactness handles limits.
```

Start the independent finite corollary with “Fix a finite quotient
$\gamma$.” Its $J_{\rho,c}$ still uses that quotient on each edge.
The two replacement passages together have 249 prose words against
282 in the corresponding source passages (TeXcount, excluding formulas
and section headings). The extra reminder in the corollary costs three
words. With the clarifications made during review, the full Section 4.2
has 555 prose words against 545 before the change. The gain is one
quotient in the induction statement. The bound, algorithm, and group
extension are unchanged.

## Can distinct flanks eliminate the lower-height cover?

For one request there is a direct argument. Let the two lower-height
endpoints have reading sets $F,G\subseteq B=R(h)$ and common pair
image $(\alpha(h),t)$ with $t^2=t$. Write the request as
$x\to z\to q\to y$ via $F,B,G$. Choose $e\in G$.
If $q\in xeB$, the usual two-step argument works at the right endpoint
alone with $G\cup GBG$. Otherwise prepend $xe\to xeb$ for any $b\in B$
to the request $x\to q$ in $B$. There is no forward shortcut. Exact
induction at $h$ realizes both, as $t\in D_T(h)$ by local containment
for the old family.
Delete the first position and multiply by the height solution of $q\to y$
at the right endpoint. To use this variant choose the neighborhoods
to control $D_T$ as well, one more closed finite-valued family.

This does not dispose of the simultaneous induction. The very first use
of the extra step calls it with two positions. More generally, adding
a step at one place may introduce a shortcut from an earlier request.

### A finite obstruction

Use matrix units with $e_{ij}e_{jk}=e_{ik}$, incompatible products zero.
Let $B$ be zero and the four two-by-two matrix units, let $F=\{0,e_{11}\}$
and $G=\{0,e_{22}\}$. Adjoin the identity. The following three requests
are steps in $FBG$ and have no forward shortcut in $B$.
$$
 0\to0,\qquad e_{11}\to e_{12},\qquad e_{21}\to e_{22}.
$$
A $B$-list cannot have four such steps. Each target is either zero or
in one of two rows. A source reaching a target in a row reaches that
whole row. No target type can recur.

Even granting all joint tuples in $F^r\cup G^r$ at every width, with
old entry zero, products, deletion and merges around $B$ preserve these
grants. Indeed $FG=GF=\{0\}$, $FBF=F$ and $GBG=G$. Yet neither nonzero
request can be realized from the grants, as each requires $e_{12}$.
Longer-list induction at this width is vacuous. This refutes the
inference from these local algebraic properties alone. It does not
model the entire graph of the manuscript.

One may even grant all $B^r$ at widths one and two. The same closure
checks hold because neither deletion nor merging increases width.
Every proper sublist is then solved, and every width-three tuple still
has to belong to $F^3\cup G^3$.

### The same reading sets occur at actual roots

Use the seven-element symmetric inverse monoid on two points, adjoining
also the swap to the preceding monoid. Take two leaves and a level-two
edge. Map $a,b,s$ to $e_{11},e_{22}$ and the swap, respectively. Put
$$
 r=s^\omega,\quad r'=rs,\qquad v=arbra,\quad w=brarb,\quad
 h=(rarbr)^\omega .
$$
The three roots have image zero. Since $s\le_1r$, we have $r\le_2 r'$
by unmarked insertion. Replacing both internal $r$'s by $r'$ gives
$e_{11}$ at $v$ and $e_{22}$ at $w$. The first and last letters are
preserved by $\le_2$, so $R(v)=F$ and $R(w)=G$.

At $h$, put $d=rar'br'$. Then $h\le_2d^\omega$ and $\mu(d)=e_{11}$.
As $h=rhr$, the exterior $r$'s independently give either permutation.
This gives every matrix unit. The diagonal gives zero. Any root of
image zero contains $a$ or $b$, a property preserved by $\le_2$,
so $R(h)=J_0=B$ when $\alpha=\mu$. Thus $vhw$ admits the requested
steps via its two endpoints and its middle, and no fourth step can
be added at $h$.

In fact at $r$ a single merge on a diagonal tuple around $r'$ realizes
a swap in any one position. For $n\le6$ multiply such tuples at $r$
to get arbitrary lists of permutations. In $rarbr$ choose independently
zero or $e_{11}$ in each position, then power and use the two exterior
$r$'s. This realizes every tuple in $\{0\}\times B^n$ at $h$.
At width seven only diagonal tuples are possible. Hence the obstruction
in the actual example concerns padding the list, not attaining it.
Also, $\mu$ itself is not the required neighborhood quotient if the
prescribed target is $vhw$, whose reading set is only $\{0,e_{12}\}$.
No claim is made that a factorization forest is forced to use these
endpoints.
