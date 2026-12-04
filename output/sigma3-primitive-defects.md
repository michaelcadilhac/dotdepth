# A finite reduction to idempotent defect pairs

Let α:A*→M be a surjective morphism to a finite monoid. Put V=Π₂ and
W=Σ₃=Pol(V) over the original alphabet A. A W-pair is witnessed by
profinite words u≤_W v with respective M-images s,t. Similarly for
V-pairs. The finite proof works without assuming M aperiodic. Let
G⊆M² contain the diagonal and be closed under componentwise product.
No joint-rating or downward-closure hypothesis on G is needed. Write

    B(G) = {(e,a r b) outside G :
             e²=e, (e,a),(e,b) in G, and (e,r) a V-pair}.

Then every W-pair belongs to G if and only if every pair in B(G)
can be separated by a language in W. In particular any missed W-pair
forces a missed W-pair whose first coordinate is idempotent, already
among the finite set B(G).

The forward implication follows from B(G) being disjoint from G. For
the reverse implication, suppose every pair in B(G) has a separator.
For u≤_W v, prove (α(u),α(v))∈G by induction on a bounded profinite
factorization-forest depth of u with respect to α. Use the profinite
forest and polynomial-factor transfer lemmas in the independent
stable-implies-complete argument of src/main.tex (labels forest,
almeida, lem:completeness). The forest lemma follows from the finite
factorization forest theorem by compactness, retaining the first and last
child of a genuinely idempotent node. The transfer lemma applies because
W is polynomially closed. It allows even an unmarked factorization to
be transferred, with each corresponding source factor ≤_W its target
factor. Concretely, transfer u=u1 u2, or first split off u1 and
then split the remaining u' u2.

* At a leaf u is the empty word or one letter. Each of these singleton
  languages is in W and has the same singleton as its profinite closure.
  Thus v=u and the pair is diagonal.
* At a binary node use factor transfer, the induction hypothesis for
  both children, and product closure of G.
* At an idempotent node write u=u1 u' u2, where u1,u2 have strictly
  smaller depth and α(u1)=α(u')=α(u2)=α(u)=e is idempotent. Split
  v=v1 v' v2 with ui≤_W vi and u'≤_W v'. Write a=α(v1), r=α(v'),
  b=α(v2). Induction gives (e,a),(e,b) in G. The inclusion V⊆W
  gives u'≤_V v', so (e,r) is a V-pair. If (e,a r b) were outside G,
  it would lie in B(G) and admit a W-separator. But u≤_W v itself
  witnesses that pair, contradicting separation.

This uses only factor transfer and the forest lemma from the manuscript
argument for stable-implies-complete. It does not use a claim that the
paper's algorithm constructs a stable recognizing monoid. Proving that
the ordinary terminal expansion supplies separators for B(G) remains the
general open problem. For an expansion graph the diagonal is present
because all ratings contain their anchors and the first projection is
onto. Multiplication holds because expansions are submonoids.

For a guarded old subalphabet C, suppose every word of an old fiber lies
in C*. Old-fiber Σ₃ separators over C extend to A by intersecting with
C* (equivalently, use the same formula on inputs containing only letters
from C and impose alphabet avoidance). Hence it suffices to check that
all defects are between already separated old fibers. In M157 there
are exactly 24 distinct direct defect pairs, with first coordinates
26,49,66,87. All are among the 64 surplus stable-hull pairs explicitly
separated in sigma3-157-target-verification.json.
