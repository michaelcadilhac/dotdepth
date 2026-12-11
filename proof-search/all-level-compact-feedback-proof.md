# Compact products and bounded strict feedback at every finite level

**Proof proposal for independent audit.** We prove that every common-source Σⱼ[<] star on a finite observer has simultaneous ground ω-term representatives at the same actions. The proof below is self-contained modulo the usual polynomial insertion, source-cut transfer, aperiodicity, compactness of the free profinite monoid, and the finite factorization forest theorem. In particular it does not use any saturation-completeness theorem or an oracle on diagrams. An earlier [level-four argument](_archive/sigma4-compact-feedback-proof.md) used a finite basis of forbidden trees. This version does not require it.

Fix a finite alphabet and a finite morphism α recording content as well as the original observation. All points are in the free profinite monoid. Write x ≤ᵢ y for preservation of all Σᵢ tests from x to y. These are closed compatible preorders. A comparison at level i implies both directions at every strictly lower level. For i≥2, a cut x=uv transfers along x ≤ᵢ y to y=u′v′ with u ≤ᵢ u′ and v ≤ᵢ v′. Indeed multiply positive neighborhoods of u and v and use compactness of the cut relation. Unmarked concatenation is available at these levels by separating the empty right factor and using first-letter quotients and marked products. We use

    z ≤ᵢ₋₁ h   implies   h^ω ≤ᵢ h^ω z h^ω.

At level one the preorder is inclusion of scattered finite subwords. The ω-power of a word of content A contains all finite A-words as scattered subwords. FO equivalence permits changing representatives throughout a logical comparison, retaining prescribed α-actions separately.

## 1. Finite labels and compact families

We use the following recursively generated finite ordered monoids of labels. The base label is the action αx with discrete order. If L and M are label monoids and i≥2, a new label is

    (l,F),    l∈L,    F a downset of M.

At x this means that l holds at x and for every f∈F there is a y with x ≤ᵢ y and f holding at y. All the auxiliary witnesses are private to their arm. Order the labels componentwise, using inclusion on F. Multiply componentwise with downward closure of setwise product on downsets. The downset unit is the principal ideal of the unit. Empty downsets are allowed. All labels have a designated action from their leftmost base coordinate. Unrealizable formal labels do no harm. Realized labels have the same content on every arm, since i≥2. A ground realization means all designated and auxiliary words in the finite label are ground ω-terms. Label truth is closed by compact projection, respects downward order, and is preserved by products with the product label. Ground truth is preserved by products too. The label unit is true at the empty word.

**Powering.** If l holds at x then l^ω holds at x^ω, also for ground realizations. Prove this by structural induction on the label. For (l,F) it remains to realize any f∈F^ω above x^ω. There are arbitrarily long products of members of F dominating f. Take one longer than the finite monoid M. Find two equal prefix products, with intervening nonempty block of product b. Replace that block by its ω-power. Its effect after the first prefix stays unchanged, since p b=p implies p b^ω=p. Multiply the corresponding chosen upper points, powering that block and its label b by the induction hypothesis. The source is FO-equivalent to x^ω, since it is a finite power of x followed by a nonempty power raised to ω followed by another finite power. This works for every f with the same x^ω. The base action case is immediate. All powers of a supplied ground realization remain ground in this construction.

A family P on L is a compact set of pairs (x,l) where l holds at x. It is **hereditary** if for every pair and every cut x=uv there exist (u,l₁),(v,l₂) in P with l≤l₁l₂. We may include the unit pair (ε,1) throughout, and assume our families contain it. Its addition preserves heredity when the original family is hereditary. The product hull [P] is the closure of all finite products of members of P, including the empty product. It is a compact family and is multiplicatively closed. If P is hereditary then [P] is hereditary. For finite products place a binary cut in one factor by common refinement of profinite factorizations. For limits, require the two pieces in successively finer recognizable neighborhoods of the prescribed pieces. The concatenation of each such pair of neighborhoods is clopen in the profinite space, and its points have the required cuts by compactness. Hence one can approximate the requested cut by cuts of finite products, then fix the two labels along a subsequence. The same common refinement argument follows by placing two prescribed finite factorizations on common finite approximants using intersections of clopen products. Coincident cuts cause no problem.

For a compact hereditary multiplicatively closed family R on M put

    Dᵢᴿ(x) = ↓{ m : (y,m)∈R and x ≤ᵢ y }     (i≥2).

Membership of each m is closed by compact projection, and

    Dᵢᴿ(uv) = Dᵢᴿ(u) Dᵢᴿ(v).

The forward inclusion uses source-cut transfer and heredity of R. The reverse uses multiplication. No continuity of this finite-valued map is assumed. It depends only on the Boolean Σᵢ type of x. For regular L put

    γᴿ(L) = ↓{ m : (y,m)∈R and y∈cl(L) }.

