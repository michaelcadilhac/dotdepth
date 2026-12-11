# Pulling counting tests through an automatic output

The [automatic-address verifier](sigma4-automatic-address-credits.md) can use an older output as the **actual tape** at a new stage. The following effective restriction gives a check of joint divergence. It applies at every comparison level. It gives no extraction theorem from a semantic comparison.

## One pullback

Let `y=F(w)` be an automatic output on a nonempty tape of length `n`. Use `h` digit tracks in track-major lexicographic order, with alphabet size at most `D≥2`. Finite component tags can be put on an extra track with a single active digit. Pad unused coordinates, suppress invalid addresses and allow empty emissions. A finite observer on the output can be evaluated by a finite observer on the input, including nondeterministic choices at individual output letters via a relation monoid.

On `y` take a regular language of letterwise labellings `λ`. Each emitted letter may receive an arbitrary label in a fixed finite set. For fixed predicates on these labels, let `X₁,…,Xₘ` be the corresponding position sets, with `m≥1`. Consider

    f(y) = max over legal λ of min_i |X_i|.

An empty maximum is zero. The labelling is shared by all the counts. There is an effective test of this very form on `w`, with value `g(w)`, satisfying

    g(w) ≤ f(F(w)) ≤ D^(h g(w)).

In particular the two values diverge along exactly the same sequences.

**Trie bound.** For a nonempty set of addresses, count on each root-to-leaf path the digit steps at which some other child has a leaf in that set. If the maximum is `b`, the number of leaves lies between `b+1` and `D^b`. For the lower bound take one sibling leaf per branching step and the chosen leaf. For the upper bound contract single-child nodes, leaving a tree of height at most `b` and degree at most `D`.

**Construction.** Guess one emitted address per `i`, required to carry `X_i`. On each track of that address mark any subset of its digit steps, guessing one different digit at each marked step. The corresponding sibling subtree consists of all ambient addresses agreeing at every earlier digit, using the different digit there and unrestricted thereafter. Require at least one emitted position labelled `X_i` in each requested subtree. For a fixed `i` these subtrees are disjoint intervals of the track-major order.

These requirements form a regular check on the original tape with the guesses. Scan **all** ambient addresses including suppressed ones. The first and last address of each requested interval have regular flags. Compare the full earlier tracks and the prefix of the current track, read the requested different digit at its marked column, and require all later digits to be minimal or maximal respectively. Every request has endpoints even if it contains no emitting address. The finite observer guesses a single output labelling on emitted addresses, checks its regular constraints, the distinguished leaves and the required hits. It keeps one active interval and hit bit per `i`, processing a start before the letter and an end after it. The usual finite observer elimination now removes this whole scan. In particular the labelling need not itself be produced by an automatic transducer.

For `i` count the tape columns marked on at least one of its tracks. Take the maximum over valid guesses of the minimum of these counts. Distinct requested siblings give distinct hits, proving the first inequality. Conversely fix an optimal labelling of positive value, choose for each `i` a path of maximum branching depth and mark every branching step with one populated sibling. At most `h` steps share a tape column. The trie bound gives the second inequality. When no positive labelling exists, the requirement on the distinguished leaves gives zero.

## Which checks compose

* The construction again uses existential finite labels and a minimum of ordinary cardinalities. It therefore iterates through any fixed finite chain. Intersections of joint divergence requests on the same tape use the product labelling and the minimum, retaining every shared variable. Regular output guards pull back exactly. A regular branch of value infinity can be treated by cases.
* At one pullback, fixed finite tuples of **positions in y** can also be free parameters or quantified outside such tests by infimum or supremum. Represent them by their emitting addresses on `w`. These are bounded tuples of monadic tracks, and the estimates are uniform in the parameters. Regular restrictions on their domains, empty extrema and finite minima and maxima are handled by cases. This version gives a cost-MSO test on `w`. A universal address projection need not stay in the existential fragment for a further stage.
* A full address of a role generated **from y** already consists of arbitrary digit tracks on `y`. A universal choice of such an address quantifies over output sets. The argument above does not pull back arbitrary universal set choices followed by existential choices. In particular it does not establish closure of arbitrary regular costs under automatic outputs.
* Check the upper stage's leaf, cut and switch implications on its own tape using the ordinary verifier. They can be required on all tapes satisfying a regular guard. Check the guard on the actual old output. Only the upper root divergence requests need to use the fragment above. Pull them back and intersect with all lower requests before testing unboundedness. Separate nonempty or unbounded cells would allow different tapes. See the [staged search](sigma4-staged-address-search.md) for its realization example.

