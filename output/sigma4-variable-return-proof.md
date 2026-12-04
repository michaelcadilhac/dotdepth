# Periodic alignment on streams with variable returns

The phase schedule is `(0⁺1)*`. The set of return lengths is unbounded. A tracked profinite center in this class can fail **every** legal finite-period alignment on its given spelling. A finite proof using a pair of synchronized ω-terms handles such a center and an anchor with genuinely unbounded returns. The result concerns the specified center and anchor. Deciding all scalar pairs on the stream class remains open.

## Input and comparison conventions

Take a finite data alphabet `B`, a fresh literal delimiter `#`, and two nonempty finite palettes of colors `I₀,I₁`, with `I=I₀⊔I₁`. The regular payload languages `L_i⊆B*` partition `B*`. Supply Σ₃[<] formulas for both signs of every color. Their agreement with the regular languages is checked by finite automata. At each phase, the `L_i` have a common complete `BΣ₂[<]` type. Require the two unions of colors to be separable by `BΣ₂`. Both are regular lower covering/separation tests. The phase of an `i` is `π(i)∈{0,1}`. A raw token is `#w` of color `i` when `w∈L_i`. Thus the same literal delimiter is used at both phases.

Source and target specifications can be regular skeleton languages in `π⁻¹((0⁺1)*)` or regular languages on the raw streams with that schedule. In the first case take all raw realizations of their skeletons. In the second case retain their actual recognizing automata throughout. Intersection, containment in the stream grammar, and unbounded lengths of phase-0 runs occurring on accepted finite streams are effective regular tests. For the last test, look for an accessible, coaccessible cycle reading only phase-0 colors in the projected finite automaton for complete tokens, after eliminating ε moves. Require a nonempty cycle. If unbounded runs are part of the promise on both inputs, check each separately.

Write `u≤ⱼv` for upward preservation of every Σⱼ[<] test. A directed change of color may be proposed when there is a `≤₂` comparison between its token fibers; a proposed star can be tested by ordinary pointed lower covering. These tests describe admissible input data. A proof using changes simultaneously must supply **one substitution** `μ(i)=#b_i`, with `b_i∈cl(L_i)`, supporting every change used there. Use explicit ω-terms for the `b_i` and verify each claimed `μ(i)≤₂μ(j)` on these same terms. A certificate may contain a direct proof of the lower inequalities instead. If an application invokes a whole common palette type, check both directed inequalities between its chosen blocks at level two. Individual existential lower oracle answers do not assemble this substitution.

## Two finite proof rules

Both rules use a fixed token library `μ`, a reflexive set `R` of locally certified directed changes, and a tracked center `v` over `I`. The center is an explicit ω-term. A finite observer, including the original recognizing monoid, evaluates every term at its actual value. The ordinary product, pointed subfamily, power and previously proved polynomial insertion rules may accompany these nodes. For finite path guards, `cl(K)` always denotes the clopen profinite lift of a **regular** language `K`.

