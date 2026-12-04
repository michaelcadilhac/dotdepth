# Bounded generator arity fails for mixed witness registers

Write `C=Σ₃[<]`, `W=Σ₄[<]`, with comparisons preserving truth upwards. A four-role tuple has one lower comparison `w≤_C u` and two upper comparisons `u≤_W v₁,v₂`. The heterogeneous release is

```
u^ω ≤_W v₁^ω w v₂^ω.
```

The polynomial inequality at `u` and multiplication of the two powered upper arms prove the rule on actual words. Its proof is uniform for successive levels. The obstruction below limits **how comparisons enter a register calculation**, even allowing the release at any step.

**Theorem.** For each `k≥1` there exists a finite aperiodic recognizing monoid with a genuine off-diagonal `W` pair on which every `W` judgment of the bounded-generator calculus below is diagonal in the monoid. There is no bound on the number of registers, number of auxiliary comparisons, reuse of witnesses, products, powers, releases, or length of a finite derivation. The bound is on the alphabet of each independent macro comparison. At the same input, an unrestricted lower-level regular pair binder provably escapes the diagonal.

## Exact calculus being bounded

A state has a finite tuple of actual profinite words over the input alphabet, a finite observer value on each port, and designated true `C` or `W` comparisons. Registers can be copied, forgotten, or reused. One may introduce arbitrary words as fresh parameters, combine independent tuples on disjoint variables, and require exact identities such as `x=yz` or `x=y^ω` among the chosen words. Such identities permit reuse of the actual compound word; they are not inferred from equality in a finite observer. Conditions on a tuple may restrict its applicability. They may not certify additional independent directed comparisons except by the following rules.

* Admit reflexivity, proved FO equivalences, product and ω-power of comparisons, and transitivity on the same intermediate word. A `W` comparison gives both directions at `C`, because `W` contains `C` and its complements. Permit the heterogeneous release above including reflexive arms. A projected subtuple retains only proved comparisons. Exact identification of words transports their existing facts.
* A fresh binder may use **any true finite diagram** of `C` and `W` comparisons on profinite words `p_j` over some alphabet `I` of size at most `k`. A single substitution of input words for its letters is permitted. This grant is for proving a negative result and can be stronger than an implemented lower-level solver.
* More generally use one substitution `μ_j` per role and return the tuple `μ_j(p_j)`. For each desired edge `p_i≤_D p_j`, `D∈{C,W}`, require already proved `μ_i(a)≤_D μ_j(a)` for every macroletter `a` (reflexivity suffices for a common assignment). All ports and letters of the same substitution are fixed throughout this operation. This rule is sound: use inverse preservation under the first substitution and then multiply the letter comparisons on approximants to the right-hand macro word. Ordinary inverse morphisms suffice for profinite substitutions, by selecting finite representatives in the syntactic morphism of each fixed test.

