# Independent audit of exact observations and the group base

**Verdict.** I approve both arguments at the revisions below. I found
no unsupported implication. I first worked from the baseline alone and
then checked the proposed proofs, including the revised search for
negative tests. The inputs are the baseline polynomial insertion and
finite forest facts. The audit uses no saturation completeness result.

| File | SHA-256 | Result |
| --- | --- | --- |
| [direct-proof.md](direct-proof.md) | `bc7b7500e2269b807b624e4b99509c486f5bd0758b4026000f62a03cc6c01192` | Baseline |
| [exact-burst.md](exact-burst.md) | `9cbd802356424a0e1f2eeb823d7457a27521a36741f4982ba0bec0ad6d4c4b43` | Approved, claim A |
| [direct-groups.md](direct-groups.md) | `de2ddcb13b1c67970d2b63d9e1328102f57a7728a20ed2c94f85bf1740f017fc` | Approved, claim B including (I) |
| [single-middle-boundary.md](single-middle-boundary.md) | `7902e20f2e79bca14d4ed46ca9816b615945a87bc2c0cffd1a770a70f63a1826` | Approved, single-middle counterexample |

## A. Simultaneous additions

Fix the same idempotent old record $t$, observer value $c$ and tuple
$I$ of extra demands for all slot tests. Any actual addition has such
data by taking the full extra downsets at its idempotent source. This
covers even an output whose requested weakening is nonidempotent.
For the converse, write $w$ for the nonempty product of the independently
chosen old sources and $H=w^\omega$. The old record, observer and extra
demands persist by products, idempotence and closedness. For each occurrence
$w=u h v$, both outer factors in
$$
 H=(w^{\omega-1}u)\,h\,(v w^\omega)
$$
carry $t$, even when $u$ or $v$ is empty. Old soundness supplies actual
upper witnesses in the target for both factors. The comparison defining
eligibility survives multiplication with the selected middle. Thus the
eligible tuple at $H$ contains $FJ^*F$. Since $F^2=F$, this suffices for
$t[J(H)]\ge t[J^*]$. Taking $h=H$ in the slot tests gives the reverse
inequality. An individual label $r$ need not remain an eligible middle
at $H$. The equality concerns the output of the update.

In pure order at level two, the content test is exact for an existential
old source with the indicated idempotent data. Powering that source
realizes every scattered subword of the middle. Above level two the
joint target entry enforces all demands at the same old source, including
those at strictly smaller levels.

Weakening the strict additions allows the compact description by positive
witnesses for any finite subset of slots. In the padded generators a cut
inside $H=HH$ leaves one intact copy for the new label, and absorption
by $t$ justifies the cut of the other copy. The hull agrees with separate
updates because all strict updates at one $H$ absorb and dominate $t$.
The procedure applies to families built by the stated operations from
supplied exact procedures. Compactness and cuts alone promise no algorithm
for arbitrary closed input.

## B. Group traces and a one-sided base

* **Effective tests.** The identity test on a regular trace is precisely
  failure of separation from $\varepsilon$. Finite joint group fibres
  belong to $\mathcal G$ by Boolean and quotient closure. For a syntactic
  group morphism $\alpha$, a separator inside its identity fibre yields
  a group morphism $\sigma$ with $\ker \sigma\subseteq\ker\alpha$ on
  words mapping to the identity. Appending a representative of the
  common inverse proves factorization of $\alpha$ through $\sigma$.
  This decides membership and gives enumeration. For the supplied
  finite lattice, the order on its joint quotient observation together
  with equality of group images gives the order of the generated lattice.
  Hence (I) holds. In the more general case the proof assumes enumeration
  of $C$ and the effective relation in (I).
* **Traces and literals.** Projection of a closure equals closure of its
  projection here by compactness and Hausdorffness. This justifies the
  order-zero path construction, including limits of paths of unbounded
  length. Traces refer to the entire entry. For a level-one literal,
  $\varepsilon\le_1 y$ is equivalent to $\varepsilon\le_C y$ by insertion
  at the unit. The two neutral flanks of a letter are obtained simultaneously
  by compactness of its marked cuts. Cutting the target on both sides
  gives exactly $E L_a E$. Higher levels isolate finite words by a
  scattered-subword test with a length bound.
* **Mixed direction.** The presentation
  $V_i=\mathrm{Lat}(\mathrm{co}P_{i-1}\cup C)$ for $i\ge2$ works because
  its polynomial closure contains $P_{i-1}$ and all its complements.
  For $i=2$ the inclusion of $C$ supplies the first containment.
  Thus $h\le_{V_i}z$ requires both $z\le_{i-1}h$ and $h\le_C z$.
  At level one the two identity traces and the ordered $\delta$ values
  characterize (S) by (I). At higher levels the trace of the joint
  entry at $z$ forces $\pi(z)=1$, and the lower comparison forces
  $\pi(h)=1$. Now (I) supplies the second direction. Conversely actual
  witnesses of (S) give these same entries. The same-word argument
  above uses the full $V_i$ comparison separately for each occurrence,
  so different slots may use different $\delta$ values.
* **Finite generation.** The compact domains in the internal refinement
  proof use exact coarse cells. A gap uses a principal upset in $V_i$.
  The powered flank stays in the exact projected cell, so any negative
  separator there would exclude the proposed middle. This supplies the
  same strict depth increase and finite block bound as in the baseline.
  At the limit one can keep a fixed dominating product label, fine image
  and covering language along a subsequence. Positivity covers the full
  top demands. Compactness of the same $Q_b$ as the initial observation
  varies yields equality on $V_i$, retaining the prescribed group image
  and every remaining lower demand.
* **Effective negative search.** Failure of (S) excludes the whole old
  domain in the chosen cell with $\pi(h)=1$, since a comparable middle
  would have the same group image. Compact separation therefore applies.
  A candidate recognizer joined to the cell observer detects failure of
  containment exactly by an identity trace at a rejecting value with
  the prescribed old label. Powering the flank in the gap puts it in
  this domain without changing the required projected value or label.
  The unrestricted comparison at a nonneutral source is unnecessary.

The generation induction constructs operators on already supplied total
procedures. A decoration can call its supplied procedure at its original
order. In a new round every such call uses the old $Q_n$ and fixed targets.
The new procedure never occurs in its own argument. The output schedule
uses order at most $j-1$ and old rows only through depth $b-1$.
The terminal order-$j$ table and the pointwise completeness implication
play no role in the computation of the expansion.

## Boundary for a single middle

I checked both examples, including the fully decorated literal hull.
In the latter, the first good gap synchronizes all three starting states.
The suffix after the last delimiter returns reset to reset, so every
old record in the observer fibre is a subset of $[F]$. Every idempotent
in that fibre has at least two delimiters, and the universal test for
at most one delimiter forces the same lower bound for its level-two
predecessors. Thus a genuine middle cannot have reset weight $r$.
In the unary example the corresponding exclusion follows from infinite
length and stabilization of the positive powers of $T$.

In both cases each genuine update adds at most a row or column. All
four maxima occur at a single idempotent. After weakening there are
eight independent choices within $F$ and nine choices of corners
(empty, four singletons, four adjacent pairs), giving 72. The relaxed
single-slot rule admits all seven labels together, giving 128.
This distinguishes the unions even with the old record and middle
forgotten. It is consistent with exactness of simultaneous additions.
The separate order-two construction for the old relations and targets
uses finite recognizers and the bounded cover argument. It requires
no finite recognizer for the set of idempotent sources.
