# Eliminating the full-support growth subsystem

This completes the growth case of the [component replacement theorem](sigma4-scc-rank-elimination.md) for identical-token rank proofs. The key change is to descend on **source** components even when a level-two target has additional components. A separate lower comparison deals with each exposed target gap at higher levels. The descent builds a finite tree of comparisons before choosing the final expansions and pads.

## Result

Let a finite zero-offset [rank proof](sigma4-cyclic-rank-certificates.md) use identical-token matching, finite or ground ω-term seeds and the optional full-support growth rule on one invariant alphabet D. All its token actions at a common factorial limit and all four levels of its displayed comparisons can be realized simultaneously by one substitution of ground ω-terms. This includes group-bearing finite observers. Every named token product is the product of the newly assigned tokens. No equation identifying a port with the original morphic point, with a prescribed morphism of that point or with a separately fixed factorization is asserted. The proof concerns output comparisons and actual products. It does not make the original nonperiodic morphic points equal to ω-terms.

By the component theorem outside D it remains to solve the restricted system on D. Write K for its common nonempty raw alphabet. Each nonempty word over D has limit scattered language K*, since every letter gives arbitrarily many consecutive full-support occurrences. It suffices to realize that scattered language per token and the derived comparisons used at levels two, three and four. The growth subsystem is g-invariant and uses identical-token matching. The following proof uses the normalized expansion g, advanced seeds β and stationary actions m (including raw content) of the component theorem. On D the expansion is nonerasing and growing. We may increase the grouped power so the Boolean token-incidence matrix is idempotent. In particular every occurrence in g(A) descends from some recurrent component reached from A: take a sufficiently long incidence path realizing that occurrence, find a repeated vertex and use transitivity of the incidence relation. This also handles nonrecurrent letters that appear repeatedly between copies of a higher component.

## Finite tasks

A task is a syntactically derived comparison A→ⱼC at level j≥2. Its obligation at expansion depth r is

    ψ(g^r(A)) ≤ⱼ ψ(g^r(C)),

where the same temporary assignment ψ will be constructed for the entire finite family. We construct a finite threshold for each task. The assertion will hold at every depth between its threshold and a common upper horizon T, using the pads built for T. A task with an empty left side has empty right side, by the reverse at level j−1 and nonerasing h. It needs no expansion. For all other tasks first expand once by g. Every surviving letter is then below some reachable recurrent component, using reflexive reachability.

Order the recurrent components topologically, assigning larger indices to ancestors. Let the source height be the largest index reached from A. Select the component S of that index. It occurs in g(A). No other letter of g(A) can have a descendant in S unless it is itself in S. The letters of g(A) outside S have strictly smaller reachable height. The same statement about lower height applies to any later gap of g^r(A) containing no S. Indeed any such letter was either reached through a strictly lower recurrent component, or is below S without a path back. Were a recurrent component above S reachable from it, that would contradict maximality.

For j≥3 the reachable recurrent components of C are the same as those of A. The occurrence property at j gives one inclusion on g-images. The reverse derivation at j−1≥2 gives the other. Thus after the first expansion both sides contain only S and letters of lower reachable height, and subsequent expansions of a letter outside S there cannot produce S. At level two we do **not** restrict C in this way.

### Forward marks

