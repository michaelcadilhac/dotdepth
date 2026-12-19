# Paperman III · Choosing the quotients locally

Candidate for [Section 4.2](../clean-13/paperman-ideals.tex) after the
marked-product revision `b5e04c36`. The current argument carries a
uniform assertion about disjoint merges and ended by taking a limit over
target quotients. Both steps can be replaced by the same observation
already used at lower-height limits in Simon's theorem.

## One observation, three uses

Near any root $z$, a finite-valued family with closed graph can only
lose values. Indeed each excluded value has closed preimage missing $z$.
Exclude these finitely many preimages by a clopen neighborhood of $z$.
This works simultaneously for finitely many families.

* **Prescribed root $u$.** Use $R$ and $D_n$. Choose $\alpha$ recognizing
  this neighborhood, so its class at $u$ is contained in the neighborhood.
  Every output over that class already belongs to $D_n(u)$. Once
  $\gamma$ refines $\alpha$, its class at $u$ has exactly the readings
  $R(u)$. This gives the requisite shortcut condition and removes the
  final limit over $\alpha$.
* **Idempotents.** Use $R$ and the bounded families $D_r$ with $n<r\le |K|$.
  Choose the neighborhoods within their centers' $\alpha$-classes.
  The idempotents form a compact set. Take a finite subcover and let
  $\gamma$ refine $\alpha$ and recognize the chosen neighborhoods.
  If $c=c^2$ and $\gamma(v)=c$, then $v^\omega$ is in that class.
  Consequently the whole class is contained in one neighborhood centered
  at some idempotent $h$. In particular
  $$
    D_r(v)\subseteq D_r(h),\qquad J_c\subseteq R(h),\qquad
    \alpha(h)=\alpha(v).
  $$
  There is no need for $\gamma(h)=c$. This gives an actual root where
  the **entire longer tuple** and all the middles are available.
* **Lower-height limits.** Use $R$ inside the compact class $C$ of pairs,
  just as in the current proof. The center $(v,t)$ here is a lower-height
  limit. If no step splits, induction on height applies at this center.
  If any step splits, the longer list has an exact solution there by the
  outer induction. Only then move that tuple to $h$ and merge.

The two centers serve different purposes. At $h$ every requested step
may already belong to $R(h)$, so the two-step rule might yield no split.
The height induction need not apply there. Conversely $v$ need not be
idempotent. No step supposes that a tuple obtained only modulo $\alpha$
can be lifted at $h$.

The quantifiers matter. Fix the old tree, new edge, length and prescribed
root after taking the outer induction hypothesis at **all** roots for
fewer remaining increases. Choose $\alpha,\gamma$ once for the current
step, then prove the modulo statement for all pairs and all eligible
lists with these same quotients. No effective recognition procedure for
the families is assumed or obtained.

An independent auditor verified the induction and both quotient choices.
The student preferred this argument, with the distinction between agreement
modulo $\alpha$ and agreement modulo $\gamma$ made explicit.

The student read all six pages of `f9dbdf81`, then accepted the final
clarifications on pages 4–5 of `1b8f2fe9`. The displayed output makes the
single shared root explicit. Section 4.2 including its finite corollary
now has 545 prose words against 559 before this change. See the follow-up
[on using a single quotient in the induction](paperman-one-quotient-induction.md).

## Original trial passage

Replace “Merging the split pairs” through “Attainment modulo” by

```tex
\head{Choosing the quotients.}
Induct on remaining root increases, including \(|K|-n\) on the new edge.
Each root \(z\) has a clopen neighborhood on which
\(R(w)\subseteq R(z)\) and \(D_r(w)\subseteq D_r(z)\) for \(1\le r\le |K|\),
by closedness and finiteness. Choose a finite quotient \(\alpha\)
recognizing this neighborhood of \(u\).

Simon's forests give factors sharing an idempotent image.
Cover the idempotents by finitely many such neighborhoods centered at
idempotents, each inside its center's \(\alpha\)-class.
Take a refinement \(\gamma\) recognizing them.
Each class \(c=c^2\) lies in one such neighborhood since it contains
\(v^\omega\) for any representative \(v\).

\head{Attainment modulo \(\alpha\).}
Put \(J_c=\bigcup_{\gamma(v)=c}R(v)\).
For each \(t\in D_T(v)\) prove the claim for \(n\) steps in \(R(v)\)
without forward shortcuts in \(J_{\gamma(v)}\), allowing the output at
any root agreeing with \(v\) modulo \(\alpha\).
Only \(x_ip_i=y_i\) is prescribed.
At \(u\) this suffices since \(J_{\gamma(u)}=R(u)\) and
\(D_n(w)\subseteq D_n(u)\) throughout its \(\alpha\)-class.
```

In “Limits of products”, after the case where nothing splits, use

```tex
Otherwise the longer list leaves fewer root increases.
Use exact induction at \(v\). Both the resulting tuple and all middles
occur at the idempotent center chosen for \(c\).
Merge there by Section~\ref{sec:split}. Only agreement modulo \(\alpha\) is needed.
```

This trial has 147 prose words against 166 in the corresponding passages
of the manuscript, excluding headings and formulas. All bounds, Simon's
theorem, the finite corollary and the algorithm remain unchanged.

## What did not simplify

* Keeping the same quotient and selecting better flanks fails even when
  every request comes from an actual block, if the unsplit entries are
  to be retained. See the [44-element example](paperman-unsplit-reading.md).
* Splitting every request need not leave a list eligible for induction.
  The same example has an unavoidable repeated target. A separate size
  obstruction uses the cyclic group of order two with a zero adjoined.
  Let $a$ map to the nonidentity $g$ and $b$ to zero. For the level-two
  comparison, $v=aa$ has $R(v)=\{1\}$ by finite singleton isolation.
  At $v(aa)^\omega v$ the steps $1\to g$ and $0\to0$ qualify with no
  cross-transitions in the class of $1$ since $b$ is absent and $a$ can
  be inserted at $(aa)^\omega$. Splitting both steps would use four
  positions with a bound of three. This last observation alone does
  not exclude reintroducing the zero action diagonally.
* Marked cutting through the interior of a block can leave all $n$ steps
  to be proved there at the same height. Choosing a least-height failure
  separately at every finer quotient exchanges the uniform merge argument
  for a limit across different forests.