This respects products by the same reasoning with cl(L₁L₂)=cl(L₁)cl(L₂). It respects finite unions. If L belongs to Σᵢ and x∈cl(L), then Dᵢᴿ(x)⊆γᴿ(L). For any fixed x there is a Σᵢ neighborhood L with γᴿ(L)=Dᵢᴿ(x). Indeed for each excluded m separate x by a finite intersection of positive tests from the compact set of y carrying a label in R dominating m. Intersect over the finite list of excluded labels.

## 2. The induction statement

Define ampleness recursively for individual pairs (x,l). A pair is 1-ample if l has some ground realization. For j≥2 it is j-ample if for every finite list of levels 2≤i≤j and compact hereditary multiplicatively closed families R of (i−1)-ample pairs, one can realize l on a single ground a and simultaneously, for every listed (i,R), realize every m∈Dᵢᴿ(x) at a ground upper of a at level i. The ground representatives need only satisfy the indicated labels. They need not belong to the compact families. Arbitrary finite lists may be empty and may use several different families at one level. A family is j-ample if each pair is. Finite products of j-ample pairs are j-ample by the exact multiplication of D and the ground product operation. Smaller indices follow by discarding levels. Every true label at a finite word gives a j-ample pair for all j. Indeed every upper comparison used here has level at least two and the finite word is isolated by a positive singleton test. Recursion through each requested label therefore uses the same finite word at every vertex.

**Product theorem A(j).** If P is a compact hereditary family of j-ample pairs, its product hull [P] is j-ample.

For j=1 each label in the closure already occurs on a finite product, since labels are discrete. Multiply its ground realizations. For the step j≥2 assume A(j−1). We prove A(j), fixing any finite list of target families R₁,…,R_q at the top level j, all (j−1)-ample, compact, hereditary and multiplicatively closed. If there are none, A(j−1) suffices. A top label is

    T=(l,F₁,…,F_q),

using independent level-j arms as in §1. This is just iterated application of the label construction at the same root. All vector products and comparisons on the F coordinates below are componentwise. We shall produce a compact multiplicatively closed hereditary (j−1)-ample family Q with this label type such that for each (x,l)∈[P] there is (H,T)∈Q with

    T ≥ (l,Dⱼᴿ¹(x),…,Dⱼᴿq(x)),       H ≡_{Boolean Σⱼ₋₁} x.      (*)

Then apply the (j−1)-ampleness of this pair to the remaining lower target families. Their D sets agree at x and H. The ground realization of T supplies the top requests. Thus (*) proves the induction step. The family Q can depend on the fixed top list.

## 3. A hierarchy of compact families of actual witnesses

Decorate each (x,l)∈P with any F_a⊆Dⱼᴿᵃ(x) that is a downset. These pairs are compact by closed membership, hereditary by multiplicativity of D and heredity of P, and (j−1)-ample by j-ampleness of P with the fixed top list and any additional lower list. Take their product hull Q₀. By A(j−1) it is (j−1)-ample. Its unit is included since the target families contain their units.

Given Q_n, introduce a fresh pair under the following conditions, choosing one index a. Require

    (H,T)∈Q_n,     H²=H,     T²=T,
    (Z,r)∈R_a,     Z ≤ⱼ₋₁ H.

The fresh pair is (H,G), where G retains every coordinate of T except

    G_a = F_a ∪ F_a (↓r) F_a.

Here G_a denotes the a-th downset coordinate, not the entire label. This is a compact set of fresh pairs, by closed comparisons and compact projection. The label G holds at H by insertion at the actual idempotent H and substitution of the existing upper arms on the two flanks. It satisfies TG=GT=G and T≤G.

**Fresh pairs are (j−1)-ample.** At j=2 choose independently a ground realization h of T and a ground realization z of r, using 1-ampleness. The content of z is contained in that of h by the original comparison. Thus z ≤₁ h^ω, and insertion at h^ω gives the desired middle. Powering retains T by idempotence. This proves the base case of this assertion.

Suppose j≥3. Fix any list of lower requests for H at levels 2 through j−1. Decorate the pairs (u,T₀) of Q_n with downsets of the true D_{j−1} sets of u for all requested target families at level j−1. This new family V is compact, hereditary and multiplicatively closed by §1. It is (j−2)-ample by the (j−1)-ampleness of Q_n, since the extra requests at levels through j−2 can be asked together with the decorations. If there are no level-(j−1) requests use V=Q_n.