In particular a binary-zone binder can occur any number of times with arbitrary fixed framing, and the number of distinct letters used by the entire calculation is unrestricted. At `k≥2` the finite sequence of binary zones in the [joint-state control](sigma4-alignment-search-design.md#joint-witness-states-and-an-exact-first-test) is covered by this rule and products. A fresh `C` query over arbitrary regular languages on the full input alphabet is a stronger primitive. Likewise there is no rule here supplying an arbitrary new `C` proof by lifting a level-two comparison of unbounded alphabet arity. Checking exact equations or restricting regular domains is distinct from adding such a comparison.

## A finite observer on which small presentations have diagonal upper graphs

Use the [redundant-track language `K_m`](sigma4-bounded-arity-macro-obstruction.md) with `m=k+2` and its finite aperiodic syntactic morphism `α:A*→M`. There are `m+1` private binary tracks in each marked token. Validity requires all tracks of each token to have one common color. A track has color 1 when its first repeated adjacent pair is `aa` and color 0 otherwise. The language accepts the streams whose bit skeleton is in the coded language `J` of that construction. We need the following strengthening of its small-presentation calculation:

```
For every alphabet I of size ≤m and every morphism β:I*→M,
every fiber of β belongs to BΣ₃[<].                       (1)
```

Choose a finite raw representative of every generator image of `β`, giving a word morphism `f:I*→A*` with `α f=β`. Fix arbitrary finite raw left and right contexts. At least one private track has no nonempty generator spelling wholly in its data alphabet. In a word of the form `x f(w) y` any contiguous run in this track can therefore meet at most two nonempty generator spellings, plus the exterior contexts. Otherwise a wholly internal nonempty spelling belongs to that private alphabet. This bounds every such run by a constant depending only on the representatives and contexts.

The uncolored stream grammar belongs to `BΣ₂` by endpoint and local adjacency tests. Existence of a mismatched token belongs to `Σ₃`: mark its literal boundaries and use the two signed `Σ₃` track-color tests in the appropriate data intervals. Thus validity itself belongs to `Π₃`, not requiring an unrestricted Boolean combination at the third level. On a valid stream with the bounded private track, read the token positions at its literal track marker. Either sign of the bit can be tested in `Σ₂` by a finite list of complete bounded payloads up to the next marker, checking adjacency. The signed order, successor and endpoint predicates on these marker positions are also available in `Σ₂`.

The skeleton language `J` has a `Π₂` formula in the signature with successor, endpoints and emptiness. The uncoded ternary predicate forbids a factor `c a* c`, hence is `Π₂[<]`; its code `01,001,0001` allows both signs of each decoded letter by an existential bounded-window test in the enriched signature. These existential tests merge with the last existential block of the `Π₂` formula, and code validity is a Boolean combination of fixed-window and endpoint tests. See the [explicit decoding calculation](sigma4-nonuniversal-proper-alphabets.md#a-ternary-terminal-miss-even-when-the-smaller-graphs-are-known).

Consequently the bounded-track interpretation of `J` is `Π₃[<]` on the raw bounded region: use the `Σ₂` presentation of its signed interpreted matrix after the `∀∃` macro prefix. Guard with validity, and handle ε separately. This gives a `Π₃` language agreeing with `K_m` on every `x f(w) y` for this choice of `x,y,f`. Two-sided quotients and inverse morphisms show that `{w:x f(w)y∈K_m}` is `Π₃` for each context. A finite set of contexts distinguishes the finitely many syntactic values. Their signed truth vectors define the `β` fibers, proving (1).

For completeness the off-diagonal pair uses the actual profinite witnesses of the redundant-track construction. Put `g=c a^ω`, `d=c a^ω b a^ω`, `p=d^ω`, `q=d^ω g d^ω` and code the three symbols by `01,001,0001` using `h`. The coded points satisfy `h(p)≤_{DD₃/₂}h(q)` and only the first belongs to the closure of `J`. Substitute one whole token per bit, with its data tracks the corresponding copies of the two [common-`BΣ₂` bit witnesses](sigma4-bounded-arity-macro-obstruction.md#a-track-with-two-hidden-colors). Denote this substitution by `ν`. The two token images have the same `BΣ₂` type. The [common-type pullback](sigma4-pointlike-substitution.md#substituting-words-with-one-common-lower-type) therefore gives `νh(p)≤_Wνh(q)`. Their acceptance by `K_m` differs. This supplies an actual finite scalar pair outside the diagonal, without assuming completeness of any saturation.

## The contextual relation for lower ports

On `M` define `x R y` by the following finite condition:

```
for every a,b∈M, if e=(a y b)^ω then e (a x b) e=e.
```

The relation is reflexive by aperiodicity. It is stable under exterior multiplication by absorbing that multiplication into `a,b`. For transitivity suppose `x R y` and `y R z`, fix `a,b`, and put `e=(a z b)^ω`. Then `e(a y b)e=e`. Apply `x R y` with contexts `e a` and `b e`. Its idempotent is `(e a y b e)^ω=e`, so `e(a x b)e=e`. Thus `R` is a stable preorder. It is closed under products, powers and finite-image limits.

Every true `C` comparison `p≤_C q` over at most `k` letters projects to `β(p) R β(q)` for every evaluation `β` in `M`. Indeed take two new letters with images `a,b`. In the extended alphabet of at most `k+2` letters, concatenate these two contexts around both words. The comparison persists, by restriction to the original alphabet and quotient closure. The polynomial inequality at level four gives a `W` comparison from the ω-power of the contextual right word to that power enclosing the contextual left word. By (1), every `W` comparison in this presentation has equal scalar images, since each fiber is itself a `W` test. That equality is exactly the defining equation for `R` at `a,b`.

## All-derivation invariant

For every registered `C` comparison the scalar images are related by `R` in the displayed direction. For every registered `W` comparison the images are equal. FO equivalences have equal images because `M` is aperiodic. Products, powers, exact identification and transitivity preserve the invariant by the stable preorder proof. Forgetting an upper comparison to either lower direction is safe by reflexivity.

For a mixed macro operation evaluate both macro words first by the left substitution. The preceding argument supplies `R` for a lower edge and (1) supplies equality for an upper edge. On the right macro word, changing to the right substitution preserves the corresponding relation by the already established per-letter facts, multiplication and passage to the finite-image limit. Compose the two relations. This proves the invariant even when a macro node binds many different roles and different directed edges simultaneously.

For a release put `r=α(w)`, `s=α(u)` and `e=s^ω`. Both powered upper images equal `e`. Since `r R s`, the contexts `a=b=1` give `e r e=e`. Hence the released upper comparison is again diagonal. This proof is independent of the number of live registers or how far apart their premises were obtained. The displayed off-diagonal pair is consequently absent from **every** finite derivation of this calculus.

## Why an unrestricted lower binder changes the theorem

The **same omitted endpoint** is obtained by one unrestricted lower binder. The substitution `ν` pulls `C=Pol(BΣ₂)` tests back to `DD₁/₂` by the one-polynomial-layer part of the common-type proof. Indeed every required `BΣ₂` quotient sees one value on the two substituted letters; its powers stabilize, so the inverse base test is finite or cofinite in length. Expand markers at the finitely chosen offsets and use idempotence of polynomial closure. The nonerasing fixed code `h` preserves the `DD₁/₂` comparison `g≤d` by the same marked-product calculation over the empty-word basis. Hence `w=νh(g)≤_C u=νh(d)`. Its ordinary release with reflexive upper arms is exactly

```
X=νh(p)=u^ω ≤_W u^ω w u^ω=νh(q)=Y.
```

This only requires the true lower query on the two scalar fibers of `w,u`. Any other simultaneous lower witnesses in those fibers give the same projected release. If an idempotent pivot is required, use `Y≤_C X u X≡FO X` by the same comparison and aperiodicity of FO, then `X Y X=Y`. These lower queries are findable by ordinary level-three separation on pairs of scalar fibers. Thus bounded generator arity is an actual limitation of the given premise language, and unrestricted regular lower binders are a substantive extension. The theorem leaves open completeness of the extended register calculus.
