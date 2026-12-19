# Paperman III · Spelled words and an alternative to Simon's theorem

Follow-up to [Section 4 of the third note](../clean-13/paperman-ideals.tex).
The first observation is useful with either proof. The second removes an
external theorem but takes more work than its present application.

## Recovery in three equivalent forms

Record the chosen letter (or the empty word) at every leaf. Products
concatenate the words and merges preserve them. For a fixed tree let
$L_{\gamma,c,t}$ be the words spelled by derivations of $(c,t)$ at the
finite quotient $\gamma$. Every such word has image $c$.

For $u,t$ the following are equivalent, quantifying over finite $\gamma$
refining $\mu$.

1. $t\in D_T(u)$.
2. Every $\gamma$ admits a derivation of $(\gamma(u),t)$.
3. For every $\gamma$, $u\in\overline{L_{\gamma,\gamma(u),t}}$.

Section 4.2 proves the equivalence of 1 and 2. For 2 to 3 take any
refinement $\alpha$ of $\gamma$ and project a derivation at $\alpha$.
Its spelling is unchanged and has image $\alpha(u)$ under $\alpha$.
This meets every finite-image neighborhood of $u$. Conversely the
language in 3 is nonempty, giving 2. The finite compact cover in Section
4.3 now applies directly to 3. This rearrangement still needs the
compactness argument of Section 4.2 to recover an exact derivation.

## Covering all products by induction on sizes of ideals

Fix $\gamma$ and the old tree. Keep the notation $s=(c,t)$, $K$, $J_c$,
$R$ and $s\vdash E$ of Section 4.3. The finite monoid $P$ consists of the
labels $a=(s_a,E_a)$ with $s_a=(c_a,t_a)$ derivable,
$E_a\subseteq J_{c_a}$ and $s_a\vdash E_a$. Multiply componentwise.
This is a monoid by the product argument and
$J_cJ_d\subseteq J_{cd}$. The unit uses $\{1_K\}$.

A compact piece $C_a\subseteq\gamma^{-1}(c_a)$ with label $a$ must
satisfy $R(C_a)\subseteq E_a$. Allow several pieces with the same
label. Products of pieces take product labels. We show that from a
finite collection of pieces we can cover all nonempty products by
finitely many pieces, preserving the first component $s$ of each
product label. The inclusion for $R$ matters because the new pieces
may admit additional readings.

Write $d(a)=|aP|+|Pa|$. Multiplication on either side cannot increase
$d$, by inclusion on one ideal and a surjection onto the other.

**Compressing a string of unchanged rank.** Suppose a string of at least
three pieces has product label $p=abc$, with $a,c$ the first and last
labels and $b$ the intervening product. Suppose
$d(a)=d(c)=d(p)$. Equality of the appropriate ideals gives $a=pu$ and
$c=vp$. Thus $x=ubv$ satisfies $pxp=p$. Put $e=px$. Then $e^2=e$,
$ea=a$, $cxp=c$ and $ep=p$.

The new-edge merge gives a label
$$
           e'=(s_e,E_eJ_{c_e}E_e).
$$
Indeed $E_e=E_e^3\subseteq E_eJ_{c_e}E_e$. Its new set $F$ satisfies
$E_eF=FE_e=F$ and $F^2=F$ by $J_{c_e}^2\subseteq J_{c_e}$ and
$E_e\subseteq F$. Hence $ee'=e'e=e'$ and $e'$ is idempotent.
Either $e'=e$ or $d(e')<d(e)$, since equality gives $e=e'y$ and
$e'=e'e=e'^2y=e$.

Replace the product of pieces by the larger compact set
$$
                    C_a\,\gamma^{-1}(c_b)\,C_c
$$
with label $e'p$. This preserves $s_p$. To check the readings, set
$X=E_aJ_{c_b}E_c$. The readings are contained in $X$, and
$$
 X=E_e X E_x E_p\subseteq E_eJ_{c_e}E_p=E_{e'p}.
$$
Here $X E_x\subseteq J_{c_e}$ since $px=e$, and the last equality uses
$ep=p$. The replacement label is $p$ or has strictly smaller rank,
since $d(e)=d(p)$. Only finitely many replacement pieces are possible.

**Induction.** For pieces of rank at most $r$, successively cut off
the shortest nonempty prefixes whose product has rank below $r$.
Each such prefix consists of a possibly empty string of rank $r$
followed by one final piece. Every factor of that string has rank $r$.
Compress it as above, keeping strings of length one or two unchanged.
After appending the final piece the rank is still below $r$, whether
the compression preserved the product label or lowered its rank.
These completed pieces form a finite collection. Apply induction to
their products and append the remaining uncut suffix, compressed once
in the same way. Empty parts are omitted. At minimum rank no cut is
possible, so the suffix alone suffices.

**Application.** Induct on the number of old-edge multiplicity increases
still possible in a derivation read backwards. At each tree use the
unit and letters and the pieces from one old merge applied to the
preceding induction cases. An old merge preserves the reading set in
the label. The product argument just proved covers their arbitrary
products. This covers all derivation spellings, and the finite compact
cover passes to their limits. No bound on product height or grouping
of repeated choices is needed. The price is the auxiliary monoid $P$
and the rank induction.
