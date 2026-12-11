# Binary Σ₄ separation, covering and sandwich tests with arbitrary finite monoids

The [binary run reduction](sigma4-binary-aperiodic-separation.md) extends to arbitrary finite recognizing monoids. Keep its scattered-order-monotone cap transduction T, which preserves all pure-order `Σⱼ` comparisons and contains no periodic counter. Group residues of suppressed runs are handled in the accepting macro languages. In particular every regular binary finite-word input has an effective graph-safe cutoff.

Let `α:{a,b}*→M` be finite and take N beyond the common preperiod of the two monogenic power sequences, with `N≥1`. For `x∈{a,b}` use the finite scalar sets

    V(x,i)={α(x)^i}                         for 0≤i<N,
    V(x,N)={α(x)^n : n≥N}                  for i=N.

The latter is the entire eventual cycle, computed from the multiplication table. For each of its elements g choose `k≥0` with `α(x)^(ω+k)=g`. Every profinite `x^(ω+k)` has the same full first-order theory as `x^ω`, because all finite aperiodic images have constant eventual powers.

Every cap-T image has the unique form `b^p h(w) a^q`, where `h(i,j)=aⁱbʲ` and `1≤i,j≤N`. For fixed exterior counts p,q and a scalar language `R⊆M`, use the *regular* macro language of all w such that the following set product meets R:

    V(b,p) · ∏_((i,j) in w) [V(a,i) V(b,j)] · V(a,q).

It is the exact set of skeletons of capped **finite** words with α-image in R. Indeed any long-run residue may be chosen independently, and has an actual representative of length at least N. The formula deals also with zero exterior lengths and the empty middle. Regularity follows from setwise multiplication in the finite power monoid.

## Comparisons in one cap piece

The same correspondence holds for directed profinite comparisons at each of the two levels needed for a sandwich. A raw comparison survives T and puts the capped endpoints in one exterior piece (a `BΣ₂` test). Decoding that bounded piece sends `Σ₄` to macro dot-depth 5/2, in the sense that any macro dot-depth 5/2 test has a raw `Σ₄` lift there; use the [bounded local interpretation](sigma4-binary-aperiodic-separation.md). Likewise a raw `Σ₃` comparison gives a dot-depth 3/2 comparison. Continuity and the finite-word observations put the decoded endpoints in the closures of the required regular macro languages. A single cap and decode map is used for the whole tuple.

For the converse, replay a macroletter `(i,j)` by the profinite word formed from its two runs with all capped lengths N replaced by the corresponding `x^ω`, and all short lengths left finite. Replay the two exterior runs in the same way. Call this the canonical replay. Every internal block contains both raw letters. For any raw scattered pattern of length k every macro word of length at least k has a canonical replay containing that pattern: take the successive letters in successive blocks. Thus the inverse images of raw `BΣ₁` tests are finite or cofinite, and the same marked-product pullback sends `Σ₃,Σ₄` tests to macro dot-depth 3/2, 5/2. For a profinite-letter substitution, at each specific input test choose finite representatives matching the syntactic values of the test and its finitely many relevant gap languages, just as in the [pointlike substitution lemma](_archive/sigma4-pointlike-substitution.md). Fixed profinite exterior contexts can likewise be replaced by finite representatives in the test's syntactic monoid. Hence the canonical replay of every compared tuple satisfies all the required raw comparisons.

To recover prescribed *actual* α values, decorate each long macro run by one of its possible residues g and replay it as the chosen `x^(ω+k)`. Any macro point w in the closure of the above regular language admits a decorated lift with an accepted scalar and with underlying skeleton w. Choose finite words converging to w and accepting decorations. Pass to a subsequence stabilizing the two exterior residues and the accepted scalar, and converging jointly in the finite decorated alphabet. The continuous erasure of the decorations gives w, and evaluation of the decorated substitution has the chosen scalar. This construction allows *different occurrences of the same macroletter* to carry different residues.

Each decorated replay is fully first-order equivalent to the canonical replay of its undecorated point: for any finite aperiodic recognizing morphism the decorated block images depend only on the underlying block, and the same holds at the exteriors. Consequently replacing each canonical point by an independently chosen decorated replay preserves every `Σ₃` or `Σ₄` comparison in the tuple. Decorate each shared source once, even when it participates in several arms.

## Effective conclusions

One therefore computes the exact binary `Σ₄` comparison graph by ordinary dot-depth 5/2 separation on the regular macro languages and the finitely many cap pieces. The same proof works for arbitrary finite common-source stars and hence `Σ₄` covering. For the mixed sandwich, run the three-arm token reduction with dot-depth 3/2 for the lower comparison and 5/2 for the two upper ones, as in the aperiodic case. The finite scalar products allow arbitrary accepting subsets. When an actual separator is wanted, lift the macro separator(s) by the bounded interpretation and pull back by T; the resulting raw language classifies every raw finite accepting fiber in the required direction. For a graph-safe cutoff take the finite quotient tests of one such separator per false endpoint as in the [sandwich bound](_archive/sigma4-sandwich-mixed-covering.md).

The argument also applies when the reachable finite monoid is generated by at most two elements even if the given alphabet is larger. Transfer presentations by word substitutions in both directions. The assertion includes monoids with nontrivial subgroups; it does not posit that the cap itself preserves their scalar values.
