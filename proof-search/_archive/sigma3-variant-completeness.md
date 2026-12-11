# Which expansion variants follow from the current lemmas?

Fix a finite alphabet A, a surjective morphism α:A*→M, lower class V=Π₂ and target W=Σ₃. All pair computations called as oracles below are for V on an explicit finite recognizer. Write P_W(α) for the actual directed W-pair relation. A W language separating (s,t) contains the whole s-fiber and avoids the whole t-fiber. The results below distinguish a total procedure for restricted separation, an effective test that certifies the unrestricted pair graph on a class of inputs, and a convergent approximation on every input.

## 1. The transitive closure is exactly computable on every finite recognizer

Compute a finite relation H⊆M² by starting with the entire diagonal and the pairs (e,e r e) for e²=e and (e,r) a V-pair for α. Close under componentwise multiplication. Put R=H*, the reflexive transitive closure. Both closures are finite and effective. H is the graph of the first ordinary expansion. It uses no lower oracle on a second expansion alphabet.

**Theorem.** For every finite M, without even assuming aperiodicity of M,

    H ⊆ P_W(α) ⊆ R,                 R = P_W(α)*.

The W languages recognized by α are precisely the inverse images of R-upward subsets of M.

**Proof.** Each generating sandwich has genuine W witnesses by the polynomial-closure inequality and products preserve soundness. Thus H⊆P_W(α). The relation R is multiplicatively compatible: multiplying a directed H-path by a fixed element on either side keeps every step in H because H contains the diagonal. Hence the row assignment x↦R(x) contains x and is multiplicative in the relational sense R(x)R(y)⊆R(xy). If e²=e, (e,r) is a V-pair and p,q∈R(e), then

    e R e r e R p r q.

The first step is the generating rule, and the second uses compatibility on both sides. The assignment is therefore stable on the original finite recognizer (with α as the letter evaluation), so the independent stable-implies-complete lemma gives P_W(α)⊆R. Taking transitive closures proves the equation.

For the language assertion, any W language recognized by α is upward for the actual pair relation by directed inseparability. Conversely, if F⊆M is upward for P_W(α), for each s∈F and t∉F there is a W separator of their fibers. Intersect these over t and take the union over s. This gives exactly α⁻¹(F). The empty and full sets use ∅ and A*. Upwardness for P_W(α) is equivalent to upwardness for its transitive closure. This proof uses neither ordinary-iteration completeness nor a target oracle.

**Total restricted-separation variant.** Given two disjoint regular languages recognized by α with accepting sets S,T, a W separator also recognized by α exists exactly when R(S)∩T=∅. In that case α⁻¹(R(S)) is an explicit regular W separator; an automaton is immediately available. This solves the recognizer-restricted separator task on all inputs. For unrestricted separation it is only an upper relation, since an available separator can require a finer recognizer.

## 2. Two decidable one-pass promises for the unrestricted problem

An unconditionally halting three-valued procedure computes H and R and performs either of the following finite tests.

* **Absorption test.** Check a e a=a for every idempotent e,a with (e,a)∈H.
* **Boolean row test.** Check that each row H(e), e²=e, is a union of strongly connected components of R.

If either passes, return H as the exact unrestricted W-pair relation. Outside those tests the procedure reports that these sufficient conditions did not certify the graph. The algorithm is a total pair-graph decision procedure under the corresponding decidable disjunctive promise.

For absorption, any missing true pair yields original idempotents u,L,R' and Y with source scalar e and target scalars a,t,b as in the common-source linked-middle lemma. In particular at=t=tb and (e,a),(e,b)∈H. The true middle is a V-pair, so (e,e t e)∈H. The product gives (e,a e t e b)∈H. Under the finite test its target is (a e a)t(b e b)=t. Every input whose α-fibers belong to BΣ₃ satisfies this test by applying the proved idempotent absorption equivalence to powered witnesses of every genuine idempotent pair.

For the Boolean row test, on the finite poset of strongly connected components every singleton component is the difference of its principal upset and the union of the principal upsets of its strict successors. Theorem 1 makes the lifted upsets W languages. Every component union therefore has a BΣ₃ inverse image. The proved Boolean row criterion from sigma3-first-graph-boolean-target-types.md gives completeness. More generally one may use any independently sound, reflexive, multiplicative G containing H and perform both tests on its own idempotent rows and pairs. R remains computable from H alone. Other sufficient finite tests can be added without affecting soundness.

