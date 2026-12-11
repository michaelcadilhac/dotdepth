# Eliminating entire recurrent components of a bare rank proof

This strengthens the [one-token theorem](sigma4-hierarchical-rank-elimination.md) for the **identical-token** rank rule. There is no bound on the number of mutually expanding tokens, the number of strata, or the number of repeated transitions between different Green classes. Group-bearing finite observers are allowed.

## Statement and scope

Consider a finite zero-offset [rank certificate](sigma4-cyclic-rank-certificates.md) with finite or ground ω-term seeds σ, endomorphism h, ordinary occurrence rules with identical matches and contextual derivations at levels 1 through 4. Permit the optional level-one full-support growth alphabet D. There are no asymmetric permanent edges. Work with any finite morphism α, synchronized with raw alphabet content. Work throughout inside the reachable image of this synchronized morphism, so each chosen Green multiplier and idempotent has a finite raw representative. The output action of token i is m(i)=lim α σ h^(n!)(i). The limit token is denoted T_i.

**Theorem.** When D is empty, there is a single substitution ρ by ground ω-terms with αρ=m, preserving every displayed comparison at every level and every token product. Each ρ(i) also has exactly the scattered subwords of T_i. Consequently this whole rank binder, with all its exposed comparisons and products, can be replaced in an acyclic proof using ground ω-terms. This is a witness theorem, not a claim that T_i itself is an ω-term.

