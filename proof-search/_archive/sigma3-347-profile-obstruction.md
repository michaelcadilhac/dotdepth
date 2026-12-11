# An obstruction surviving every original-alphabet BΣ₂ profile

The direct joint-base forest criterion admits an apparent strengthening.
Choose *any* finite BΣ₂ morphism η on the original alphabet and write
Pₚ=α(η⁻¹(p)). At an idempotent (e,p) the outside factors are bounded by

    C = G(e) ∩ Pₚ.

The proposed sufficient criterion requires C^n Pₚ C^n⊆G(e) for sufficiently
large n, or that each surplus pair be separately excluded. Passing to
arbitrarily fine profiles does not in general eliminate those surplus
pairs, even when G is the exact Σ₃ graph of a terminal algorithm run.

In M347 set e=151, r=225, a=250, b=151, j=305. The genuine graph G has
(e,e),(e,a),(e,j). The products satisfy

    e²=e, j²=j, a j=a, a r b=160.

But (151,160) is false, independently separated by the six-state L₀
from sigma3-347-target-separators.md.

There is one simultaneously Σ₃-sound rating

    (28,F),    F={28,151,160,225,250,263,305},   F²=F.

To check precisely what soundness is needed, generate the first expansion
from the certified 347-element base. Its idempotent at index 718 has
rating (151,{28,151,250,305}). A 26-node positive projected Σ₂
derivation proves that 263 is an available Π₂ middle at this element.
Consequently its update contains the sound subrating h with 263 added.
Writing e,a,f for the fifth, first and sixth original generator letters
here only, the product h e a f h has exactly the displayed F. The
verification reconstructs the first expansion, its multiplication,
the positive premise, this product and the separate rejecting fiber.

Now let η be an arbitrary finite morphism whose fibers are BΣ₂. By
soundness choose a common Σ₃ lower witness u and upper witnesses with
all first images in F. Power u to u^ω. For each t∈F, write t as a
product of n! members of F, possible since F²=F. Concatenate upper
witnesses and pass to a convergent subsequence. This puts u^ω below a
word of image t. In particular every t∈F belongs to Pₚ for the same
idempotent p=η(u)^ω: BΣ₂ fibers are preserved by Σ₃ comparisons.

Thus (e,p)∈im(α,η) is idempotent, r∈Pₚ, and C contains e,a,j. For
every n≥1, the product a j^(n−1)=a belongs to C^n, as does e^n=b.
It follows that 160 belongs to C^n Pₚ C^n for *every* n, while
160∉G(e). This holds for every finite choice of η, even one chosen
specifically for (151,160). A universal common original BΣ₂ type for
the scalar members is insufficient. A proof using profiles must also
track which comparisons with lower anchor e are possible in that
profile, or introduce other information. The actual pair computations
and the algorithm pass on M347.

    python experiments/verify_sigma3_profile_obstruction347.py proof-search/_archive/sigma3-347-target-base-positive.json.gz proof-search/_archive/sigma3-347-profile-obstruction-premise.json

The checked output is sigma3-347-profile-obstruction-verification.json.

## Two different profinite loops cannot absorb a common-profile middle

A possible repair would assert that whenever X,Y,Z have the same
idempotent BΣ₂ profile (in every finite BΣ₂ recognizer), one always has

    X^ω Y^ω ≤Σ₃ X^ω Z Y^ω.

This stronger logical implication is false, independently of any
algorithm execution. Indeed both pairs (151,160) and (160,151) are absent
from the verified M347 graph. Choose Σ₃ languages P,Q separating the
first pair and its reversal respectively. In the sound rating (28,F),
let u be the common lower witness, and let x,y be its upper witnesses
at 151,160. The three words have identical BΣ₂ types. On these words
P holds only on x, and Q holds only on y: u cannot satisfy P because it
lies below y, or Q because it lies below x.

Adjoin a fresh marker #. Put X=(#x)^ω, Y=(#y)^ω, Z=(#u)^ω. They have
the same idempotent image under every finite BΣ₂ morphism. Consider the
Σ₃ language

    (A∪{#})* # P # Q # (A∪{#})*,

where P,Q contain only old letters between their delimiting markers.
Membership is witnessed by consecutive complete blocks with the two
properties. The word XY belongs to its profinite closure, while XZY
does not. To verify these statements directly, approximate x,y,u by
old finite words with the same P,Q acceptance bits and take factorial
powers of their marked blocks. Every sufficiently large XY approximant
has the required adjacent blocks at the junction. None of the XZY
approximants does. Since X,Y are profinite idempotents, this refutes the
displayed inequality even under the full, rather than a bounded, common
profile assumption. The ordinary polynomial-closure inequality using one
and the same repeated source is unaffected.

## No input × BΣ₂ recognizer can recognize a separator of the target fibers

A stronger obstruction concerns the recognizing monoid itself. Fix α for
M347. For every finite original-alphabet morphism η whose fibers belong
to BΣ₂, *no* Σ₃ separator for (151,160) is recognized by the synchronized
image of (α,η). The previously exhibited six-state Σ₃ separator remains
valid. The point is precisely which recognizing refinements can realize it.

Use the powered common witness above once, independent of η. Let U=u^ω,
and let X,T be upper witnesses of images 151 and 160 respectively.
Thus α(U)=28, U≤Σ₃X, U≤Σ₃T. All three words are indistinguishable by
BΣ₂, since both a BΣ₂ language and its complement belong to Σ₃.
In particular X≤Π₂U. Polynomial-closure soundness gives

    X^(ω+1) ≤Σ₃ X^ω U X^ω.

The left image is 151, which is idempotent. The right image is 28,
the zero. For every η as specified, the joint η-image p of U,X,T is
idempotent (it is η(u)^ω), so X^ω U X^ω and U have not only the same
α-image but also the same η-image p.

Let L in Σ₃ contain the entire 151-fiber and avoid the 160-fiber.
Its profinite closure contains X^(ω+1), hence contains X^ω U X^ω.
Meanwhile U is outside that closure because U≤Σ₃T and T is outside.
Thus *every* such separator distinguishes these two words of the zero
fiber, although they have identical BΣ₂ theory. It cannot be recognized
by (α,η). Equivalently, on the zero fiber its behavior cannot agree
with an arbitrary BΣ₂ language. The two profinite words witnessing this
are independent of both L and η.

More generally the same argument applies to a powered simultaneous
rating with anchor z and idempotent rating F. If e,t∈F, e²=e, z²=z and
e z e=z while (e,t) is false, every Σ₃ separator of these fibers
distinguishes two BΣ₂-equivalent words within the z-fiber. A zero is a
sufficient special case. This excludes a straightforward syntactic
recognizer refinement. It does not by itself exclude an arbitrary
stable *relational* map on (α,η): stable-implies-complete does not
assert that the separator it provides is recognized by its base monoid.
