# Σ₄ separation on binary aperiodic inputs

Let `α:{a,b}*→M` be a finite morphism whose two letter images have eventually constant powers. In particular this holds when M is aperiodic. Directed Σ₄[<] separation of any two languages recognized by α reduces effectively to finitely many separation queries at dot-depth 5/2, or equivalently Σ₃ over the signature with order, successor, endpoints and the empty-word test. The reduction also computes the entire directed Σ₄ graph on the reachable image of α.

## Run truncation preserves the pure-order levels

Choose N≥1 with α(a)ᴺ=α(a)ᴺ⁺¹ and α(b)ᴺ=α(b)ᴺ⁺¹. Let T retain just the first N symbols of each maximal constant-letter run. Then αT=α. More generally let Tₛ start with a prescribed last letter and capped count, or with the empty initial state. The state transition on another letter resets the count to one and emits the letter. On the same letter it increments the capped count and emits only if the old count was below N.

Each Tₛ preserves scattered-subword inclusion. Given an embedding of u in v, the matched positions of one run of u meet runs of its letter in v. No run of v supplies matches for two different runs of u, since a different matched letter would have to intervene. The retained capacity among the runs used for a single run of u is at least the truncated length of that run. Indeed the capacities are all N, except for a possible reduced budget on the initial run of v. Only the initial run of u of the same letter can use this reduced budget, in which case it has the same reduction. Choose matches among the retained positions in the corresponding runs of v, in order. Consequently each Tₛ pulls Σ₁ back into Σ₁ by the finite basis of upward-closed scattered-subword sets, and pulls BΣ₁ back into BΣ₁ by Boolean closure.

For fixed starting and ending states s,t, the words sending s to t form a Σ₂ language. Handle ε and words with a single run by unary length tests. Otherwise the final raw letter and its last-run length determine t. An exact last-run length below N, and a last-run length at least N, are both Σ₂ tests. For example, split after the last occurrence of the other letter, then test a length within the resulting unary suffix. The finite state partition also gives complements of the state tests in Σ₂.

Induct on j≥2 using Σⱼ=Pol(BΣⱼ₋₁). Given a marked product in the output, mark in the input the raw positions that emit the selected marks. Guess the states before and after each marked letter, retaining only transitions that emit it. For each gap with output test K∈BΣⱼ₋₁, intersect Tₛ⁻¹(K) with the test that the raw gap sends s to its prescribed ending state t. The inverse gap test belongs to BΣⱼ₋₁ by induction and the state test belongs to Σ₂⊆Σⱼ. Their intersection is in Σⱼ. The resulting union of marked products is in Σⱼ because polynomial closure is idempotent. This proves Tₛ⁻¹(Σⱼ)⊆Σⱼ and gives the Boolean step for the next induction. The construction is effective.

If E,F are recognized by α, write E′,F′ for their restrictions to the capped words. Any separator for E′,F′ pulls back under T to a separator for E,F at the same pure-order level. The converse follows by restricting the separation requirement to the capped words.

## The finite block presentations

Let I={\((i,j):1≤i,j≤N\)} and define the word morphism h by h(i,j)=aⁱbʲ. Every capped binary word has a unique form

    b^p h(w) a^q,     0≤p,q≤N,  w∈I*.

The initial b-run and final a-run are the two exterior pieces. The remaining runs pair consecutively into nonempty a-runs and b-runs. The classes of capped words for the different p,q are disjoint and belong to BΣ₂. Cappedness forbids the fixed factors aᴺ⁺¹ and bᴺ⁺¹, and the exterior counts are fixed bounded prefix and suffix tests. For each p,q form the two regular macro languages

    E_pq = {w : b^p h(w) a^q∈E},
    F_pq = {w : b^p h(w) a^q∈F}.

On the macro alphabet put DD₀={∅,{ε},I⁺,I*} and write DD₁/₂, DD₃/₂, DD₅/₂ for the successive polynomial levels of this hierarchy.

**From raw separators to macro separators.** Every code block contains both raw letters. For any fixed scattered pattern of length k, all macro words of length at least k therefore satisfy the pattern after applying h. Thus h⁻¹(BΣ₁) consists of finite or cofinite languages. Every finite or cofinite language is in DD₁/₂, by fixed-word and minimum-length marked products over DD₀.

Inverse images of marked products under this fixed nonerasing morphism expand into finite unions of marked products of inverse two-sided quotients of the original gap tests. To obtain the expansion, choose the macroletters containing the finitely many marks, group marks lying in one image block, and choose their offsets there. Between the marked blocks, a gap is tested on a fixed suffix of the previous image block, followed by the image of the whole intervening macro stretch and a fixed prefix of the next marked block. Gap pieces confined to one marked block are fixed words. Use quotient closure for the boundaries. Boolean inverse images commute with Boolean operations.

