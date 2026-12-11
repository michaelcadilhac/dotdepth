# Internal Π₂ rows compatible with a single profinite source

Let E be the exact terminal expansion, let G be its graph, and let u be an original-alphabet profinite idempotent. Put e=αu and

    U={αv:u≤_Σ₃ v},         K_E(u)={x∈E:πx=e and U⊆P_E(x)}.

The set U contains all upper images witnessed from *this* source. It is an idempotent subset of M. One inclusion UU⊆U follows by multiplying comparisons and using u²=u. Conversely transfer the factorization u=u·u to a witness v for any t∈U. The two target factors have images in U multiplying to t. The same source describes all positive finite products of elements of U.

**Finite semigroup of compatible internal rows.** K_E(u) is nonempty and multiplicatively closed. Any scalar-preserving letter section λ:A*→E supplies λ(u)∈K_E(u): substituting those E letters in each comparison yields an internal Π₂ pair with the right projected target. For x,z∈K_E(u), take t=t₁t₂ in UU=U and multiply internal Π₂ witnesses for t₁∈P_E(x) and t₂∈P_E(z). This gives t∈P_E(xz). The first coordinate of xz is e²=e. Thus every full idempotent (e,F) of this entire subsemigroup satisfies

    F U F ⊆ G(e)

by the ordinary stop rule. A product context in G(e) can also be added on either side. An idempotent n∈K_E(u) is allowed to be different from any prescribed lift of u. No particular selection of original witnesses factors through E in this argument.

For general factors uᵢ with no idempotence assumption, whenever πxᵢ=αuᵢ and U_W(uᵢ)⊆P_E(xᵢ), factor transfer and multiplication give U_W(u₁⋯uₖ)⊆P_E(x₁⋯xₖ). This comparison-based substitution does not require the macro factors to be logically rigid.

One can insist on a *single* internal Π₂ source, a stronger requirement than row membership. Let J consist of x admitting one profinite E-word h of evaluation x such that for every t∈U there is some gₜ≥_Π₂ h projecting to t, with πx=e. This J is a nonempty subsemigroup of K_E(u). A letterwise lift of u supplies one common internal h. For x,z∈J multiply their respective common witnesses and use U²=U as above. Moreover if h witnesses x then h^ω witnesses x^ω: write t as an n!-fold product in U, multiply upper witnesses and take a convergent subsequence. Thus an idempotent internal source with all t∈U is available. The missing property concerns the rate of that state.

**A failed stronger condition.** It is tempting to claim that for any two idempotents a,b∈U∩G(e) there is an x=(e,F)∈K_E(u) with a,b∈F. The actual M347/E1611 disproves this even with two images above the same profinite idempotent source.

Use the independently certified common sound rating at anchor 28 with F₀={28,151,160,225,250,263,305} and F₀²=F₀, as in sigma3-347-profile-obstruction.md. There is one source u₀ below upper witnesses of all F₀. Replace it by the profinite idempotent u=u₀^ω. For each f∈F₀ and each k, express f as a product of k! elements of F₀ (possible since F₀²=F₀). Multiply the corresponding upper witnesses and pass to a convergent subsequence. Closedness gives u≤_Σ₃ v_f with αv_f=f, so F₀⊆U for this one u. Both 151 and 305 are idempotents.

In the terminal expansion there are exactly two elements (28,F) whose rating contains both 151 and 305, at indices 444 and 495. Both internal Π₂ rows omit 305, as well as 160,225,250. Hence neither state is in K_E(u). There is no state with the requested simultaneous containment, whether idempotent or not. This says nothing against the actual ordinary algorithm: for these two outside elements in that order, the only scalars fixed on both sides are 28 and 263, which already belong to G(28). In reverse order they are 28 and 225, also already present.

The verifier experiments/verify_sigma3_rigid_package347.py reconstructs the common point from its 26-node local proof and checked input, rebuilds E1611 multiplication, independently checks the 21,443-node projected lower DAG and the 108,805,761 upper products, and checks both candidate rows. The resulting evidence is proof-search/_archive/sigma3-rigid-package347-verification.json. On all actual E1611 ratings R at an idempotent anchor, each *individual* idempotent of R can be carried in a full idempotent state whose Π₂ row contains R. This finite check quantifies over actual ratings R; it does not identify R with U for an arbitrary profinite source.

There are 892 such individual tests. Without imposing idempotence of the candidate carrier, 32 tests on ordered idempotent pairs in actual R fail. Every scalar t left- and right-fixed by one of those two endpoints already belongs to the corresponding graph row in all 32 cases, as checked by full enumeration of M347.

**A pointwise positive result on M347.** The individual-idempotent conclusion holds on this input even for the whole true upper set U of *every* profinite idempotent source u, including upper sets unavailable as actual algorithm ratings. If a,b∈U are idempotents and there is any scalar m outside G(e) with am=m=mb, some single full idempotent state in K_E(u) carries both. Here m need not be an upper image of u.

Use the existing independently proved exact M347 graph to place U in G(e). A certified finite Σ₂ cover of the e-fiber gives one lower-level listed Q with U⊆Q, since a profinite u belongs to the closure of some piece and u≤_Σ₃ v sends each v to the same closure. Start R=Q∩G(e) and repeatedly replace R by R∩RR. The whole U survives every reduction by U=UU. The verifier checks each resulting support at each idempotent anchor against every full idempotent q=(e,F) having R⊆P_E(q). For every idempotent a in the support one such F contains a. For each pair a,b, either one such F contains both, or all m with am=m=mb already belong to G(e). These 266 base supports therefore certify both pointwise assertions, using no reference Σ₃ saturation-completeness theorem. This uses the previously known exact graph and does not provide a new proof of its exactness.

**First open inference.** The profinite common-source theorem provides a,b,t∈U with at=t=tb, (e,a),(e,b) in G and t outside G if a true omission exists. Membership in U does not identify a rating of E which carries both a,b. To finish by this route, one must find a repair only for a protected excluded t, possibly with different coefficients, a different Π₂ middle or graph contexts. The M347 example eliminates the unconditional two-idempotent requirement while leaving that contextual condition open.