Use the first and last S-mark construction of the [component proof](sigma4-scc-rank-elimination.md#cutting-off-the-maximal-component) on g(A) with the S letters displayed individually. No assertion about the absence of S from the matched right gaps is needed for this construction. More explicitly, to split off the core of a branching S letter choose the first S of its expanded block. The rank occurrence check gives a match of that token with derivable left and right exterior comparisons. On the remaining suffix expand and mark the last S of that same source block. There is a second S because every letter of a branching recurrent component expands to at least two S occurrences. The two marked tokens agree with their respective matches; the three exterior/interior parts compare by the selected derivations. In the nonbranching case use one mark. Process the remaining source blocks in order.

After each further expansion of an existing mark, take its first S descendant for a left boundary or its last S descendant for a right boundary. The trimmed exterior portions are identical on both sides. Attach them to their respective gaps by multiplying the existing comparisons. For a nonbranching mark, there is just one S descendant and both trimmed pieces agree. At j≥3 both words use only S and the lower region, so this trimming gives exactly the first and last S in the expanded marked block. At j=2 an exterior gap on the right may acquire further S occurrences or higher letters. Their presence does not interfere with a prescribed split: the chosen boundary descendants are still identical, the added exterior pieces of those specific marks still agree, and no claim is made that these boundaries exhaust S on the right.

At a finite depth d we therefore have the following pieces.

* Each source exterior or intervening gap a has no S and is compared by a derivation a→ⱼb with its matched right gap b, which may contain anything at level two. Make this a child task of smaller source height, unless it is empty.
* Each source core K₀ comes from one letter of S. Its matched target block D₀ begins and ends with the identical two boundary tokens (one in the nonbranching case), and K₀→ⱼD₀ is derived. When the component is nonbranching the two blocks are the identical single token. At level two a branching target block can be treated with just its outer tokens, regardless of its interior.

### Reverse marks for branching blocks at j≥3

Use the derived lower reverse D₀→ⱼ₋₁K₀. Display each S-occurrence in D₀ and apply the same forward marking procedure to them at level j−1. At this point the source D₀ contains only S and lower letters. Its S occurrences can be marked whether or not level j−1 forces S absence on their matched gaps. For a gap v between successive expanded target cores this yields a derivation

    v →ⱼ₋₁ w,

where w is an entire interval **inside the expanded original source core**, and the S tokens immediately flanking v and w are identical on the two sides. Make this a child task at the lower level. At j=3 it is essential to allow w itself to contain S. The proof never needs a synchronized bijection of those letters. At j=4 it is harmless to use the same convention.

The exterior of the expanded reverse comparison deserves attention. The first marked core on its left starts at the first S of the expansion of the original leftmost S token of D₀. The matching core on the right need not start at the first S of the expansion of K₀. Only the **internal** intervals w are used from the reverse pass. They lie inside the core from the first to last S on the original source side, because each has a matched S on both sides. The outer boundaries of the *forward* comparison are still carried by descending through its identical marked tokens, independently of reverse matches. The new exterior prefixes and suffixes there agree exactly. Every gap on the expanded target side not assigned a lower task this way is internal to the expansion of a single S token.

### Synchronization

Take all these finitely many child tasks. A same-level child has strictly smaller source height. Every other child has a smaller level. Thus recursion on the lexicographic pair (level, source height) terminates. Each child received its own finite comparison at a known depth d' of the parent. If its threshold is b', take the parent's threshold at least d'+b', and at least all the finite marking depths. Take T at least the maximum threshold of the roots. The finitely many marking rounds and the recursively computed thresholds depend on the token proofs only, not on ψ.

At a later depth r the comparison requested of that child is at exactly r−d'. The actual gap at the parent's final cut may also have an identical prefix and suffix on the two sides, arising from trimming the expanded equal boundary marks. Multiply the child comparison by those equal pieces. For a reverse-pass gap these extensions still lie between the corresponding neighbouring S tokens on the original source side. Any remaining newly created gaps are inside expansions of individual S tokens. This establishes the synchronization without requiring the temporary assignment to respect g as a literal equation.

## Constructing the common assignment after choosing T

Build ψ in increasing order of the component graph, using descendants first. Every action will be m, and every assigned token will have scattered language K*. All words used are ground ω-terms.

For a transient token i put ψ(i)=ψ(g(i)); its image uses only strict descendants. For a recurrent nonbranching singleton write g(i)=L i R on strict descendants. At least one exterior is nonempty since the expansion on D is growing. Put

    ψ(i)=ψ(L)^ω β(i) ψ(R)^ω.

The action is m(i) by stability and common factorial powering. Every nonempty exterior already has scattered language K*, as required.

For a branching component S use the Green connectors of the [component theorem](sigma4-scc-rank-elimination.md#branching-substitution-also-for-observers-with-groups). In detail the m_i of its members lie in one regular J-class. Choose an idempotent e in it and finite multipliers u_i,v_i with m_i u_i e v_i m_i=m_i by factoring an inverse through e. All e representatives have support K, and all chosen connectors use only K. For every gap i w k between **consecutive** S tokens in any g^q(s), s∈S, 1≤q≤T, list the raw seam

    z = v̄_i β(i) ψ(w) β(k) ū_k.

Here w consists only of strict descendants, whose ψ values have already been built. The sandwich of its action by e lies in the local group H_e by the Green calculation. Construct E=E₄ by the four-level neutral padding of the component theorem on this finite list. Thus E is an actual idempotent, αE=e, its scattered language is K*, and E z E ≡_{BΣ₄} E for every listed seam. Put

    ψ(i)=β(i) ū_i E v̄_i β(i),        i∈S.

The action is m_i and the scattered language is K*. One E per component serves the entire finite proof.

## Verifying every task

Induct on the finite task tree, asserting the obligation at all depths between each threshold and T. The forward gaps are handled by the same-level children and the identical extensions described above. The nonbranching marks require only identity. A branching source core from i to k agrees through BΣ₄ with β(i) ū_i E v̄_k β(k) by consecutive seam absorption. Its final-depth core still lies inside some g^q(s), q≤T.

At j=2 the matched target block has identical outer tokens and an arbitrary interior. Between the two pads at its boundaries every inserted raw factor uses only K. Since the scattered language of E is K*, E z E ≤₁ E for this entire interior z, including the two relevant connector tails. The polynomial inequality at E gives E≤₂E z E. No higher-level match of that interior or decomposition of the right gap is needed.

At j≥3 use the reverse-pass children. For a final target gap v flanked by i,k the corresponding child gives ψ(v)≤ⱼ₋₁ψ(w), including any common extensions. The raw expression

    E v̄_i β(i) ψ(w) β(k) ū_k E

agrees with E through BΣ₄. Indeed this is a complete segment between indicated S occurrences inside an expanded original source core, with a pad at each end. If there are further S occurrences in w, expand their ψ images. The expression splits at their pads into a chain of listed **consecutive** internal seams. Absorb each in turn. Thus E v̄_i β(i) ψ(v) β(k) ū_k E ≤ⱼ₋₁ E. A polynomial insertion gives the desired level-j comparison from E to that target piece. Gaps internal to a single expanded target letter are listed and already absorbed. Multiply the comparisons using E²=E and the common outside factors. This proves each block comparison and hence the task.

Finally take ρ=ψ g^T. It preserves all actions. It proves the displayed comparisons at levels 2–4 by the root tasks, and the level-one comparisons by the common universal scattered language of every nonempty image together with preservation of nonemptiness. This supplies the base for the component theorem outside D.

The construction can be very large. Its role is the exact elimination of this rank inference, without a uniform search cutoff. Its surviving hypotheses include identical matched tokens and a single invariant growth palette. It does not grant a reverse implication from a profinite comparison to the existence of a rank proof.

## Synchronized copies with permanent edges

An application with nontrivial permanent comparisons is also covered. Let the same bare proof and token expansion run in finitely many copies. The raw seed of token i in copy c is σ_c(i). Each copy separately satisfies the growth hypothesis on D, with a common support for all D tokens **in that copy**. For any declared directed relation c→d at level j require genuine previous comparisons σ_c(i)≤ⱼσ_d(i) for all tokens i. Products, powers and same-word transitivity may combine the within-copy output edges with these between-copy edges. These assumptions permit the two-copy construction of the [packing repair](sigma4-ranked-token-matching.md#a-scalar-gain-over-bare-identical-token-matching).

Use the finite monoid *generated by the columns* of the actual seed actions, synchronized with each copy's content. Run the same elimination on this finite observer. Every Green connector, inverse and idempotent in that monoid has a finite representative consisting of columns. In each raw copy use the corresponding product of its own seed words. The advanced seeds are themselves common products of columns. Supports used in the type proofs refer to that copy's own content coordinate, with equality in that coordinate guaranteed by the same J-equivalence and growth arguments. One proof tree, one common horizon and one choice of the column representatives therefore give replacements that are the same product-and-power expressions on the seed columns in every copy. Each within-copy comparison follows by the preceding proof in its own coordinate. A between-copy comparison on any token, and hence on any common expression, follows by multiplying and powering the prior comparisons along the common syntax.

Thus finite acyclic repetitions of such a synchronized construction with ground seeds still have simultaneous ω replacements at the finite observer. This does not cover every permanent matching system. Matching can change the chosen copy at different positions inside a single expansion, and a permanent edge need not be available uniformly across every column.