**Exact unrestricted separation against Boolean targets.** There is an asymmetric extension which makes no logical assumption on the source. Given any regular source α⁻¹(S) and target α⁻¹(T) such that α⁻¹(T)∈BΣ₃, compute H and answer that a Σ₃ separator exists exactly when H∩(S×T)=∅. If there is a genuine pair with source in S and target in T, take actual witnesses u≤_W v. The pointwise Boolean-shadow result supplies w with the full BΣ₃ theory of v and αw∈H(αu). Since v lies in the clopen closure of α⁻¹(T), so does w. This gives an H-edge from S to T. The converse follows by soundness of H. For disjoint source and target finite sets, absence of genuine pairs gives a separator by the finite union/intersection argument in Section 1. This promise can be supplied by an explicit Boolean combination of Σ₃ target formulas without any oracle for the target pair problem.

In particular, let c send each scalar to its R strongly connected component. On every input, the upper endpoint can be reported at this finite resolution with an exact guarantee:

    { (s,c(t)) : (s,t)∈P_W(α) } = { (s,c(t)) : (s,t)∈H }.

All directed pairs ending in any singleton component are decided exactly. The component partition is the finest one definable by Boolean combinations of the W languages recognized by α, by the upset characterization. A larger finite recognizer can exhibit additional Boolean-definable targets. This result preserves the full source value, and it decides unrestricted separation against all targets meeting its stated condition.

## 3. A general refinement procedure, with its precise stopping gap

Enumerate the finite A-generated monoids with their letter evaluations, and synchronize α with the first k of them, retaining the reachable image βₖ:A*→Nₖ and the projection πₖ:Nₖ→M. On each βₖ perform Section 1 with its own V-pair oracle. Put

    Uₖ = { (πₖx,πₖy) : x Rₖ y }.

Each Uₖ is a computable upper bound for P_W(α). In fact (s,t)∉Uₖ iff a W separator recognized by βₖ exists for the two α-fibers: its source accepting set can be chosen to be the Rₖ-upward closure of all βₖ-images above s. Therefore Uₖ₊₁⊆Uₖ. If (s,t) is false, any W separator has a finite syntactic recognizer, which eventually occurs in the enumeration. Its accepting set can then be pulled back to Nₖ, so eventually (s,t)∉Uₖ. If the pair is true, it always remains. Since M² is finite, Uₖ equals the exact answer from some finite but presently unbounded k onward. Equivalently, one can enumerate only finitely generated A-presentations of aperiodic monoids for the auxiliary factors here: all W separator syntactic recognizers are aperiodic.

Intersect each Uₖ with the preceding upper set (redundant in exact arithmetic). A sound lower graph L, for example H, an ordinary expansion graph at any stage, or one obtained by a sound stronger update, permits the effective halt L=Uₖ. Whenever the halt occurs, its pair graph is exact. There are at most |M|²−|H| strict deletions from the upper graphs. Counting strict deletions does not bound how many indices between deletions can occur. The present lemmas prove eventual exactness of the upper sequence and supply no computable index recognizing unconditional eventual constancy. The facts that the ordinary scheme stops, or that one refinement does not delete anything, do not bridge that gap.

One sufficient new result would be a computable size bound b(α) such that each genuinely false pair has a W separator recognized by one of the tested finite lifts of size at most b(α) (or by an auxiliary recognizer of that bounded size). The bounded family then gives a direct total algorithm. Another sufficient result would ensure the chosen sound positive calculus covers every true pair; dovetailing it with the upper sequence then guarantees equality. The actual completeness of the ordinary calculus, the stronger local power rule, or a separately proposed nested calculus has not been used in these conclusions. The upper construction keeps the lower Π₂ oracle explicit and uses no W-pair oracle or Place saturation-completeness theorem.

**Size of the loss on M411.** The stored first graph has 1,411 edges. Breadth-first reachability in that graph gives 68,867 edges of R. The path 333→23→365 illustrates the transitive-closure theorem on a genuine missing elementary pair. The ordinary check independently recovers (333,365) and returns 1,443 graph pairs. Thus blindly returning R would introduce many unjustified pairs. The exact Boolean-component method classifies 186 singleton target components of this input. The graph data and repair check are in research-cache/211-capped-counter/cap4-411/first.pkl and ordinary-repair-verification.json. This numerical illustration is independent of the general proofs above.