Apply this expansion successively to Σ₂=Pol(BΣ₁), Σ₃=Pol(BΣ₂) and Σ₄=Pol(BΣ₃). The first inverse lies in Pol(DD₁/₂)=DD₁/₂, the second in DD₃/₂, and the third in DD₅/₂. Exterior fixed contexts cause no difficulty since two-sided word quotients preserve Σ₄. A raw separator therefore gives a DD₅/₂ separator for every E_pq,F_pq.

**From macro separators to raw separators.** On h(I*) select the first a of each maximal a-run as one interpreted macro position. Over the enriched signature with successor, endpoints and the empty-word test, the domain predicate, macro label, macro successor and macro endpoint predicates all have both existential and universal one-block definitions. Each is determined by a fixed bounded labeled neighborhood with endpoint information, except for the inherited order, which is an ambient atom. For successor, inspect the next selected position in a window of length at most 2N+1 and compare it with the requested second position. Exhaustively listing the possible windows gives both the predicate and its negation by existential formulas.

Relativize any macro Σ₃ formula over the enriched signature to the selected positions. Treat the interpreted tests as atoms, then express its Boolean matrix as one existential block using their one-block definitions. This merges with the last block of Σ₃ on nonempty words. Eliminating the ambient successor and endpoint tests takes at most one extra block in pure order, since their Boolean combinations admit an existential-universal presentation. The empty case is handled separately by a BΣ₁ test. This lifts every DD₅/₂ separator to a pure-order Σ₄ language agreeing with it on h(I*). Intersect with h(I*) if desired, put the fixed exterior pieces back by concatenation, and unite the finitely many cases. The result separates E′,F′. Pulling it back by T separates E,F.

The exact finite reduction follows. Dot-depth 5/2 separation is decidable by Place's result for regular languages over any finite macro alphabet. [Place, *Separating regular languages with two quantifier alternations*](https://lmcs.episciences.org/4978)

## Covering and the mixed sandwich test

The same reduction decides Σ₄ covering when the source and all the targets share such a binary recognizer. Use a single N for the common morphism and form each bounded endpoint piece of every language. A raw cover restricts to a macro cover for each piece by the same quotient and inverse substitution. Conversely lift each macro cover, clip its members to the corresponding piece, and pull them back under T. Each resulting language still avoids the target avoided by its macro ancestor. Dot-depth 5/2 covering is decidable by the same result.

It also decides the [precise mixed sandwich premise](_archive/sigma4-sandwich-mixed-covering.md) for a binary aperiodic input. Its three directed comparisons have levels Σ₃ or Σ₄. They survive truncation, and put all four capped endpoints in one common piece since both levels contain BΣ₂. Within that piece the two translations applied to Σ₃ give dot-depth 3/2, just as those applied to Σ₄ give dot-depth 5/2. These translations apply to comparisons of the same profinite representatives by continuity, or equivalently by compactness of the regular fibers. The literal-token reduction of the mixed premise works on the enlarged macro alphabet with these dot-depth levels. Its proof only requires polynomial closure, quotienting, and complement duality for the lower class, which all hold here. Use the resulting dot-depth 5/2 covering oracle and take the finite disjunction over endpoint pieces.

## Scope

The result applies to any aperiodic monoid generated by two elements, even if its given presentation uses more letters. Choose literal representatives for the two generators and express every other input letter as a word in them. Inverse word-morphism closure in both directions makes the scalar graph independent of the chosen surjective presentation.

The construction also sends binary pure-order Σⱼ separation to dot-depth \(j-3/2\) separation for every j≥2, with agreement on the capped block presentations. For j≥5 the resulting dot-depth problem would need its own decision procedure. On larger raw alphabets, capping constant-letter runs does not bound the length of a minimal block containing all letters. The finite full-support block code used in the binary reduction is therefore a substantive hypothesis.

## A bound on data gaps cannot replace the binary run bound

There are disjoint star-free binary languages G,H with a directed Σ₄ comparison and with both letters in every word of either language. For example, take any directed nonseparable disjoint star-free pair at dot-depth 5/2, remove ε, and encode its finite alphabet injectively by blocks aⁱb with positive bounded i. The forward block calculation above makes the encoded pair Σ₄-nonseparable. The encoded languages are star-free by their first-order block decoder.

Use a third literal letter # and the stream languages

    E = #(G#)⁺,     F = #(H#)⁺.

They are star-free by the first-order test on each interval between consecutive delimiters. If x≤Σ₄y witnesses the G,H comparison, then (#x)^ω#≤Σ₄(#y)^ω# witnesses the E,F comparison. This uses the same fixed contexts, powers and closedness of the preorder. Both stream endpoints use all three letters and have unboundedly many complete payloads.

For any proposed bound B, restrict both stream languages to words whose between-delimiter gaps have length at most B. The restriction of E is then separated from the restriction of F by the Σ₂ test “has a factor #v# for some v∈G of length at most B”. This is a finite union of literal factor tests. Such a factor is always an entire token interval, and no F stream has a G payload. In particular a normalization preserving the common syntactic morphism of E and F and pulling every Σ₄ test back into Σ₄ cannot impose any uniform bound on these data gaps. The same example applies even when the normalization is required only on words containing all three letters.
