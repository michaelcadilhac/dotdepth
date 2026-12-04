# A fixed aperiodic monoid with unbounded pointwise marked cuts

Put `C=Σ₃[<]` and `W=Σ₄[<]=Pol(co-C)`. For a finite morphism `α` and a profinite word `u`, define

    D(u) = {α(z) : z≤_C u},
    J(u) = {α(v) : u≤_W v}.

The marked-cut formula considered in the cutoff search is

    J(u) = ⋂ D(u₀) α(a₁) D(u₁) ⋯ α(aₖ) D(uₖ),

where the intersection ranges over actual factorizations `u=u₀a₁u₁⋯aₖuₖ` with literal letters as marks. At a fixed factorization, use finite intersections of `co-C` neighborhoods of the gaps to exclude every scalar outside the corresponding `D(uᵢ)`. This yields a `W` monomial containing the source and whose image is contained in the displayed product. Conversely a product member can be realized in every monomial at that cut by taking actual lower gap witnesses. Membership in every product therefore gives, for every `W` neighborhood of the source, a point of the desired scalar in that neighborhood. Compactness gives an actual upper point.

**Obstruction.** There is one fixed finite aperiodic morphism `α` and fixed scalars `s,t` such that for every positive integer `n` there is a source `uₙ` of scalar `s` with `t∉J(uₙ)`, while every marked cut of `uₙ` with fewer than `n` marks has `t` in its product. Thus no bound depending only on the morphism suffices for the marked-cut formula at each individual source.

## A good and a bad block of the same lower type

Take the fixed gate words `p₀≤_W p₁` from the [aperiodic sandwich reduction](sigma4-sandwich-bound-hardness.md). Set `x=p₁` and `y=p₀`. They share a complete `Bool(C)` type. The distinguishing language `K` from that construction belongs to `W`. Indeed `K` tests for an interval between two consecutive literal `h` letters with no `c(ab)*c` factor. Over the data alphabet `{a,b,c}`, occurrence of the factor `c(ab)*c` is a `Σ₃` marked product, since `(ab)*` belongs to `BΣ₂` by literal endpoint and adjacency tests. Its absence is `Π₃`. Marking the two literal `h` positions then gives a `Σ₄` test. The gate construction gives `x∈cl(K)` and `y∉cl(K)`.

## The fixed evaluation

Use the fresh literal delimiters `#,$`. A token is `#v$` with data `v` over the gate alphabet. A deterministic parser accepts only valid token sequences at its boundary states. Its boundary states also carry a permanent bit recording that at least one completed token has payload outside `K`. From a boundary, a start `#` initializes the finite syntactic recognizer of `K`. The final `$` returns to the boundary and sets the bit if the payload is outside `K`. Unexpected letters go to an absorbing dead state. An internal head is sent to dead by a start.

Every nonempty complete token sequence has one of two transformations. The value `s` preserves the bit, the value `t` sets it, and both send internal heads to dead. Conversely the fibers of these two transformations contain only nonempty complete token sequences of their stated kind, as seen by executing from boundary bit zero and from an internal head. The image is aperiodic. In words with a start, the nondead parser state after that start depends only on the bit and the suffix. Repeated starts either reach dead, return to a common boundary before the next start, or die at that next start. The only possible bit motion is zero to one. In words without a start the only cycle among live parser phases lies inside the aperiodic payload recognizer. These properties force stabilization of every element's powers.

## Unbounded marks at the fixed scalar

For `uₙ=(#x$)^n`, the marked product of exactly `n` good tokens, with empty exterior gaps, is a `W` language containing `uₙ` and excluding the whole `t`-fiber. Its closure contains `uₙ` by continuity. Hence `t∉J(uₙ)`.

In any cut with fewer than `n` marks, some entire token has no marked position. This also holds for actual profinite factorizations. Approximate the gaps in the cut and the `n` payloads simultaneously by finite words. The two concatenations can be made equal at arbitrary fine recognizable neighborhoods of all factors. Indeed the products of the finite neighborhoods on both sides are regular and their clopen closures contain the common product, so their intersection contains a finite word. The finite words admit both the cut and the `n`-token decomposition. Pass to a convergent subsequence on which the unmarked token and its containing gap are fixed. The resulting cuts place one full token inside that gap.

Replace the payload `x` of this token by `y`. The old and new points of the affected gap have the same complete `Bool(C)` type by congruence, so the new gap is `C`-below the old one. All other factors are unchanged. The resulting word has scalar `t`, proving membership in the cut product.

