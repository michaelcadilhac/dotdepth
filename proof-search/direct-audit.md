# Independent audit of the direct constructions

I checked the following versions by proof, including the source of their
positive information. The identifiers are SHA-256 prefixes.

| Note | Version | Verdict |
| --- | --- | --- |
| [Direct construction](direct-proof.md), §§1–2 | bc7b7500e226 | Valid under the stated hypotheses, including the pure-order instantiation |
| [Plateau](direct-plateau.md) | f31f0e675018 | Valid obstruction to simultaneous supports |
| [Ordered junctions](direct-blocks.md) | 85e681bf6f21 | Valid with trivial units and (L) |
| [Two idempotent exceptions](direct-blocks-binary.md) | 29e1ed89c592 | Valid for aperiodic input with the stated overlap labels |

The main distinction is between an ordinary separation oracle for an
unspecified class and the actual structure of the pure-order hierarchy.
Section 1 needs the positive test (1). Section 2 implements it using
the lower levels of that hierarchy. The two junction constructions
use ordinary lower separation, given the starting cover and their
specific algebraic assumptions. None of these proofs gives a reduction
to an arbitrary positive variety's ordinary separation oracle alone.

## Independent route to Section 1 and check of the stricter schedule

Before reading the proposed construction I obtained the following
slightly less selective schedule. At successive lower observations
starting with the trivial observation, separate every failed comparison
on the old row of index $b-1,b-2,\ldots,0$, respectively, in every
idempotent cell. At the finest observation a seed is a diagonal
record. Multiplication preserves the coarser of two precisions. For a
strict insertion use a witness at the current precision and inspect the
cell one projection coarser. Any failed comparison there has a separator
at the current precision, contradictory to the allowed gap. The positive query therefore supplies a witness in the next row
at the coarser cell. This uses the same-word calculation in
[main-fix](../src/main-fix.tex), lemma `lem:sameword`.

The sharper schedule in the note works because one can always assign a
record $t$ the row $d(t)$ and precision $b-d(t)$. Products only
raise depth. For a strict update $G$ the equations $tG=Gt=G$
put $G$ in the local monoid at $t$. Equality of two-sided ideals
would give both one-sided ideals equal by finiteness, making $G$
a unit there. Its increasing positive powers could never equal $t$.
Consequently the one projection spent by the update is affordable.
The same calculation applies to the product of multiple updates, each
dominated by the product. Keeping this product label is important.
Weakening to an arbitrarily chosen smaller label could invalidate the
depth bookkeeping. The scalar $\mu$-action is separately fixed by
the record, so no observation must refine $\mu$.

The actual source of a successful query need not be idempotent. Both
$h^{\omega-1}$ and $h^\omega$ carry the old idempotent label.
Their upper witnesses surrounding $z$ give lower middles of images
$F\{j\}F$ at $h^\omega$. Inserting there gives the desired support
because $F^2=F$. Replacing that argument by $Fs=sF=F$ would be
invalid. The projected cell is unchanged by the power precisely because
the queried cell was idempotent.

Enumerating failed cells requires no positive oracle for arbitrary
projections of old rows. The complement of each row is an enumerable
union of clopen cylinders. Compactness certifies disjointness from a
cylinder by finite subcovers. In a fixed finite quotient, deletion of
disproved generator cells converges to the true generating image. Its
finite product hull therefore eventually omits every impossible hull
cell. This enumerates exclusions without any test that the process has
finished. A lower separator of the compact domain from the regular
middle fibre can be found this way. Ordinary lower separation suffices
for enumeration of lower languages by testing separation from the
complement. The positive test is still required in Section 1.

### Finite list of languages, soundness and readout

The bounded block argument avoids a trap in a second factorization
forest. A high-arity node can return a support larger than its original
product. Its parent could then lose the hypothesis of identical
idempotent child labels. The note takes products only of **already
chosen** child labels. In $2^{3|D|}+1$ labels the finite forest theorem
gives at least one short block with idempotent product. After keeping
the last disjoint matching block, the suffix has no such short block.
Without a disjoint match the same holds immediately after the first.
Thus at most $|D|$ iterations suffice. An empty gap needs only
concatenation, since its fine value need not be the common child value.
The bound on the expression list covers all retained factors and gaps.

The padded literals also handle lower lattices where singletons are
unavailable. The existential annotation of a list member for a finite
representative $w$ gives **one** actual witness for all alternatives
at the state of $w$. All alternatives satisfy this one chosen test.
Multiplication follows from the ordered test morphism. Insertion on a
genuine lower pair with idempotent first state gives the required order
inequality in that same morphism, so either flank may increase. This
uses pairs for the original recognizing morphism. The substitution
between the two alphabets for canonical pairs needs inverse morphism
closure in both directions.

The forest implication used after the construction is exactly the
decomposition of [the original draft](../src/main-flawed.tex), theorem
`forest` in the section on stability implying completeness. The middle
at an idempotent node shares its idempotent state with both shallow
flanks. Transfer the two cuts and use the lower pair for this middle.
The empty and letter cases use the unit triangle and the transferred
marked cut. This proof is pointwise in the first word. For this particular
ordered quotient one can also read the implication immediately from
$u\le_W v\Rightarrow q(u)\le q(v)$.

## Section 2 and the order of computation

I checked the generation lemma independently of any saturation
completeness assertion. The following are its critical dependencies.

