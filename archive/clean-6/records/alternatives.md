# A single optional insertion at a powered word

I checked the definitions and proofs in clean-5/main.tex. The proposed rule works. Its only idempotence premise can also be removed by matching the finite operation to the profinite inequality. Neither version needs an input promise about the soundness of the coordinates that instructions enlarge.

## The two forms

Write E = 2^H, with setwise multiplication. For t=(l,F) in L × E and m in H use

    h ≤_V z,  t ∈ Q(h),  m ∈ S(z)
        ⇒ (l^ω,G) ∈ Φ(Q,S)(h^ω).

In the proposed form additionally require F²=F and put G=F ∪ F{m}F. In the alternative form allow arbitrary F and put

    G = F^{ω−1}(F ∪ {m})F^ω = F^ω ∪ F^{ω−1}{m}F^ω.

Here x^{ω−1} is the limit of x^{n!−1}, n≥2. Eventual periodicity proves existence in every finite monoid and hence coordinatewise. In particular x^{ω−1}x=x^ω, x^ωx^{ω−1}=x^{ω−1}. The second form specializes to the first when F is idempotent. The displayed operation offers the old choices or one new choice in the central slot of h^ω=h^{ω−1} h h^ω. Merely taking F^ω ∪ F^ω{m}F^ω for arbitrary F would be unsound. Take V all regular languages, h=z=a, and a mapped to a generator of order two. The only image above h^ω is 1.

The following proof works for both forms. Put u=h^ω, P=F^ω, p=t^ω=(l^ω,P), r=(l^ω,G). The three invariants are

    p ∈ Q(u) for Q a closed submonoid,
    P ⊆ G,  PG=GP=G,  pr=rp=r,
    (u,r) is a generator, with u²=u.

The enlarged set G need not be idempotent. No proof uses r²=r. In the general form PG=GP=G follows from the power identities. The two explicit uses of idempotent inputs are in the forest and at the empty word, where the forms agree.

One can uniformly allow an extra closed condition on h containing every idempotent word. For the group extension use h ≡_G ε, in which case z ≡_G ε follows from the inequality. The condition is imposed in the definition of the rounds used there, including all nested rounds. The ordinary hierarchy needs no condition. More generally any fixed closed set of allowed (h,z) contained in ≤_V and containing every pair with h²=h and h ≤_W z suffices for the structural results.

## 1. Soundness and the word theorem

For W=Pol(V), put v=h^{ω−1}. If h ≤_V z, then

    u=vhu ≤_V vzu,     u ≤_W u(vzu)u = vzu.

The second inequality is polynomial insertion at the idempotent u. This is a convenient general form of that lemma, with the original recovered at h idempotent. If D=D_W^S and F⊆D(h), closedness and multiplicativity give P⊆D(u) and F^{ω−1}⊆D(v) by taking the indicated powers. Therefore

    G ⊆ D(u) ∪ D(v)D(z)D(u) = D(u) ∪ D(vzu) = D(u).

Here m∈S(z)⊆D(z), and transitivity gives the last equality. For idempotent F both powers of F equal F. Products and limits preserve the bound. This proves soundness also for ordinary word rules by taking S to be the morphism graph.

Define the ordinary least family by the same singleton, product and limit axioms and the powered rule with m=μ̂(z). Intersections preserve all four axioms. Start rounds at the graph of w↦(μ(w),{μ(w)}). Their first coordinate at u is always μ̂(u) since powering the word and its image commute. Thus each simultaneous stage is precisely the family of ordinary stages with the mandatory image attached. The uniform bound below gives a stable stage, which is least by induction and has greatest member D(u) by the generator argument below. This proves the word theorem in either version without claiming equality of their intermediate families.

## 2. Simultaneous insertion

Only use it when h²=h and t²=t. For finite J of permissible middle values, multiply the inserted pairs (l,F∪F{m}F), m∈J, in any fixed order at h. The result (l,K) satisfies

    F ∪ FJF ⊆ K.

Indeed selecting F in all factors except one preserves the entire remaining factor by absorption. For J empty keep t. This is sufficient everywhere, including the case J=D(h). One must not assert equality in general. Different insertions can multiply to extra products. The new statement neither defines a star nor takes powers. In the cyclic example, inserting g into {1} gives {1,g}, whose third power is the full group. In the output example at ε one can just insert every m∈M, or use products of the two letter insertions.

## 3. Rank and recognizable approximation

Keep d(F)=|E|−|FE|. Multiplication on either side cannot decrease d. Since PG=G, GE⊆PE. Equality would make X↦GX a surjection from PE to itself, as GPE=GE. It is extensive since GX⊇PX=X for X∈PE. An extensive permutation of a finite poset fixes each element by following its cycles. Applying this to P gives G=GP=P. Thus G≠P implies d(G)>d(P)≥d(F). If G=P then r=p already lies in Q(u). If a new triple first appears in round i+1 by insertion, the old triple at h must have first appeared in round i because the same witnesses could otherwise have been used earlier. Products and limits are as in lem:bound. The bound b=|E|−1 and leastness are unchanged.