The same fixed morphism does have a genuine pair `(s,t)`. Use the source `(#x$)^ω` and insert one bad token `#y$` between two copies of that source. The two token choices have the same Boolean lower type. The padded middle and the source have the same Boolean lower type as well, and the polynomial inequality gives the `W` comparison. The obstruction is therefore to bounding cuts at every fixed source, while the graph test can use a different source in the same fiber.

## False graph pairs with boundedly many idempotents

The same words give a graph-level lower bound if the parameter is the number of idempotents. For each positive `n`, extend the fixed parser by a count of completed tokens, with cap `n+1`. Every successful final delimiter increments this count, capped, and other letters preserve it. Let `sₙ,tₙ` be the transformations of a sequence of exactly `n` good tokens, and a sequence of exactly `n` tokens with at least one bad token, respectively. Their complete fibers are precisely the specified languages. Execution from the initial boundary with count and bit zero identifies both the exact token count and the bad-token flag. Conversely every such complete sequence has the same transformation, since it kills internal heads, updates the flag uniformly and shifts all initial boundary counts by `n` with the cap.

The new evaluation is aperiodic. The previous control and flag dynamics stabilize under powers. The count only increases, so along each surviving trajectory it stabilizes as well. In addition the number of idempotents is bounded independently of `n`. An idempotent represented by a word without a final delimiter preserves the count. One represented by a word containing a final delimiter sends each surviving head to the cap. Indeed that word must act successfully from the head it produced on the first application, and each successful application containing the delimiter increments the count. The idempotence equation forces saturation on the first application. In either case the idempotent transformation is determined by the old control and flag action, independent of the count, together with the choice of preserving the count or saturating it. If the fixed parser's old transition monoid has `m` elements, there are at most `2m` idempotents.

The pair `(sₙ,tₙ)` is false, witnessed by the `W` product of exactly `n` good tokens. Any `W` separator expressed as a finite union of top monomials must have some monomial containing the point `uₙ` in its closure. If its top degree were smaller than `n`, an unmarked token could be replaced by a bad token as above. That would give a point of the `tₙ`-fiber in the same monomial. Consequently the least possible top degree of a separator grows without bound in this family, even though its monoids have boundedly many idempotents. The argument concerns degree in marked products over `co-Σ₃`, with arbitrary lower tests in the gaps.

The semigroup generated by the idempotents is in fact independent of the cap, up to isomorphism. Represent an idempotent by its old partial action and its counter action on live heads. An old idempotent action realized by a word without a final delimiter has a lift preserving the counter for every cap. An old idempotent action realized by a word with a final delimiter has a lift saturating the counter for every cap, obtained by powering the word. Conversely each lifted idempotent has one of these forms by the preceding argument. Products multiply the old actions and saturate the count if either factor saturates it. When the old action is everywhere dead, the two modes coincide. Thus the counter-augmented family also has no graph-safe degree bound depending only on the idempotent-generated semigroup.

The same family gives a linear degree lower bound in the full monoid size. For each raw word with a surviving head, every literal final delimiter completes a token on that head, so the counter increment is the number of these delimiters, capped. Hence its full action is determined by one of the fixed old transformations and one of n+2 counter increments. The new monoid size is at most m(n+2), while the minimum degree is at least n.

## A coinductive condition on all literal cuts

The same formula gives a criterion without a chosen degree bound. Let T(u) be a family of subsets of M, one for each profinite point u. Suppose T(u)⊆D(u), and whenever t∈T(u) and u=v a w with a literal letter, there are b∈T(v),c∈T(w) with t=b α(a)c. Then T(u)⊆J(u) for every u. Indeed iterate the condition along any marked factorization. Each gap value can be realized by a Σ₃ predecessor, so t belongs to the corresponding cut product. Taking the intersection proves the assertion.

The actual assignment J satisfies both conditions. Inclusion in D follows from Π₃⊆Σ₄. For transfer at a literal cut choose one actual Σ₄ upper of u of scalar t. If every matching marked factorization of that upper fails one of the two Σ₄ comparisons of the outside factors, finitely many Σ₄ neighborhoods of the corresponding source factors exclude all matching cuts, by compactness of the cut space. Their marked product is a Σ₄ neighborhood of u which excludes its upper point, a contradiction. Hence J is the largest family satisfying the two conditions.

This form separates the two obligations for a finite certificate. It must guarantee each proposed lower comparison D(u), and it must propagate proposed targets through every literal cut of its represented points. Neither obligation is discharged by bounding cuts at one fixed source.