When D is nonempty the same elimination reduces the problem to the subsystem on D. It suffices to supply a simultaneous ground assignment for that subsystem preserving its actions, ordinary comparisons and the growth rule, with each token realizing all scattered words on the common support. This includes the [branching gate](sigma4-hierarchical-rank-elimination.md#the-branching-gate-passes-the-hierarchical-check). The [source-height proof](sigma4-growth-rank-elimination.md) supplies precisely this solution for the identical-token growth subsystem.

## Normalization and proof invariants

First erase all mortal tokens, those whose sufficiently high iterates are empty, from the token expressions and h-images. An occurrence in a projected expansion comes from a surviving occurrence with a surviving identical match. Project its context proofs and the lower reversals. Because h sends mortal letters to mortal words, projection commutes with the induced expansion. Reachable D letters are immortal by growth. To keep the original evaluations when mortal descendants appear inside the images of surviving letters, **advance the seeds** before this projection, using σ h^N for a sufficiently large N as specified below. These advanced seeds are empty on mortal letters.

Choose N large enough and divisible by the eventual periods of both the finite action tuple α σ h^n and the Boolean token-incidence matrices of h^n. The latter record which token occurs in each image. Also take N beyond the mortality threshold. Use β=σ h^N on the surviving alphabet and the induced expansion g=h^N there. Then m=αβ, m g=m, and the occurrence relation of g is transitive and idempotent under composition. Every token in a recurrent strongly connected component occurs in its own g-image. For every token, all sufficiently late powers of g have exactly its one-step support. The grouped limit requires care because β g^(n!) uses the original exponent N(1+n!), which need not have residue zero in an arbitrary new observer.

**Phase convention.** Use β g^(n!−1) for the factorial limit, with n large. Its exponent in h is N n!, eventually a sufficiently large multiple of every fixed period in every finite observer. In fact the scattered-subword languages used below converge as the grouped exponent tends to infinity through *all* integers. No identity of the unshifted profinite iterates is required. Finite actions are constant at the selected observation. Ordinary powers, products and ε in the new assignment are evaluated on the raw alphabet.

Here are the syntactic properties used, also on any restricted alphabet in the induction.

* At each level a derivation A→B implies g(A)→g(B). For one h-step on the surviving alphabet choose one occurrence in the nonempty expanded left side and combine the two exterior derivations with the identical matched letter. A level-one empty-source comparison can use ε→i for every i, added as vacuous generators. A higher-level empty source forces empty target by the lower reverse and the fact that no nonempty word derives ε in this nonerasing proof. Growth is expansion-invariant. Iterate the implication.
* A derivation at level j>1 has a reverse at j−1 by the ordinary lower checks. Each occurrence of g(A) for a derivation A→B at j≥2 matches an identical occurrence in g(B), with both exterior comparisons derivable at j. At one step follow the occurrence through contextual rewrites and transitive chains, using expansion compatibility for rewrites outside it. For a grouped step trace its owner in the first expansion and use the same offset inside the matched token's remaining expansion. Expand the two exterior proofs and append the identical partial blocks. At level one the same occurrence property holds for marked tokens outside D: the full-support wildcard can rewrite only within D and D is invariant.
* Let S be a maximal component of the remaining alphabet disjoint from D, where maximal means **no other remaining component sends a letter to S**. Then B=I minus S is g-invariant. For recurrent S, a word meets S exactly when its g-image does. At level one an occurrence of S cannot be lost, by the preceding property. Hence at levels at least two the presence of S is invariant by the lower reverse. Derivations with both endpoints in B* never pass through an S-token, at any level. In particular all expanded and matched exterior derivations with endpoints over B use only the restricted rules.

One can therefore work throughout with the projected, grouped generators and their finite derivations. Even when h itself permutes components, all the restricted statements refer to the **grouped** expansion g. For a transient singleton component S={i}, g(i) is already in B*. Presence invariance need not hold there. To remove it, take as generators on B all g-images of the current generators. Their expansions and lower reversals have finite proofs on B: apply g to the old proofs, refining a marked occurrence of g²(A) by the owner match in g(A) and expanding its old exterior proofs once. Projected growth steps remain legal. Then compose the resulting assignment with g. Use the image-only system: every image of a contextual step is a contextual step on the image generators. The resulting system may need the level-one wildcard on D for more than the image pairs, which is allowed and unchanged.

The induction runs over finitely many components outside D. A maximal such component exists while any remain, because D is invariant. The restricted ground solution will be denoted θ on B. Its actions are m on B and it preserves the scattered languages of the corresponding limit tokens. For the base D these languages are precisely the full stars on the common nonempty support, by growth. For an empty base there is nothing to assign.

## Scattered languages in the induction

We use ordinary finite scattered subwords. Membership of each pattern is clopen. Product of points gives concatenation of the two downward languages, since the finitely many possible cuts of a fixed pattern suffice. A transient token has the profile of its g-image over B, by induction. At a nonbranching recurrent token i, necessarily in a singleton component, write g(i)=L i R with L,R over B. By stability of the content coordinate, all β g^q(L) have the same support as β(L), and similarly for R. The scattered language of the limit is therefore

    alph(β(L))* · Down(β(i)) · alph(β(R))* .

Indeed the expanded word has arbitrarily many consecutive full-support factors on either side of the central β(i), and never acquires a different letter in those factors. Empty contexts are allowed. In a branching recurrent component S, every g(i) contains at least two S occurrences, after increasing the grouped power if necessary. Every S-letter has the same raw support K by stability of content and mutual reachability. Thus β g^q(i) has at least 2^q successive S occurrences of full support K and uses no letter outside K. Its limit scattered language is K*. These arguments prove convergence at every sufficiently late grouped exponent, and give the original factorial profiles by the phase convention.

At level one it now suffices to realize these individual scattered languages. In fact every projected or grouped level-one comparison holds in the limiting scattered languages. One can use the ordinary rank soundness proof with the advanced seeds and g, since the growth hypothesis on D persists. Alternatively advance the original comparisons to arbitrarily large ranks, keeping the common factorial phase. A fixed finite product of tokens has exactly the product of their limiting scattered languages. Thus no additional reachability assumption on exterior letters in lower generators is needed.

## Cutting off the maximal component

For j≥2 consider a displayed A→ⱼC with one or more S occurrences. Split A into its B-gaps and its single S letters. At a common finite exponent t, each g^t(i) for i∈S has an initial and final B-part and a central block from its first to its last S-position, called its core. Include the initial and final B-parts in adjacent gaps. We will split g^t(C) into matched B-gaps and matched blocks beginning and ending with S, with derivations at level j on these pieces and identical corresponding boundary letters. All exponents are increased simultaneously when needed.

To see how cuts are retained, mark an S occurrence in a derived comparison, expand once and follow the identical match of a chosen descendant in the two sides. If a marked S-letter is further expanded, the exterior B-prefix before its first S descendant, or the exterior B-suffix after its last S descendant, is literally identical on the two sides. It can be moved to the bordering gap by multiplication. Existing interior context comparisons may be expanded by g. Thus a cut at the first or last S of an expanded marked block can always be updated to the new first or last S while maintaining the matched exterior derivations.

For a branching component, isolate one displayed source block by marking the first S in its expansion. Its matched occurrence splits off the left exterior. In the remaining right comparison expand once again and mark the last S descending from that same source block. There is one because the first expansion had at least two S occurrences. Reassemble the two matched boundary letters and the intervening comparison, shifting the B-prefix before the first and the B-suffix after the last into their matched exteriors. This gives a comparison on the core whose matching block has identical first and last letters. Repeat on the remaining suffix, carrying the previously selected marks as just explained. This is the [two-mark decomposition](sigma4-hierarchical-rank-elimination.md#a-finite-decomposition-lemma) with possibly nonempty exterior B-contexts. The gaps matched to source gaps are over B by presence invariance. One obtains the required decomposition after finitely many expansions.

In a nonbranching component use just one mark for each occurrence. Its descendants have exactly one S-letter, equal to the original i. The B-only gaps matched to the source contain no S by the same presence invariance. This case needs no internal insertions.

## Nonbranching substitution

Choose a common sufficiently large t for the finite family of cuts. Use temporary ψ(b)=θ(b) on B and

    ψ(i)= θ(L)^ω β(i) θ(R)^ω

for the sole S-letter in the nonbranching case. Its action is m(i) because m(L)^n m(i) m(R)^n=m(i) for each n by stability. Its scattered language is precisely the one established above, and adding the exterior B-contexts of g^t(i) does not change that language. Set ρ=ψ g^t. Matched single occurrences give identical factors. All intervening and exterior B-gaps have the required comparisons by θ. Products verify every higher generator. At level one use the scattered-language argument.

## Branching substitution, also for observers with groups

All m_i=m(i), i∈S, belong to one Green J-class J by mutual reachability and stability. This class is regular: a product of two or more such occurrences with intervening factors has value in J, so two J-elements have product in J by taking a prefix through the intervening factors and the next S-letter. In a finite monoid this implies regularity. For instance, if x,y,xy lie in J, stability gives x=xyu and y=vxy, whence xy=(xy)uv(xy). Choose an idempotent e in J. For each i take an inverse m_i' in J with m_i m_i' m_i=m_i and factor it as u_i e v_i. This is possible by J-equivalence. Fix finite raw representatives for u_i,v_i,e. All representatives used in m_i u_i e v_i m_i have support contained in K and the representative of e has support exactly K, since content is a coordinate and all J-equivalent elements have identical content.

Every factor i w j between two consecutive S occurrences internal to some g^q(s), s∈S, satisfies m_i m(w) m_j ∈ J. Its product lies J-above m(s) and J-below m_i. Therefore

    e v_i m_i m(w) m_j u_j e ∈ H_e.                            (1)

Indeed e v_i m_i is L-equivalent to m_i, since m_i=m_i u_i(e v_i m_i), and m_j u_j e is R-equivalent to m_j. Multiplying on the two exterior sides as in (1) preserves the J-class by those equivalences. An element of eMe in J lies in the group H_e by finite stability. The product in (1) need not be e. Every finite product of such elements has ω-power e, which is the fact used below.

For each matched core comparison at j≥3 apply its lower reverse to the matched target block and source core. Decompose this reverse at level j−1, displaying every S-letter of the matched target block. After expansion, the B-gap between consecutive displayed target cores is then compared **towards** an internal B-gap of the source core. Its two S neighbours agree exactly with the neighbours of that source gap, by the identical boundary marks. This step includes the B-prefix and B-suffix of expanded letters in the matched gap. When a whole core is itself expanded, any exterior pieces trimmed off it have identical matched B-contexts on the two sides, because the first and last boundary letters were identical. They can therefore be transferred to the exterior gap comparisons. All the other new S-gaps are internal to an expansion of a single S-letter. Increase the finitely many depths to one common t. A later expansion of a matched gap extends both sides by the same B-contexts from the identical neighbouring S-letters. It remains an internal source gap on its right side.

For j=2 no reverse matching is required. A matched target core then uses only raw letters of K after evaluation at m. In fact the paired source core contains an S-letter and is part of an S-letter expansion, so has support exactly K. Its level-two comparison implies equality of support at the limits, and the synchronized content is stable. The matched target therefore also has support K.

Form a finite list of all internal gaps i w j used above, including those inside all final g^t(s), s∈S. For each put on the list of **raw seams**

    z = v̄_i β(i) θ(w) β(j) ū_j,

where bars denote the chosen finite representatives. Its sandwich by e has action in H_e by (1). Form E₁ as the ω-power of a listing of ē and every ē z ē. Its action is e, its support K and its scattered language K*. Inductively E_l is the ω-power of a listing of F=E_(l−1) and all F z F. Its action remains e by (1) and the group calculation. The [neutral padding lemma](sigma4-pointlike-substitution.md#padding-a-verified-library-to-raise-its-common-type-by-one-level) yields

    E_l z E_l ≡_{BΣ_l} E_l

for each listed z, using the same proof as in the [one-token construction](sigma4-hierarchical-rank-elimination.md#the-common-absorbing-word). Write E=E₄ and put

    ψ(i)=β(i) ū_i E v̄_i β(i)     for i∈S,      ψ(b)=θ(b) for b∈B,
    ρ=ψ g^t.

Each action is correct by the inverse identities. Each branch token has exactly K* as its scattered language. Every internal source core under ψ agrees through BΣ₄ with the word formed from its first β(i) ū_i, a single E, and its last v̄_j β(j), by absorbing the listed seams one by one.

For each target gap i w j in a matched block put z'=v̄_i β(i) θ(w) β(j) ū_j. For an internal iterate gap the absorption already applies. Otherwise, at level j₀≥3 the reverse pass gives θ(w)≤_(j₀−1)θ(w') for a listed gap with the very same two neighbouring S-letters. By congruence and absorption this gives E z' E ≤_(j₀−1) E. At level two the same lower comparison follows from the support condition and the universal scattered language of E. The polynomial inequality at the actual idempotent E gives E≤_(j₀) E z' E. Multiply these insertions through the target block, using E²=E. The two outer factors of the shortened source core and expanded target agree exactly by the matched boundary letters. Finally use the B-gap comparisons under θ and multiply. This proves all required higher comparisons. The scattered-language argument gives level one. Induction completes the construction.

The proof replaces a binder with one simultaneous substitution. It does not solve extra equations requiring those chosen points to be their original morphic limits, or supply an ω replacement for an arbitrary asymmetric permanent matching library.