* **A flat periodic guard.** Choose a nonempty finite `P∈I⁺`, put `z=μ(P)^ω`, and take `K(P)` to consist of the words of length divisible by `|P|` whose letter at offset `j` is related by `R` to `P[j mod |P|]`. Check `P^ω v P^ω∈cl(K(P))` on its finite automaton. The [flagged-clock alignment proof](sigma4-unpadded-scalar-terminal-counterexample.md#a-sound-escape-using-a-periodic-alignment-of-directed-letters) gives `z μ(v) z≤₂z` and `z≤₃z μ(v) z`. Its proof works by replacing letters on finite aligned approximants and taking a limit. Impose `π(P)∈(0⁺1)⁺` when the template is required to be a legal return cycle.
* **A synchronized path with powers.** Choose a finite alphabet of directed transitions `T`, with two labels `l(t),r(t)∈I` and `(l(t),r(t))∈R`. Give an ω-term `d` over `T`. A finite-state path constraint is optional. If used, verify that `d` is in the clopen lift of the regular language of legal start-to-finish paths over these transition identities. The label morphisms send `d` to the two projected terms `l(d),r(d)`. Supply an explicit anchor term `Q=H^ω` over `I`. Check `μ(v)≡_{BΣ₂}μ(l(d))` and `μ(r(d))≡_{BΣ₂}μ(Q)` by two signed lower comparisons per equality. Supplied algebraic identities valid in every aperiodic finite image suffice for these checks. Put `z=μ(Q)`. Check any asserted stream constraints on the actual terms.

For each transition the two raw labels compare at level two. The preorder is closed under multiplication and limits. Induction on `d`, using common factorial powers at a power node, gives `μ(l(d))≤₂μ(r(d))`. The equality checks therefore give `μ(v)≤₂z`. With `x=z μ(v) z`, multiplicativity and actual idempotence of `z` give `x≤₂z`.

For either rule, `x≤₂z` gives `z≤₃z x z=x` by polynomial insertion. It also gives equality of the complete `BΣ₂` types. Every finite scattered subword of the infix `μ(v)` occurs in `x`, so `μ(v)≤₁x≤₁z`. Inserting `μ(v)` at the idempotent `z` yields `z≤₂x`. In particular, the observed comparison already implies the support inclusion.

In either rule, any supplied level-four uppers `μ(v)≤₄t_j` give actual uppers `x≤₄z t_j z` by one product construction. This is a lower predecessor `z` of **the same** upper source `x` on every arm. It does not transfer the scalar values of the projected path terms across a `BΣ₂` equality. The terms `z,x,z t_j z` are evaluated separately in the input monoid, including with group inputs. The path rule is additive to the flat rule. No compilation of every regular flat guard into a single path term is needed.

## A point defeating every flat legal period

Use one symbol per phase and `R={(0,0),(0,1),(1,1)}`. Define

```
V = (0^ω 1)^ω.
```

This point belongs to `cl((0⁺1)*)`. For **every** nonempty finite `P` containing a 0,

```
P^ω V P^ω ∉ cl(K(P)).
```

Put `k=|P|` and use common positive factorial exponents `n` divisible by `k`. The approximant `P^n(0^n1)^nP^n` has a prefix of length 0 modulo `k`. Its successive central 1s have offsets `0,1,…,k−1` modulo `k` during the first `k` returns, since each return has length `n+1≡1 mod k`. At least one central 1 is aligned with a 0 of `P`, an excluded change. All sufficiently large approximants fail, which proves the clopen assertion. The argument works whether or not `P` itself respects the schedule. Every nonempty legal `P` contains a 0. If `P` is made of 1s only, all letters are allowed at all positions and the displayed point passes the length check. Such a period lies outside the declared schedule. The same obstruction persists for refinements of these phase letters if the permitted changes still forbid phase `1→0`.

There are two important limits to this obstruction. First, `V′=(0^(ω+1)1)^ω` has the same full first-order theory as `V` and does align with `P=01`. Each return in its common factorial approximants has even length `n+2` and ends at an odd offset. Second, given **any fixed** finite observer `β`, choose a legal finite approximant `P` of `V` with `β(P)=β(V)`. The latter value is idempotent, hence `β(P^ω)=β(V)`. The center `P^ω` passes its own flat guard by reflexivity. Thus the pointwise assertion for the specified spelling cannot imply an all-stage scalar omission merely by choosing a larger finite observer. Replacing a jointly tracked center in a proof would also have to preserve its comparisons to the other terms.

## A finite proof for an unbounded-return anchor

Keep the same phases and changes, and set

```
Q = (0^ω 1 0 1)^ω
d = ((0,0)^ω (0,1) (0,0) (1,1))^ω.
```

Both `V` and `Q` are legal recurrent points. On every positive finite factorial expansion the returns of `Q` alternate between a long 0-run and a one-symbol 0-run. The right projection of `d` is `Q` by construction. Its left projection is `(0^ω 0 0 1)^ω`. In any finite aperiodic recognizing monoid the two extra 0 images after `0^ω` are absorbed. This remains true after substituting any raw profinite token for 0, so this projection agrees with `μ(V)` on every first-order language. The path proof now gives, on the very same block library,

```
μ(Q) ≤₃ μ(Q) μ(V) μ(Q),
μ(Q) ≡_{BΣ₂} μ(Q) μ(V) μ(Q).
```

This construction is realized by regular payload palettes with the required distinctions. Over `B={a,b}`, let phase 1 mean that the payload contains the contiguous factor `aa`, and let phase 0 be its complement. The regular tests have both signs in Σ₃ and distinguish the phases in `BΣ₂`. Take `t=(ab)^ω`, `μ(0)=#t`, `μ(1)=#t a t`. The latter has an `aa` factor at the seam between the inserted `a` and the following copy of `t`, and the former has none. Since `a≤₁t`, the level-two polynomial inequality gives `t≤₂t a t`. Adding `#` gives the required directed change. Each singleton palette is pointlike. A single supplied ω-term proof and regular membership check thus verifies every lower premise of this example.

The anchor is genuinely outside finite-period phase templates **as a theory**. Its phase sequence has infinitely many 1s and arbitrarily long consecutive 0-runs, as witnessed on increasingly long finite approximants. A nonempty finite phase period with a 1 has a finite bound on consecutive 0s in every power; a period with only 0s has no 1. These are first-order distinctions. They carry to the raw stream in this example because phase-0 and phase-1 positions are first-order definable at the literal delimiters. This statement fixes the two raw blocks. It leaves open other alphabets of derived macro blocks, alternative anchors for a scalar edge and proofs using several nodes.

## A residue invariant for a single flat guard

Fix a modulus `m≥1` and a set `A` of colors closed upwards under the allowed changes. Let `Hₘ(w)` collect the residues modulo `m` of the zero-based positions carrying a color in `A`. Each residue has a regular occurrence test, so this definition extends to profinite skeletons. For a finite period `P` of length `k`, sufficiently large finite powers visit every possible shift of its positions. Hence

    Hₘ(P^ω) = ⋃_{j≥0} (jk + Hₘ(P))   in ℤ/mℤ.

Every word of `K(P)` can carry an `A` color only at a slot where the repeated template carries one. Thus `Hₘ(w)⊆Hₘ(P^ω)` throughout `cl(K(P))`. For an aligned conclusion `w=P^ω v P^ω` its prefix supplies the reverse inclusion. Every flat guard therefore preserves this residue set from its template anchor to its aligned conclusion.

For `A={1}` and `m=3`, take a sufficiently large factorial `n`. Each block `0ⁿ101` has length divisible by three and its two 1s occur at residues 0 and 2. In `(0ⁿ1)ⁿ` successive 1s visit all three residues. Passing to the limit gives `H₃(Q)={0,2}` and `H₃(QVQ)={0,1,2}`.

One finite raw observer suffices to distinguish these two roles. Take the syntactic morphism of the regular stream language that forbids a phase-1 token at index 1 modulo three. A finite automaton decodes each regular payload color and counts token indices. For any token substitution respecting the palettes, its inverse image on finite skeletons is precisely the corresponding residue test. Continuity extends this identity to profinite skeletons. Every flat template with the observed value of `μ(Q)` passes the test. By the invariant its aligned conclusion also passes, whereas `μ(QVQ)` fails it. This excludes every alternative period, center and choice of representatives in a single flat node with these two prescribed scalar values and the stated directed changes. The synchronized path realizes both values. This observer uses a periodic counter.

## Distinct finite endpoints at level four

The level-three transfer yields a genuine directed level-four pair inside the same schedule and payload palettes. A finite aperiodic recognizer distinguishes the two endpoints. No new token symbol is needed.

Work first over phases. Put `D=001`, `X=DQ`, `Y=D Q V Q`, `U=Y^ω`, and `V₄=Y^ω X Y^ω`. Apply the fixed substitution `μ` above to all five expressions. The transfer and multiplication give `μ(X)≤₃μ(Y)`. The level-four polynomial inequality gives

```
μ(U) ≤₄ μ(V₄).
```

In a legal skeleton, call a return the maximal run of 0s together with its terminating 1. Use the number of 0s for its length. Call a length-2 return a marker and a return of length at least three long. Let `K` be the subset of the legal streams for which there are two consecutive markers with **no** two consecutive long returns strictly between them. This is a regular first-order test. For example, name the terminating 1s of the two markers, check their preceding 0-runs have exactly length 2, and exclude an intervening marker and a pair of adjacent long returns both internal to these endpoints. The first return is handled by the start of the word. Every condition uses just order, phase labels and first-order quantifiers.

Evaluate the macro terms at common factorial exponents `n≥3`. In `Q` the sequence of return lengths is `n,1,n,1,…,n,1`, while `V` has `n` consecutive length-`n` returns. The endpoints of every displayed component are at full-return boundaries, so concatenation preserves these sequences. Only the displayed `D` occurrences are markers. Between successive markers of `U` there is always a full `Q V Q` containing adjacent long returns. Between the marker of the inserted `X` in `V₄` and the following marker there is precisely one `Q`, whose long returns are isolated. Taking profinite limits shows `U∉cl(K)` and `V₄∈cl(K)`.

Use the two explicit raw payloads above. Complete finite approximants to `μ(0),μ(1)` have the stated colors for all sufficiently large factorial exponents. On raw streams each return condition of `K` is first-order definable on the delimiter positions, since both data colors are first-order definable on their token intervals. Define `E` as the legal raw streams whose skeleton fails `K` and `F` as those whose skeleton passes it. The comparison witnesses belong to `cl(E)` and `cl(F)` respectively. Thus `E` is not Σ₄-separable from `F`. Their product syntactic morphism is finite and aperiodic and evaluates the displayed ω-terms to different scalars. These scalars give a genuine graph edge. In particular `E∉Σ₄` and `F∉Π₄`: otherwise `E` or the complement of `F` would separate them.

**Flat recovery at every aperiodic finite observation.** Fix any finite aperiodic observer `α` on the raw alphabet and compose it with `μ`. Choose a legal finite approximant `P` to `Q` with `αμ(P)=αμ(Q)`, an idempotent. Such a `P` exists because the fiber is clopen; it can also be found by evaluating the displayed finite power approximants. It ends in 1. Write `k=|P|` and set `V′=(0^(ω+k−1)1)^ω`. For positive factorial `n` divisible by `k`, every `V′`-return has length `n+k`, including its final 1. Thus each 1 is at offset `k−1`, which carries 1 in `P`. Zeros match either symbol. This proves `P^ω V′ P^ω∈cl(K(P))`. The raw centers `μ(V′)` and `μ(V)` agree throughout FO by aperiodicity, so existing Σ₄ upper comparisons at `μ(V)` also hold at `μ(V′)`, and `αμ(V′)=αμ(V)`. With `z′=μ(P)^ω`, the flat rule now produces `z′≤₃z′ μ(V′) z′`. It has the same two `α`-values as the synchronized transfer. Prefix the same `μ(D)` and apply the same level-four polynomial lift: both resulting endpoint values agree with `αμ(U),αμ(V₄)`. Include any desired finite aperiodic stream-constraint recognizers in `α` before this construction. This proves flat recovery for these finite endpoints. It does not identify the full theory of `z′` with the specified theory of `μ(Q)` or preserve unrelated constraints on a shared anchor.

## Extraction question

Here is one fixed calculus for the extraction question. Its scalar query is binary. Its intermediate judgments are `p≤ⱼq` for explicit raw ω-terms and `1≤j≤4`. A claimed star is a finite tuple of these judgments with a literally shared source term. Proofs are finite DAGs with these rules.

1. Allow reflexivity at any level and independently checkable comparisons of explicit terms at levels one and two. In particular, this includes the block-library checks above. Sound algebraic rewrites valid for all finite aperiodic images may be supplied as proofs of both directions, without identifying their values in the input monoid.
2. Allow componentwise product, simultaneous ω-power, transitivity with the identical intermediate term, restriction from a higher to a lower level, and substitution by one explicit raw ω-term per letter in a proved inequality. All are sound by multiplication, closedness, fragment inclusion and inverse preservation. For substitution, any fixed formula can be tested in a finite recognizing monoid in which the chosen terms have finite word representatives, so ordinary inverse word-morphism preservation suffices.
3. From `p≤ⱼq`, for `j<4`, infer `q^ω≤ⱼ₊₁q^ω p q^ω` by the polynomial inequality. Finite unions of claimed upper targets at a common source mean listing their individual proofs using that exact term. Discarding arms is allowed.
4. Allow the two finite alignment nodes above with their stated hypotheses. In either case their actual conclusions are `x≤₂z`, `z≤₃x` and `z≤₂x`. Carrying a tracked upper family at the center uses the ordinary product rule. The supplied local graph, all path transitions, term labels, stars and any regular automata are explicit finite data.

Both alignment nodes are derived rules in this calculus. Rule 1 already checks the explicit comparison `x≤₂z`, and also the reverse comparison proved from scattered subwords above. Rule 3 gives `z≤₃x` since `z^ω=z` and `zxz=x`. The residue invariant distinguishes the two methods for constructing a single inference. An omission from the full calculus would require an invariant covering rules 1–4 and every choice of endpoint witnesses.

Fix any finite input morphism `α` and two endpoint scalars `s,t` in its reachable image. A successful certificate ends with `p≤₄q`, `α(p)=s`, `α(q)=t` and any specified regular stream constraints satisfied by the actual respective terms. Certificate size, period length, number of states and term nesting may depend arbitrarily on the input. The open question is whether for every declared stream input and **every** scalar pair admitting a genuine Σ₄ comparison in the required regular domains, some such finite proof succeeds. An all-derivation invariant excluding a genuine scalar pair would refute this conjecture for the stated calculus. Neither the fixed-period obstruction nor the explicit positive Σ₄ pair settles it.
