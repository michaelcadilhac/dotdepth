# A direct finite-profile proof of the joint base-imprint test

Let α:A*→M be onto and G⊆M² be reflexive and multiplicative. Suppose for
each (r,B) fiber of (α,alphabet) we have a finite cover by Σ₂ languages
K with α(K) contained in a listed rating Q at (r,B). The exact or an
upper-certified lower-level imprint supplies these covers by the independent
Π₁→Σ₂ forest construction. One may require words of K to have exactly B.
Only this finite cover property of the lower-level family is needed.

For every listed (r,B,Q) and idempotent e∈Q form

    K₀ = G(e) ∩ Q,       Kⱼ₊₁ = Kⱼ ∩ KⱼKⱼ,      K∞ = intersection of the Kⱼ.

Suppose that, for every member t of K∞ r K∞ outside G(e), there is a
Σ₃ language containing the entire e-fiber of α and disjoint from the
t-fiber. Empty exceptional sets suffice. Then G contains all Σ₃ pairs.
No upper-level saturation-completeness theorem is needed.

**Finite profile.** Take a finite morphism η recognizing all the finitely
many cover languages simultaneously, with each fiber a BΣ₂ language.
For example use the synchronized product of their syntactic morphisms
and the alphabet morphism. Syntactic fibers are Boolean combinations
of two-sided word quotients of the recognized language: membership in
a fiber is fixed by the finite family of context membership bits. Word
quotients preserve Σ₂. Thus the product meets the stated requirement.
Extend α and η to profinite words by continuity. Any u≤Σ₃v has η(u)=η(v)
because each η-fiber and its complement belong to Σ₃.

Write Pₚ=α(η⁻¹(p)). For r∈Pₚ there is a finite representative of image
(r,p), whose alphabet B is already determined by p. One cover piece
K of the (r,B) fiber contains this word. K is η-recognized, so the entire
η-fiber lies in K and Pₚ⊆Q for one listed Q rooted at (r,B). For p²=p,
Pₚ is a subsemigroup of M.

**Forest.** Set β=(α,η). For u≤Σ₃v show (α(u),α(v))∈G by induction on a
height bound for ordinary bounded-height β-factorization forests of a
sequence of finite approximants converging to u. Pass to subsequences
throughout, using compactness of the finitely generated free profinite
monoid. Empty-word/letter leaves compare only with themselves. At a root
of bounded arity, pass to a common finite arity and convergent children;
transfer the resulting factorization of u to v, apply the induction
hypothesis to each child and multiply. The factor-transfer lemma applies
to a product without a designated letter because Σ₃ is polynomially
closed. Child approximants retain the smaller forest height.

For unbounded arity the root is idempotent. Fix L=2^|M|. Along a
subsequence, retain the first L and last L children, and collect the
nonempty intervening children into one factor. All 2L+1 factors have
the same β-image (e,p), with e,p idempotent. Compactness gives a
profinite factorization with those images; the 2L outer factors still
have smaller height. Transfer the factorization to v. Each target
factor has η-image p. The middle target has α-image r∈Pₚ. Every outer
target factor has α-image in C=G(e)∩Pₚ by induction. Both G(e) and Pₚ
are subsemigroups, so C is a subsemigroup.

Use the cover piece at (r,B) above, so e∈Pₚ⊆Q and C⊆K₀. By induction
C^(2^j)⊆Kⱼ: the next power is a product of two preceding powers and is
also contained in the preceding power because C is a subsemigroup.
The descending K-sequence stabilizes after at most |M| strict steps.
The two outer α-products are consequently in C^L⊆K∞. Hence
α(v)∈K∞ r K∞. An exceptional value outside G(e) is impossible because
u≤Σ₃v would witness it, contrary to its independent separator.
This proves the assertion.

If tests use an upper pair relation U, the needed hypothesis is precisely
(K∞ r K∞)∩U(e)⊆G(e). For example take U to be the intersection of Σ₂
and Π₂ pairs (these classes both lie in Σ₃), or add explicit target
separators. The proof does not claim that all terminal expansions pass
the test. All eight M347 primitive defects persist through this joint
test using the bidirectional base upper, and require a further separator.

**Refined version.** With any finite BΣ₂ profile η, one can test
C^|M| r C^|M| directly for every idempotent (e,p)∈im(α,η) and r∈Pₚ.
Here C=G(e)∩Pₚ and the powers of the subsemigroup C descend to C^|M|.
The same proof uses |M| outer children; it no longer needs the covers
or their listed Q. This can yield a smaller candidate family by preserving
the entire BΣ₂ profile on original-alphabet factors. Increasing the
profile refines Pₚ and can only strengthen the exclusions. Deciding
whether full profiles suffice for every terminal expansion remains open.
