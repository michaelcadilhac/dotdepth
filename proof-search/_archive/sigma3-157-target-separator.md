# A direct separator for fibers 87 and 91

Let the alphabet be A={a,b,c,d} and put B={a,c,d}.
Write K=(a+b+d a* c)*. This is a Π₂ language. Its complement consists
of words starting their sequence of layer switches with c, ending it
with d, repeating a switch without an intervening opposite switch, or
having a b after a d before the next switch. Each condition is a finite
union of Σ₂ alphabet monomials. The language

    L = K ∪ K d a* b ( B* ∪ a A* ∪ B* d a A* )

is a Σ₃ language, by distributivity and marked polynomial closure.
Over the four generators of M157, the word fibers at 87 and 91 give
partial transformations defined respectively on {5,6} with value 6,
and on {9} with value 9.

Every word in either fiber has alternating legal layer switches, starting
and ending in the upper layer. With no lower-layer b it belongs to K
and the path from state 6 stays alive. Otherwise K d a* b cuts precisely
at the first lower-layer b. Until that b the path from state 6 has local
coordinate 1 in the current layer. It then moves to local coordinate 0.
If another b precedes the next lower-layer a, this path dies. Every
word of image 87 therefore satisfies the displayed suffix condition.
Indeed, before a further b, the first lower-layer a either occurs as
the first suffix letter or follows a d immediately (upper-layer a
does not qualify).

On a word of image 91 the path from 9 remains alive, among local
coordinates 2,3,4. The first lower-layer b moves it from 4 to 2.
Before any further b, a lower-layer a kills this path, since upper a
and legal switches preserve its local coordinate. If there is no further
b and this path survives, the path from 6 survives as well. These facts
exclude all three suffix alternatives for image 91. This proof uses no
separation-completeness or saturation theorem.

## Finite check

The rows below give a complete DFA for L in a,b,c,d order, with
initial state 0 and accepting states 0,2,3,4,5.

    0  0 0 6 1
    1  1 2 0 6
    2  5 6 3 4
    3  3 6 3 4
    4  5 6 3 4
    5  5 5 5 5
    6  6 6 6 6

BFS of (M157 transformation, DFA state), directly from the four
ten-state partial maps in the handoff, reaches 175 states. The exact
DFA states at image 87 are {0,5}, and those at 91 are {6}. The DFA
transition monoid has 71 maps, and its synchronized product with the
input transition monoid has 434 elements.

## A general target-specific stable refinement

Suppose L in Pol(V) separates the s-fiber from the t-fiber of an input
morphism α. Write η for the syntactic morphism of L into the finite ordered
monoid Q, with upward accepting set, and N for the image of (α,η).
If an expansion or another fixed recognizing presentation β over the same
alphabet is to be retained, use the image of (β,α,η) instead. Denote the
projections of N to M and Q by π and ν. Give each z in N the rating

    R(z) = { π(z') : z' in N and ν(z) ≤ ν(z') }.

These ratings include π(z), multiply submultiplicatively in the sense
R(z)R(w) ⊆ R(zw), and exclude t from every rating with anchor s.
For a V-pair (x,y) in N with x idempotent, evaluate witnesses in Q.
The polynomial-closure inequality gives ν(x) ≤ ν(x)ν(y)ν(x).
The inequality holds in syntactic order because all two-sided quotients
of L belong to Pol(V). Order compatibility now gives

    R(x) π(y) R(x) ⊆ R(x).

Indeed, choose upper elements z',w' for the two outside members,
and use z' y w' as the witness in N for their sandwich. This proves
stability for each idempotent and needs neither joint ratings of the
algorithm nor a saturation theorem.

For a fixed expansion E and π:E→M, a separator over A can also be used
on the full E alphabet: choose for each E letter any original word
representing its first projection, use this substitution to pull L back,
and take the synchronized image of E-evaluation and its ordered syntactic
recognizer. Fiber correctness depends only on the first projection.
Thus the refinement exists even on the full fixed alphabet. Obtaining
its finite ordered factor from ordinary stopping *without already having
a separator* remains the unproved direction for the general algorithm.

## The complete 549-pair graph for M157

Compute R on M itself, initializing R(x)={x} and enforcing product closure
and the idempotent stability rule above. The resulting 613-pair relation
is an upper bound on the Σ₃ pairs by the independent forest induction in
the manuscript (lemma labelled lem:completeness). The first expansion
graph contains 549 pairs, all sound by the simultaneous-witness proof.
For each one of the remaining 64 pairs (s,t), the verification file gives
a context (a,b) in M² such that all words of image asb belong to L and
all of image atb lie outside L. Choosing representatives of a and b, the
two-sided quotient of L by those words is a Σ₃ separator of s from t.
Thus every Σ₃ pair is in the first expansion graph.

The lower-level proof certificate stores only Σ₂ positive derivations.
Its maximal roots also serve as an upper certificate. Here are the details
that make the finite cover proof usable with exact alphabet rather than
all subsets of the current alphabet. Consider the downward closure of
its triples (s,B,F). The checks enforce multiplication, the trivial
singleton points, and the inclusion of (e,B,F α(exactly B) F) at each
idempotent triple (e,B,F). Checking the power of every maximal rating
suffices for hidden idempotents because F²=F and F⊆G imply F⊆G^ω.
In the forest proof of section 4.2 of the side handoff, intersect every
child cover with the language of words with alphabet exactly B. This
language is BΣ₁. The swallowed sequence of whole children has exactly
alphabet B when nonempty. For adjacent retained end blocks, use no
middle at all and take their product. A nonempty middle therefore uses
α(exactly B), and both cases have covered rating. This proves the
upper certificate directly. Orientation is reversed to obtain Π₂ rows.
The positive base derivations and the upper checks together certify
2,061 base pairs.

The verifier uses the four partial transformations above and the
compressed positive base derivation as its only input data:

    python experiments/verify_sigma3_target_separator157.py proof-search/_archive/sigma3-157-target-base-positive.json.gz

It reconstructs M, checks 617 positive derivation nodes, 118,336 upper
products and 70 upper powers, then reconstructs the first expansion and
the stable upper relation. The complete checked output with all 64
contexts is in sigma3-157-target-verification.json. This proof makes
no assumption about the Σ₃ reference saturation or its completeness.