Now use (j−1)-ampleness of (Z,r)∈R_a, asking at level j−1 for V. In particular request the label of H with T and **all** the chosen level-(j−1) D sets. This label is available because Z ≤ⱼ₋₁ H. Request also every remaining lower target family at its own level on Z. The corresponding D sets of Z and H agree by Boolean Σⱼ₋₂ equivalence. We obtain ground z ≤ⱼ₋₁ h with z realizing r, h realizing T and the level-(j−1) decorations. Every requested lower arm at z is also an upper arm of h at its indicated level, by reversal h ≤ᵢ z for i≤j−2 and transitivity. Thus h carries T and all desired auxiliary arms for H simultaneously.

Power h to ω. All those labels survive because T²=T and Dᵢᴿ(H)²=Dᵢᴿ(H) for each auxiliary family, using H²=H in the actual profinite monoid. Insertion of z between the h^ω flanks supplies the new top arms of G, with both outside slots replaced independently by the powered F_a arms. Their target labels multiply with r. All lower requests and all old top arms remain at this same h^ω. This proves the assertion.

To form Q_{n+1} take the product hull of Q_n and the fresh pairs. To apply A(j−1), a compact hereditary generating set is needed. Use Q_n together with all products

    Q_n · Fresh · Q_n.

This set is compact and (j−1)-ample by finite products. It is hereditary. For a cut inside the fresh H use H=HH and place the cut in one of these two factors by common refinement. The intact H receives the fresh label G. The other copy is cut using heredity of (H,T)∈Q_n. Since TG=GT=G the two sides dominate the required product, and all nonfresh factors on each side combine inside Q_n. Cuts in the exterior Q_n factors use heredity there. This proves the stated claim even if the same factorization has many possible refinements. The generating set contains the fresh pairs by using units and has the same product hull. By A(j−1) this gives compact hereditary multiplicatively closed (j−1)-ample Q_{n+1}. The families are nested.

## 4. Strict feedback pays for a coarser quotient

Use the finite monoid of the full top labels T. Let d(T) be the maximum number of strict Green J drops on a chain ending at T, and let b be its maximum. Products have d at least the depth of either factor. If T²=T and a formal label G satisfies TG=GT=G, T≤G and T≠G, then d(G)>d(T). Indeed G lies in the two-sided ideal of T. If T=uGv then |TN|≤|GN| in the finite label monoid N, while GN⊆TN by TG=G. Thus GN=TN and symmetrically NG=NT. Consequently G has both a right and a left inverse in the local monoid TNT (sandwich the respective multipliers by T). It is a unit there. Some power is then T, impossible since G²≥GT=G and all positive powers dominate G. This argument applies also to formal simultaneous enlargements with any sets of middle labels at the different coordinates. A product of separate enlargements of T dominates each one, since all the other factors dominate T and T absorbs on both sides of each enlarged factor in the sense TG=GT=G.

Fix an **arbitrary** finite morphism η₀ with Boolean Σⱼ₋₁ fibers, refining content. Construct finer morphisms η₁,…,η_b with fibers at that same Boolean level. Require the following for i<b, n≤b, each T, index a and target label r. If

    (H,T)∈Q_n,       H²=H,       (Y,r)∈R_a,
    η_{i+1}(H)=η_{i+1}(Y),

there are (H′,T)∈Q_n and (Z,r)∈R_a with

    (H′)²=H′,       η_i(H′)=η_i(H),       Z ≤ⱼ₋₁ H′.

To see this, intersect the compact idempotent H-domain with each η_i cell. When no such comparison exists from the compact r-domain, separate each member of the latter from that H-domain by a finite intersection of positive Σⱼ₋₁ tests. A finite subcover suffices. Include these tests over all failed cases in η_{i+1}, using their syntactic morphisms and retaining η_i. Fibers are Boolean at that level by closure under two-sided quotients. This is an existence argument, with all tested domains compact. The hierarchy Q_n of §3 is independent of η₀.

## 5. Covering finite products of compact atoms

Use finite factorization forests on the sequence of atoms (x,l)∈P via their finite monoid values (l,η_b(x)). The atoms need not be finite words. The combinatorial forest uses only the finite sequence of monoid values. For each bounded-height family of products of fixed image (l,p) construct a finite Σⱼ cover by regular languages L, interpreted by their clopen lifts. Each piece has a label T=(l,F₁,…,F_q) and a witness (H,T)∈Q_{d(T)} such that

    γᴿᵃ(L)⊆F_a  for all a,       η_{b−d(T)}(H)=projection of p.        (**)

At a leaf, for each actual atom x choose the simultaneous Σⱼ neighborhood with all γ sets equal to its D sets by §1 and finite intersections. Use its full decoration in Q₀. Compactness of the atoms of the given image gives a finite subcover. Binary products use exact multiplication of γ, nesting of the Q_n, and quotient projection. The empty product is covered by the unit atom.