For lem:approx use the closed sets {h | t∈Q(h)} and {h | ∃z, h≤_V z, m∈S(z)}, adding any guard to the latter. The map h↦h^ω is continuous by finite coordinates, so the new generator set is compact. In the backwards refinements, a permitted insertion from t∈R_i(h) supplies a joint witness w with the same α_{i+1}-image as h. Stability of Q gives r at w^ω, which has the same α_{i+1}-image as h^ω. Hence r∈R_{i+1}(h^ω). In the diagonal R_{d(F)} construction, a strict enlargement G≠P advances a refinement. For G=P use closure of R under powers at h and limits, already available since R is a recognizable submonoid. This last case no longer simply keeps the original word. The proof of equality of the desired finite image is unchanged.

## 4. Forests and compact generators

Keep thm:parameter, including the compact generator hypothesis. The recognizer refinement for the forest still includes the closed set of idempotent words. It supplies an idempotent v_e for a common idempotent image e. Every guard above permits insertion at v_e of each m∈D(v_e), since a witness above it in W is above it in V. At two matching idempotent blocks use the pair (l,K) from §2 with

    F ∪ FD(v_e)F ⊆ K.

This pair belongs to Q(v_e), hence throughout the preimage P_e. It bounds both adjacent blocks and a product with an arbitrary intervening word in P_e. No later step needs the exact set obtained by simultaneous insertion. The length induction, closed products of preimages, and final limit argument remain unchanged.

## 5. Splitting a generated relation

At a new generator (u,r), u=h^ω, the old pair p=t^ω belongs to Q(u) and pr=rp=r. Compare any cut u=xy to u=uu. If u=xw and y=wu, split p=ab at x,w in Q and use r=a(br). If x=uw and u=wy, split p=ab at w,y and use r=(ra)b. Finite products and limits split by the existing cut argument. The identity belongs throughout. This proof needs no bound on S or Q.

## 6. Letters and the empty word

Every insertion lands at an idempotent word. Thus no generator inserted by the round lies at a letter, and the old product proof gives T(a)=T(ε){τ(a)}T(ε). For I=D_W^T(ε), one has 1∈I, I²=I. At ε insert all m∈I into {1} and multiply. The product contains I by §2 and is contained in I because each factor lies in I. The marked cut now gives D_W^T(a)=I{τ(a)}I, as before. For the fresh coordinate paired with a morphism start with singleton τ-images, apply b rounds, use §1 for its bound and §4 at the letter and ε generators for its greatest set. This proves lem:start and completes §1.

## 7. Copying an old round, preserving the projection

Let C have first projection exactly Q and greatest fresh set D(h)=D_W^T(h) for every old value at every h. Copy the old round on its designated coordinate, then stabilize the fresh coordinate as in eq:old. A copied generator from (t,K) at h projects to r at u=h^ω. Its new coordinate K^ω stays in D(u) by products and closedness. Later fresh insertions send an old value r' at x to (r')^ω at x^ω, so stay inside the old closed submonoid. They preserve the fresh bound by §1.

To obtain the opposite inclusion together with the full greatest set, consider a generator of the old round coming from (h,t) and its middle word. Copy the insertion from (t,D(h)). It gives (r,D(h)^ω) at u. Also p=t^ω∈Q(u), so (p,D(u))∈C(u). Multiply these at u. Since rp=r, the result is (r,D(u)) provided D(h)^ω D(u)=D(u). To see the latter choose n≥1 with D(h)^n=D(h)^ω. Write u=h^n w by taking a limit of h^{k!−n}. Then D(u)=D(h)^n D(w), fixed on the left by the idempotent D(h)^n. This uses multiplicativity only, without assuming equality D(h)^ω=D(u), which can fail. The original generators from Q already have their full sets. Compactness of the union of old and inserted generators follows by continuity and compact projection. Now §4 for the stabilized relation gives every old value paired with its greatest set, exactly as required.

## 8. Exact occurrences and lack of an input promise

For each t=(l,F) and m, testing F²=F only in the proposed form, ask whether there are h,z with t∈Q(h), m∈S(z), h≤_V z and the stated guard. If so adjoin r. This is the definition of the generator, located at h^ω. Conversely every inserted generator gives such witnesses. The occurrence set is exactly the submonoid generated by the old values and the adjoined r, since limits add no value in a finite monoid. No power lemma is needed. In particular the comparison uses t, before powering, and the occurrence output uses r, after powering.

The promise eq:bound on all input instructions can be dropped. It formerly justified the power lemma. Sections 5 and 6 give splitting and the letter identity for arbitrary well-typed instructions. The proof of §7 uses the bound only for the fresh coordinate and relies on no semantic condition on a copied coordinate. Keep the conditional preservation lemma of §1 for fresh coordinates and the ordinary theorem.

