# A terminal scalar miss for identical-token cyclic certificates

The [cyclic rank rule](sigma4-cyclic-rank-certificates.md) allows an arbitrary finite seed morphism and expanding morphism, arbitrary finite context derivations, and its bottom full-alphabet rule. The following invariant applies to all these certificates, including erasing and reducible expansions and arbitrarily many levels of mutually dependent obligations.

## A bound on disjoint factors

For a finite word w and a regular language K of nonempty words, let `pack(K,w)` be the largest size of a family of pairwise disjoint K occurrences. For every derived level-two-or-higher comparison `P→Q`,

    alph(h(P)) ⊆ alph(h(Q)).

It holds for every listed obligation by the identical-token occurrence requirement. Alphabet inclusion is preserved under contexts and transitivity, so it holds for derived obligations, independently of lower-level proof details. Let `N=|h(P)|>0`. For every `k≥1` this implies

    pack(K,σhᵏ(P)) ≤ N·pack(K,σhᵏ(Q)) + N−1.             (1)

The left word is the concatenation of N expanded token blocks. At most N−1 disjoint nonempty occurrences straddle their boundaries. Each block also occurs verbatim in the right word, since the identical token occurs in `h(Q)`. Count the remaining occurrences separately in the left blocks; there is no need to choose distinct right blocks. If N=0 the expanded source is empty. The proof works for arbitrary K, with regularity useful in the limit.

For profinite points define unbounded packing by satisfaction of all regular tests for at least n disjoint occurrences. Passing to factorial limits in (1), unbounded source packing implies unbounded target packing for every regular K. This semantic implication also survives any finite chain of genuinely matched intermediate words and products. For products use `pack(K,xy)≤pack(K,x)+pack(K,y)+1` on approximants. Merely chaining unrelated scalar intermediates is in any case unsound. A scalar product of two cyclic certificates is already one cyclic certificate: take disjoint renamed libraries, retain both sets of obligations and multiply their endpoints.

There is a scalar consequence for any finite morphism α. If the right value is t, every token i in `h(P)` has `t∈M ασ(i) M`. Each source block always has that same value `ασ(i)`. A factor w of a block must therefore satisfy `t∈M α(w) M`. At most N−1 pairwise disjoint factors of the source may fail this condition.

## A missed pair of idempotents in an aperiodic monoid

Use the two [token-stream fibers](sigma4-infinite-cut-obstruction.md) with a genuine pair of idempotents s,t. Every s-word has skeleton in the regular first-order language `L_s` and all payloads good. Every t-word has skeleton in the disjoint language `L_t` and all payloads bad. The recognizing monoid is aperiodic. Let K be the regular language of all single complete good tokens `# b v $` in that construction. The fresh literal delimiters and the separation of skeleton and payload alphabets guarantee that no factor from K occurs in any t-word. Every s-word has one disjoint K occurrence for every skeleton position.

Suppose a cyclic certificate derived `P→Q` with these values at level four. Its right finite approximants are t-words, so (1) bounds the skeleton lengths of all left finite approximants by the fixed N−1. Take the finite set of skeletons of length ≤N−1 belonging to `L_s`. The test that the literal skeleton is exactly one of these words is `BΣ₁`: require that particular literal scattered sequence and exclude a longer literal-skeleton subsequence. It holds in every left approximant and in no right approximant. This contradicts the proved rank-growing comparison for sufficiently large k. The same proof rules out every cyclic comparison between any accepting E and F scalar fibers of this presentation. The construction cited above supplies an actual unrestricted `Σ₄` comparison of the stated s,t, independently of this negative proof.

Thus increasing certificate size, the number of communicating classes of h, or the number of contextual derivations never repairs this scalar omission. The terminal lower enumeration for the specified bare cyclic rule is strictly smaller than the true graph. Its proof by unbounded packing does not extend to an arbitrary profinite power operation: an unbounded number of copies can amplify one loss per copy.

## Substitution of certified pairs defeats the invariant

Here are two precise stronger procedures on finite input `α:A*→M`. Start `G⊆M²` with the diagonal letter images and the identity pair. Close under componentwise product. A finite cyclic certificate over the **letter alphabet G**, checked with the evaluation `γ:G*→M²` sending a letter to its pair, supplies a macro comparison `p≤Σ₄q` on the profinite G-words. Add

    (π₁γ(p), π₂γ(q))

and iterate. A certificate can equivalently use any subalphabet of G. For soundness choose actual raw comparison witnesses `u_g≤Σ₄v_g` for every individual letter g. The two substitutions μ and ν given by these left and right words yield `μ(p)≤Σ₄μ(q)≤Σ₄ν(q)`. The first step follows from inverse preservation under profinite substitution; for each test use finite representatives for its syntactic morphism. The second follows by multiplying the per-letter comparisons on finite approximants of q and passing to the limit. The same chosen pair is used at every occurrence of each macroletter.

* **Bounded catalogue.** Fix a bound b on the description length of finite cyclic certificates, including all seeds, expanded words, listed obligations, and the explicit derivations and matching positions used in their checks. Canonically relabel the finite alphabets and use a fixed finite encoding. At each stage enumerate every description of length ≤b over the current finite G and retain only those that pass the checks. The outer loop terminates after at most `|M|²` strict graph increases. Equivalently one may use any prescribed finite list of checkable certificate schemes with a finite effective instantiation list on each G. This is a finite sound lower calculation. No specific b sufficient for all inputs is asserted.
* **Unbounded catalogue.** Enumerate the bounds b and increasing graph stages fairly, including every bounded rule. This is a sound recursively enumerable lower construction on the same finite carrier. Every member has a finite derivation. Finiteness of the carrier does not detect the last increase. An equality test against a decreasing sound upper graph is valid when equality occurs.

Both variants, with a large enough explicit finite catalogue for the particular input in the first, derive the missed pair. For each skeleton letter b, use the [gate rank-lift scheme](sigma4-cyclic-rank-lift.md) in the payload alphabet, with literal tokens for its frame `# b` and `$`. This certifies the raw pair of values `g_b=(α(# b x $),α(# b y $))` for the two fixed gate payloads. The same scheme works with every aperiodic evaluation: its seeds use sufficiently high powers so that their values are the designated finite idempotent powers; the product and sandwich steps evaluate the required gate expressions in that evaluation. Next apply the gate scheme on the skeleton alphabet, with skeleton letter b assigned to the available macroletter `g_b`. The effective coefficient morphism now has image in the aperiodic `M²`. A letter identification when two `g_b` agree simply applies a letter morphism to the seed words; it preserves their equal-alphabet checks. The result is the pair of scalar values of `μ_x(ξ),μ_y(η)` from the stream construction. Finally power the pair in the finite graph to an idempotent. Its left entry s was already idempotent, and the right entry becomes the specified t. The finite instances of the two schemes and the necessary multiplications can be generated from the input table without a global comparison oracle.

This repair allows an unbounded number of old occurrences, each changed using the local witnesses of one macroletter. It therefore applies to nested comparisons with arbitrary choices of cyclic certificates for the literal blocks and the skeleton, not only to the displayed gate example. Whether the iterated catalogue reaches every genuine pair is a different question from the terminal miss proved above.