At an unbounded-arity node the children have a common idempotent image (l,p). Select child pieces and use the bounded-block argument on their finite T labels. For clarity, a fixed Ramsey length ensures that a long sequence has a short nonempty block with idempotent product, by coloring pairs of boundaries by interval product. In the first such length of the remaining sequence choose such a block. If a later disjoint short block of that type exists choose the last one, retaining both and swallowing the middle. Otherwise retain just the first block. Keep the short prefix and continue in the suffix, which has no short block of this type left. Thus boundedly many retained pieces of bounded length suffice, apart from the swallowed intervals. Only finitely many cover expressions result.

Any retained short product has (**) by multiplication. Suppose two retained flanks have the same idempotent T. Put V=η_b⁻¹(p) for the nonempty swallowed middle, which belongs to that cell. This is a legal gap in a Σⱼ expression. The required γ ratings are bounded by

    F_a γᴿᵃ(V) F_a.

If all these sets are already contained in F_a, keep T and the first flank witness. Otherwise the simultaneous formal enlargement by adjoining these sets gives a strict J drop by §4, so i=b−d(T)≥1.

Take a first-flank witness (H,T) and replace H by H^ω. It remains in Q_{d(T)} with T, because this family is a closed submonoid and T is idempotent. It is now literally idempotent and has unchanged η_i value, the projection of the idempotent p. For each a and each r actually labeling a point Y in R_a with η_b(Y)=p, use §4 at i−1 to obtain H′,Z. Apply the corresponding actual feedback of §3. This gives a witness in Q_{d(T)+1} of the enlarged label for that r, retaining the projection of p at η_{i−1}. Multiply these finitely many witnesses over all a and r. Their exact product G dominates the simultaneous formal enlargement since it dominates every separate one, including their downsets. It still satisfies TG=GT=G and G>T. Thus d(G)≥d(T)+1, so the product witness meets (**) at G. We keep this exact label, even if the cover piece requires fewer actions. There is no projection back to a smaller rating in this induction. Ordinary products finish the bounded expression.

The uniform forest height bound therefore gives finite covers with (**) for all finite products of the atoms, by image. Given (x,l)∈[P], choose the image (l,η_b(x)) and use the finite cover of that image. Its union is clopen and contains x by approximation with fixed image. Some piece L contains x, so Dⱼᴿᵃ(x)⊆γᴿᵃ(L) for each a. The witness in (**) belongs to Q_b and agrees with x at η₀.

Repeat with arbitrary initial η₀. The compact set Q_b is unchanged. The conditions that T dominate the required label and that H agree with x on any given finite list of Boolean Σⱼ₋₁ tests are closed and jointly satisfiable, by refining η₀. Compactness yields (*) in Q=Q_b. This completes A(j).

## 6. Application to arbitrary common-source stars

The finite family of literal letters and ε labeled by their exact α-actions is compact and hereditary and is j-ample for every j by finite isolation at all levels used in the labels and requests. Its closed product hull is the family of all (x,αx). By A(j) this family is j-ample for every finite j. Given any x and any list of y with x ≤ⱼ y, j≥2, take as the single level-j target family that same full family, which is (j−1)-ample. One ground source of action αx thereby has ground uppers for all the requested actions. At level one one can even use finite witnesses. In each finite approximant of x of the correct action, delete intervals between equal prefix actions until fewer than |im α| letters remain. This gives a scattered subword of the same action. Fix one such short word w along a subsequence. Its scattered occurrence transfers from x to every y by positive level-one tests. Choose a finite representative of each y-action containing w as a scattered subword, by clopenness. The resulting finite star has all prescribed actions.

In fact throughout the proof one may interpret ground realization as requiring a **finite derivation** of every requested comparison. Finite isolation uses only reflexivity. Downward projection of labels drops arms. The product and powering arguments use multiplication, ω-power and the elementary FO shift x^a (x^b)^ω x^c ≡FO x^ω for b>0 and a,c≥0. The fresh step uses only those operations, the polynomial insertion rule, weakening and lower reversal, and transitivity at the same named word. Its level-two base uses scattered inclusion into a full-content power. None of the compactness steps asserts the ground realization of a limit from convergence of proofs. Each uses a finite label already supplied by the induction hypotheses. These elementary operations are included in [the ground comparison calculus](_archive/sigma4-equation-register-compilation.md). No independent completeness theorem for comparisons of prescribed ground terms is needed here.

Consequently simultaneous finite proof enumeration dovetailed with enumeration of separating formulas or finite covers terminates on every finite input. In particular the staged verifier containing the ground rules is complete on directed scalar endpoints. No claim is made about retaining an arbitrary prescribed layout or literal equations between endpoints.