## 9. Recursion and the relation of common first witnesses

At level one of the trivial hierarchy, test occurrence of t and m independently. For higher levels reverse to z≤_{Σ_{i−1}}h, and use §7 for S at z, Q above it. The comparison asks whether some (m,K) occurs with t∈K. This retains the joint witness, not merely the two separate occurrences. The list transformation adds just the same copies of (i−1,prefix) to the second argument, so the safety proof and finite branching are unchanged. Run b ordinary rounds and output all subsets of each occurring second coordinate together with its actual first image. Soundness and the greatest-member result prove exactness of this downward closure.

## 10. Group bases

For the group extension impose h≡_G ε in each round. Since G⊆V_i, z≡_G ε follows. This closed condition holds at every idempotent word. Sections 1–9 apply to these guarded rounds, with the higher-level comparison modified as in lem:jump. There is no need to equate the guarded and unguarded exact relations. Both compute the same common-first-witness relation after the ordinary final downward closure.

Carry the external δ-coordinate outside the sets in every starting morphism. On insertion δ_r=δ_t^ω=δ̂(h^ω); it need not equal δ_t. The comparison δ_t≼δ_m uses the two unpowered input values, whose coordinates are the images of h,z. The external comparison coordinate δ in the paper may be trivial when C=G. It is distinct from any group morphism used to describe the guard.

Keep the transition automaton with states the value monoid. A qualifying pair adds s→sr labelled ε from every state s. All new generators lie at h^ω, hence have group image 1 under every syntactic group morphism, exactly as for the label ε. Conversely every such transition has real witnesses by the definition. The initial graph, closure under products, and limits therefore give σ(K_r)={σ̂(x) | r∈R(x)}. Group representatives need not preserve δ. By compact separation the existence of x≡_G ε with r∈R(x) is exactly nonseparability of ε from K_r in G. At level one use this twice independently, then check δ_t≼δ_m. At higher levels require it for some (m,K) with t∈K in the reversed call. The reversed inequality forces h≡_G z and the δ test supplies the forward base comparison. The construction terminates by the same list proof. Joining μ and δ at the final input and projecting back is unchanged.

The guard is unnecessary for the structural theorem. It allows the computation with only the empty-word oracle and eq:identity. One can omit it at levels i≥3 where the base inequality is redundant, and at i=2 over a Boolean base, as the reversed test alone then suffices for the unguarded rule. A uniform guard is simpler. An unguarded exact round need not be computed by the guarded test even under the old semantic promise, as follows.

### Example distinguishing exact occurrence sets

Let G=C be the Boolean algebra generated by parity of word length on {a,b}. The external δ of eq:identity is trivial. Take the monoid of partial transformations generated by a four-cycle p and a partial identity e00 on point 0. Write eij for the map defined only at i and taking i to j. Multiply from left to right, indices modulo four. The monoid consists of powers of p, all eij, and the empty map 0. Let S be the morphism graph a↦p, b↦e00. Its even words realize I={1,p²,0}∪{eij}, since an occurrence of b can be doubled without changing the map. Put F={0}∪{eii}, and let Q be the initial set-valued morphism a↦F, b↦{0}, with other coordinate trivial. All its values are idempotent. For W=Pol(G), D(ε)=I by the ε case of polynomial insertion and G⊆W. Thus D(a)=IpI contains F and D(b)=Ie00I contains 0. Multiplicativity gives the old semantic promise at every word.

The unguarded witnesses h=z=a give G'=F∪FpF, exactly zero, all loops, and all four one-step links. A guarded one-round occurrence must be a product of {1}, F, {0}, {1,x} and F∪FxF with x∈I. A product equal to G' cannot have a {0} factor and must have an F-type factor to exclude the full identity. Each other factor offers 1 or all loops. Thus a p² choice or a forbidden matrix unit would yield a forbidden link by matching the loops elsewhere. Every surviving factor offers at most one forward link. Realizing all four links requires all four to appear, as a path moving forward by one modulo four must use its starting link. The first factor offering any forward link is followed by a factor offering its successor. Choosing these two links and matching loops or full identities elsewhere yields a two-step link, a contradiction. This distinguishes exact occurrences, without claiming impossibility of every other algorithm for unguarded comparison.

## Expository choice

The proposed idempotent-set rule gives a particularly short initial statement. The unrestricted operation F^{ω−1}(F∪{m})F^ω removes the last side condition, mirrors the profinite inequality exactly, and uses powers already needed in soundness. Both avoid an iterated-insertion constructor, an idempotence claim for enlarged sets, and the separate occurrence power lemma. Both require the one extra absorption argument in copying and explicit powering of passive coordinates. The rank bound, construction of the greatest family, recursion and final output are unchanged. The alternative changes the exact one-round rule, so a text adopting it should state the chosen rule consistently.
