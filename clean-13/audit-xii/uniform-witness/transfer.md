# Paperman XII · Omitting the idempotent refinement

Separate investigation on [§3](../../paperman-xii.tex#L165) at `be00fa5d`. Both alternatives keep profinite Simon and omit only the refinement at lines 167–171. In both choose $\alpha=\lambda_m$ at $x$ as at lines 210–213, taking the larger threshold for $R$ and $Q_n$.

## I. Choose a factor of least depth separately at each precision

It suffices to find for each factor $v$ of $x$ a $w$ with $\alpha(w)=\alpha(v)$ and $R(v)^n\subseteq Q_n(w)$. Indeed for $v=x$ this gives (1) since $Q_n(w)\subseteq Q_n(x)$.

Suppose some factor lacks such a witness. For each $j\ge m$ choose a factor $v$ of least decomposition depth for $\lambda_j$ among those without a witness. The bound passes to factors by multiplicativity, so generators witness themselves. At a binary product multiply the two witnesses since $R(ab)^n=R(a)^nR(b)^n$. Thus $v=azb$ as in the theorem. The factor $d$ of smaller depth has a witness and $\alpha(d)=\alpha(v)$, so $R(v)\nsubseteq R(d)$.

Let $d$ tend to $h$ on a subsequence. Since $d,z$ have the same idempotent $\lambda_j$-image, $h=h^2$ and $z$ also tends to $h$. Fix one sufficiently late choice. By transfer at $h$, putting $F=R(d)$ and $B=R(h)$, we have $\alpha(h)=\alpha(v)$, $F,R(z)\subseteq B=BB$ and $Q_{2n}(d)\subseteq Q_{2n}(h)$. Thus

$$
R(v)\subseteq R(dzd)\subseteq FBF\subseteq B,\qquad FBF\nsubseteq F.
$$

Resume at line 226. For this one choice write $x=\ell vr$. The existing calculation gives the bound at $2n$ for $d$. Hence $F^{2n}\subseteq Q_{2n}(h)$, so merging gives a witness $h$ for $v$, a contradiction.

The witness condition always uses $\alpha$. No depths are compared across indices. Only $d$ needs subsequence extraction. We have no reason to expect agreement of $h$ and $d$ under the varying $\lambda_j$. Agreement under $\alpha$ suffices.

## II. Stabilize finite sets of triples

For $j\ge m$ the finite sets of triples $(\alpha(d),R(d),R(z))$ realized by pairs with common idempotent $\lambda_j$-image decrease. Fix $j$ after stabilization. This retains direct induction on depth for $\lambda_j$.

At $v=azb$ take the distinguished $d$ and put $F=R(d)$ and $B=R(z)$. Reuse the witness for $d$ if $R(v)\subseteq F$. Otherwise $R(v)\subseteq FBF$ and $FBF\nsubseteq F$. Both substitutions $d,dzd$ preserve $\alpha(v)$, giving
$$
R(x)\subseteq R(\ell)(F\cup FBF)R(r)
=R(\ell dr)\cup R(\ell dzdr)\subseteq R(x).
$$
The same numerical calculation gives the bound at $2n$ for any element with value $F$. For each $i\ge j$ choose a pair $d_i,z_i$ realizing the triple at $i$. Along a subsequence both tend to a common idempotent $h$. Thus $\alpha(h)=\alpha(v)$ and $B\subseteq R(h)$. By the global descending hypothesis $F^{2n}=Q_{2n}(d_i)$, even though $d_i$ need not be a factor of $x$. Closed memberships transfer all these tuples to $h$. Merging gives $R(v)^n\subseteq Q_n(h)$.

Stabilization is existential. Two successive equal sets need not imply stabilization. Neither algorithm needs the stabilizing index.

## Assessment

Two returning proof auditors verified both alternatives. Both the student and the argument reviewer preferred I, followed by the integrated proof, then II. In I, one late choice returns the reader to the existing calculation. The integrated proof uses one fixed depth throughout, which makes its induction easier to follow in isolation. II introduces a second pair of elements and the need to transport the bound.

A trial replacement in I for lines 167–171, 214–222 and 234 used 120 TeXcount text words against 162 in the integrated passage and removed one display. This is a local estimate. No pagination change is inferred.