1. The bounds apply to all sources and targets with the same choice
   of sign. Appending requests handles decoration. Recording an
   arbitrary finite observer as a discrete base coordinate preserves
   cuts. The maps $D_i^R$ preserve binary products by transfer and
   the cut law. At the empty word they contain the label unit, which
   suffices for all decorated unit pairs. Equality to the unit would
   be too strong. The audited revision makes this explicit.
2. At a literal, isolate the literal in each target procedure. This
   deals with the target's actual labels at the literal even when they
   strictly exceed the label unit. At order one, taking the finite
   hull on the observed labels suffices. In higher orders the initial
   top decoration of the plus family is already product closed.
3. For an actual minus fresh generator, all additional demands at its
   idempotent source are idempotent. The smaller-level demands agree
   at the compared endpoints. This proves coverage by the finite rule,
   including the observer coordinate. Conversely, a returned plus
   choice has actual comparable endpoints in the prescribed families
   at orders above two. Lower reversal transfers the smaller requests.
   At order two the content condition suffices after powering. The
   two powered old flanks and the same-word calculation supply every
   required middle **in the plus target**. Thus the output lies in
   the next plus hull, which is exactly the upper promise needed.
   Equality with the projection of the isolated fresh set is unnecessary.
4. The padded generator has cuts by splitting one copy of $H=HH$
   and leaving the fresh label on the other. The induction on order
   can therefore generate its hull. In proving the minus bound, the
   observer is already part of the base label. Compact leaf covers and
   the bounded blocks work for products of profinite atoms. Lower
   Boolean equality cells are legitimate gap languages at the next
   level. The family $Q_b^-$ is fixed independently of the auxiliary
   observations. Compactness therefore gives one witness agreeing on
   all lower Boolean tests, preserving every remaining request.
5. For $\Pi_{j-1}\to\Sigma_j$, apply generation only through order
   $j-1$. Build the exact intermediate rows by the finite fresh rule
   and generation of its padded products at that lower order. The
   minus hull and promised plus bound then agree. The requested
   comparison at $j\ge3$ is a single level-$(j-1)$ demand on the
   middle, with the row and its observer as target. At $j=2$ the
   bounded scattered subword test preserves the original unpowered
   cell. Strict comparisons use only rows below the bound. No order-$j$
   terminal table is needed to construct or certify the expansion.

An alternative route to the positive semidecision alone would be to
parameterize the [compact ground proof](all-level-compact-feedback-proof.md)
by additional base labels certifying actual intermediate-row membership.
The needed certificates are closed under multiplication, weakening and
powering. The extra fresh rule sends a certified old $(h,t)$ and a
certified $z\le_{j-1}h$ to $(h^\omega,g_{\mu z}(t))$ in the next
row for idempotent $t$, justified above. At finite literals the extra
labels reduce to diagonal weakenings by singleton isolation. This route
would require checking the parameterized ampleness induction. The
verdict here uses the explicit finite procedures in Section 2.

## Independent checks of the other constructions

**Plateau.** The two sources agree on lower tests by the insertion
induction and its reverse at the preceding level. The gap automaton
maps every surviving run after a delimiter to a common suffix state.
Applying the word again either preserves that state or rejects, giving
$x^2=x^3$. Bracketed products and the identification of two full
patterns respect the identity and the congruence, since every nonempty
context kills a fully bracketed word. One upper image forbids the first
bit at a common source and the other forbids the second. No pattern
in the identified class survives. Lower tests and their quotients
cannot split the two sources, and adding syntactic morphisms of current
fibres cannot split current states. This disproves simultaneous
soundness throughout that refinement process. Both individual pairs
are genuine.

**Ordered junctions.** The restricted cover retains a representative
for each alternative at the prescribed syntactic coordinate. A lower
pair gives $qkq=q$ by insertion because all coordinate fibres lie
in $W$. The neutral bridges realize all of $H$ at one source,
with an independent choice for each occurrence. For nonunit $U$,
the equation $UD(rp)U=U$ factors any element through a nonidentity
idempotent by pumping repeated prefix values. For two such idempotents
the product $ebjej$ equals both $ej$ and $ebj$ by (L). This
makes any interior multiplier harmless. In the unit case the decoded
interval test survives replacement of the two inner endpoints at
their original syntactic values, even when they lie in one interval.
The seam condition for the triangle follows. The same prefix argument
gives stabilization of nonunit subset powers. The scattered-$tat$
example distinguishes the second and third marked powers.

**Binary extension.** The truncated alternating quotient respects
overlap multiplication because reduced length cannot decrease on
extension, and long words of the same endpoints agree in the original
aperiodic overlap monoid. The changed interval contributes exactly
$x$ or $xyx$ between arbitrary marked exteriors. This permits
adjacent replacements without sharing a witness choice. If $U=\{x\}$,
a forced pure interval precludes the $x$-to-$y$ lower pair and
$H$ excludes the neutral-to-$y$ pair. Thus the additional interval
test exists. In the remaining nonunit case a pure $x$ in $U$
provides a seam $1$ or $x$. One changed choice creates a single
$y$-run, giving $xyx$ after surrounding by $x$. Repetition and
the symmetric construction yield every required pure-to-pure product.
A long factor fixes the exterior class. Each short flank spelled in
$(UC)^\ell U$ for $\ell>L$ must contain a pure $U$-factor,
since every factor of reduced length at least two adds at least one
letter. Compressing the portion between two such pure factors proves
the full sandwich. Eventual subset-power increase follows by duplicating
a pure or unit factor, or any factor if all factors have length at least
two and the product is long. The rectangular-band example correctly
distinguishes $xyx$ and $xyxyx$ in the lifted cover.