## Two further scope checks

**Ordinary block substitution.** If all inner libraries already have simultaneous automatic certificates on independent tapes, substituting their words at automatic outer occurrences with whole-block comparison proofs merely gives another single-stage certificate. Concatenate the finitely many tapes with delimiters and pad each digit track outside its own segment. Order the outer address tracks before the inner ones. The same library port uses the same tape and inner word at every occurrence. Lift each component's credit by restriction to its segment. A residual interval pair has a paired tail fragment, a run of whole blocks and a paired head fragment, or lies within one paired block. Take the minimum of the active credits and maximize over valid decompositions. A cut in a whole block uses the outer answer at that block and the inner answer at the selected letter. It leaves the two outer residual runs and adds the corresponding inner fragments. A cut in a fragment uses its inner answer and retains the untouched parts. Switches reverse each constituent. Require all invoked whole-block proofs on the **same** library assignment and a common regular action cell. This argument covers a fixed finite nesting of those rules.

At level one a source fragment on support `B` can instead use a target interval containing a diverging number of disjoint factors each containing `B`. For nonempty `B` mark greedy completions by a finite accumulator resetting after all of `B` has appeared. Greedy cuts maximize the number of complete factors, by moving each cut as far left as possible. Their count has the pullback above. Match the challenged letter in a middle complete factor, leaving a diverging reserve on both sides. Empty sources have no move. This extension still flattens.

**Extraction.** A [scalar interface compression](sigma4-scalar-interface-compression.md) can certify a sandwich endpoint from fewer mixed premises. A mixed premise still asks for one representative satisfying all of its incident comparisons. Independent witnesses at the same finite action do not provide it. Verifying local credit implications also supplies no automatic presentation of an arbitrary semantically positive endpoint. A general decision procedure by dovetailing needs a proof that every inseparable pair of regular fibers has some accepted finite certificate, or another effective stopping argument. No bound on the number of stages is needed if that existence theorem is proved.

## First adversarial check

Fix a two-stage presentation with actual tape `F(w)`, a base cost `a(w)`, a next-stage root cost `c(y)` and the applicable regular guards. Suppose `min(a(w),c(F(w)))` is unbounded on the guarded base cell. Test whether there must be a regular subguard `G` on the second tape and a transferable cost `b` such that

1. for every sequence in `G`, divergence of `b` implies divergence of `c`, and
2. `min(a(w),b(F(w)))` is unbounded on the base cell restricted to `F(w)∈G`.

The two tests are effective for each proposed certificate. The first implication must hold throughout the proposed subguard, even outside the range of the first stage. A useful new case is the minimum number of marked letters over successful runs of a finite distance automaton on `y`. Its diverging value quantifies over **all** runs. The existential labelling proof above does not apply.

Three failure claims have different quantifiers.

* A rejected choice of `G,b`, or a [failed layout conversion](sigma4-one-limb-stationary-obstruction.md), excludes that choice only.
* An obstruction to the stated interface lemma requires one fixed jointly unbounded presentation for which **every** allowed `G,b` fails. An obstruction to retaining prescribed witnesses, such as the [prime-count example](sigma4-staged-address-search.md), likewise depends on the retained data.
* A scalar omission requires a genuine ordered pair in one finite observer and a proof excluding **all** accepted diagrams and presentations with those endpoint values. A scalar witness is free to replace the entire layout.
