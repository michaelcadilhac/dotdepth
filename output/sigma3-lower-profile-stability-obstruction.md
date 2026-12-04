# A finite aperiodic input defeating every BΣ₂-only stable relational refinement

There is a 1,250-element finite aperiodic monoid M, a specified
surjective input morphism α, and a Σ₃-separable pair (e,t) such that,
for *every* finite morphism η with BΣ₂ fibers, every Π₂-stable
relational assignment on N=im(α,η) forces t into the rating of an
element above e. This rules out even target-chosen refinements of this
form as a general stable-recognizer proof. It makes no claim that the
modified expansion misses a genuine pair.

## An explicit strict Σ₃ comparison

Over the letters a,b put h=(ab)^ω and j=(ab)^ω a (ab)^ω. The word a is
a scattered subword of ab, so ab≤Π₁a and polynomial-closure soundness
gives h≤Σ₂j. Thus j≤Π₂h. Add the fresh marker #, and write

    U=(#j)^ω,       V=(#j)^ω (#h) (#j)^ω.

By multiplying j≤Π₂h with #, applying polynomial-closure soundness,
and using aperiodicity of the logical classes, U≤Σ₃V.
Over D={a,b,#}, let K say that between two consecutive occurrences of
# there is an aa-free word. Explicitly K=D* # H # D*, where H consists
of words over a,b with no factor aa. H is Π₂, so K is Σ₃. An h block
is aa-free, and a j block contains aa. Consequently U does not belong
to the profinite closure of K, while V does. This can equally be
verified on finite factorial-power approximants. U and V have the same
BΣ₂ theory, since BΣ₂ and its complements are contained in Σ₃.

## A block recognizer

The alphabet is D together with three fresh symbols [, |, ]. A block
is [w₁|w₂|w₃] with all wᵢ∈D*. Its three bits record wᵢ∈K. A complete
block induces one of the following partial transformations on five
boundary states; omitted entries are undefined.

| Bits | Name | Action |
|---|---|---|
| 100 or 010 | e | 0→0 |
| 101 | A | 1→2, 2→2 |
| 000 | C | 2→3, 3→3 |
| 011 | B | 3→4, 4→4 |
| every other triple | zero | nowhere defined |

The partial deterministic parser has boundary states and interior
states remembering the starting boundary, finished bits, and the state
of the current field's DFA for K. The opening bracket is defined only
on boundary states. Its closing bracket returns to the prescribed
boundary state only after exactly three fields. Therefore a complete
block has no surviving path from an interior state. Each of e,A,C,B
is an idempotent partial transformation of the entire parser.

Let α be its transition morphism and t=A C B. Every word of the e-fiber
is a nonempty concatenation of blocks of types 100,010: this follows
from the surviving 0→0 path. Every word of the t-fiber has block-type
pattern A⁺ C⁺ B⁺: a surviving 1→4 path forces exactly this pattern.
Conversely all words of these forms have the stated transformations.
Empty input is the full identity, different from e.

The partial DFA can be minimized while keeping the five boundary
states individually distinguished, without changing these descriptions.
The standalone verifier finds 56 states and its generated monoid has
1,250 elements, each stabilizing by its third power. The distinguished
elements in BFS order are e=160, A=322, C=65, B=325 and t=1194.

## The separator of e from t

Let P mean a complete block whose first field is in K and let Q mean
a complete block whose second field is in K. Both are Σ₃ languages:
the delimiters designate the fields and all remaining field restrictions
are alphabet tests. Take the union of the following three Σ₃ languages:
words starting with a Q block, words ending with a P block, and words
containing a P block immediately followed by a Q block. Marked products
give these expressions directly; the blocks carry their own delimiters.
On valid block strings their parsing is unique.

Each e-word has only P-only and Q-only blocks. If the word neither
starts Q nor ends P, it starts P and ends Q, and therefore has an
adjacent P,Q pair. A t-word starts with a P-only block, ends with a
Q-only block, and has a nonempty run of neither-color C blocks between
the A and B runs. It satisfies none of the alternatives. This proves
separation without an upper saturation theorem.

## Why every lower-profile stable assignment fails

Fix an arbitrary finite η as in the statement. In the following five
profinite block templates, use U and V above as literal profinite
fields:

    X=[V|U|U],    X'=[V|U|V],    Y=[U|V|U],    Y'=[U|V|V],    Z=[U|U|U].

Their respective α-images are e,A,e,B,C. All five have the same η-image
because U and V are BΣ₂-equivalent, including after passage to the larger
alphabet. Explicitly the restriction of a BΣ₂ recognizer to D still has
BΣ₂ fibers. Write p for the common idempotent η-image of the five
ω-powers. Their α-images are unchanged since the five scalar values are
idempotent. Put n=(e,p) and m=(C,p) in N.

By multiplication and powering of U≤Σ₃V,

    X^ω ≤Σ₃ (X')^ω,         Y^ω ≤Σ₃ (Y')^ω.

Let ρ be a multiplicative relational assignment on N, containing the
first projection, with Π₂ sandwich stability at every idempotent.
Use the *pointwise* conclusion of the independent stable-implies-complete
forest induction: for comparable source and target words u≤Σ₃v,
the scalar target image lies in ρ(eval_N(u)). The above two comparisons
therefore give A,B∈ρ(n). For application to the usual full N alphabet
the original alphabet is mapped letterwise into that alphabet.

Also X^ω and Z^ω have identical full BΣ₂ theory, not merely equal η:
this holds before choosing any finite profile, by substituting the
BΣ₂-equivalent U,V and then powering. In particular X^ω≤Π₂Z^ω.
Hence (n,m) is a Π₂-pair and n²=n. Stability forces

    t = A C B ∈ ρ(n) π(m) ρ(n) ⊆ ρ(n).

This contradicts exclusion of the already separated pair (e,t). The
obstruction persists if the relational assignment or η is chosen
specially for this one target, and uses genuinely witnessed
profile-specific outer comparisons, not an untyped graph upper bound.

For comparison, eight BΣ₂ profile elements *do* suffice for a stable
relational certificate on M347 (634-element synchronized image). Thus
the quantification over inputs matters. A full Σ₃ separator recognizer
always supplies a stable refinement by ordered syntactic ratings as in
sigma3-157-target-separator.md; the restriction to BΣ₂ refinements
is the hypothesis invalidated here.

    python experiments/sigma3_lower_profile_parser.py

The result is in sigma3-lower-profile-parser-verification.json. The
optional --export DIRECTORY writes the complete input and identity
projection in the projected lower-level oracle's format.
