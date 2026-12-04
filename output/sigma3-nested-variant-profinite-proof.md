# A terminating nested variant for Π₂ to Σ₃

**Status, 1 December 2026.** A self-contained proof proposal for the general finite procedure below. Separate adversarial review is requested. The ordinary expansion is only its initialization. The additional table and its two interacting rules are substantive changes. Their shape is the specialized nested construction appearing in Thomas Place's work and in the repository's reference implementation. The completeness proof below uses original profinite infixes and genuine upper image sets. It does not invoke a saturation-completeness theorem. Section 8 of Place's paper informed the choice to restrict an auxiliary map and to induct first on idempotent depth. [Place, LMCS 2018](https://lmcs.episciences.org/4978/pdf)

## 1. Finite states and exact procedure

Set W=Σ₃, C=Σ₂ and V=Π₂. Synchronize the given α:A*→M with alphabet content, and let β:A*→N be the reachable image. Each n∈N has a well-defined content B⊆A. Write N_B for the states of content B. The ultimate projection N→M forgets content. All profinite words in this proof are over the original finite alphabet A.

The first table S stores items (s,F) with s∈N_B and F⊆N_B. Subsets may be empty or omit their anchor. The order fixes s and orders F by inclusion. Item multiplication is (s,F)(t,G)=(st,FG), with ordinary setwise product. A family X of items is always downward closed for this order. Write XY for the downward closure of the pairwise products. This multiplication of families is associative. In particular any product of subitems is dominated by the product of their parent items.

The second table U stores (r,X) with r∈N_B and X a downward-closed family of items of content B. Outer downset means passing from X to any downward-closed subfamily. Products in U use (r,X)(r',Y)=(rr',XY). Throughout write S_B for all currently admitted S-items of content B.

Initialize S with all diagonal singletons. To include the given expansion explicitly, run its first ordinary full-idempotent step on β, using the directed **Π₂-pair oracle** for the finite presentation β, and seed S with every resulting joint rating and its subsets. This is a sound optional strengthening of the diagonal initialization. The two-table algorithm still works with diagonal seeds alone, in which case its auxiliary table implements the needed lower-level information internally. Initialize U with (s,↓{(s,{s})}) for each s∈N.

Repeatedly close both tables under their respective downsets and products and apply these two rules until neither table changes.

1. If (r,X)∈U, r²=r and X²=X, add (r, X S_B X) to U, with B the content of r.
2. If (r,X)∈U and (e,F)∈X with e²=e and F²=F, add (e,F∪F{r}F) to S.

Return every (s,t) with t∈F for some (s,F)∈S, projecting both endpoints from N to M. The finite bound on possible S-items is K=n2ⁿ for n=|N|. The number of possible U-items is at most n2ᴷ. All products, downsets and tests are effective. Earlier U applications remain valid if S grows, because the larger conclusion dominates the earlier one. A fair finite least-fixed-point computation therefore terminates. There is no upper-level oracle.

## 2. Soundness

For an original profinite word u put

    D(u)={β(v):u≤_W v},                   δ(u)=(β(u),D(u)).

Unmarked W factor transfer and multiplication give the exact equality D(uv)=D(u)D(v). The inclusion from right to left follows by multiplying witnesses. If uv≤_W z, factor transfer provides z=z₁z₂ with u≤_W z₁ and v≤_W z₂, proving the converse. The map δ is an abstract monoid morphism on profinite words. Its continuity is neither assumed nor required. Every finite word w has D(w)={β(w)}, since its singleton belongs to W. Comparable W words have identical content.

The meaning of an S-item (s,F) is existence of a single u with βu=s and F⊆D(u). The meaning of a U-item (r,X) is existence of one z with βz=r such that, for each (s,F)∈X, some u satisfies z≤_C u, βu=s and F⊆D(u). Different items of X may use different u. Initializations follow from finite words and the known ordinary simultaneous soundness lemma. Downsets and products preserve both meanings by monotonicity and multiplication of comparisons.

For the second rule take z and u witnessing its premises. From z≤_C u we have u≤_V z by complement duality. The image of the profinite idempotent power u^ω under β is e. Since F²=F, every f∈F is a product of k! elements of F for every k≥1. Multiplying their upper witnesses and taking convergent subsequences proves F⊆D(u^ω). Aperiodicity of W and the polynomial-closure inequality give

    u^ω ≡_W u^(ω+1) ≤_W u^ω z u^ω.

Choose any W-upper witnesses of u^ω with images in F in the two outside slots. This shows F{r}F⊆D(u^ω), with the same source as for F. This proves the S conclusion.

For the first rule let z witness (r,X). For each (s,F)∈X, the equation X^k=X for k≥1 permits factoring a dominating item as a product of k items from X. Multiply the corresponding C-upper witnesses of z to obtain a C-upper witness of z^k of scalar s and with W-upper images containing F. For k running through factorials take a convergent subsequence of these witnesses and, simultaneously, one W-upper witness for each f∈F. The relations are closed, so z^ω has a C-upper u of scalar s with F⊆D(u). This holds for every item of X, with z^ω fixed. Also β(z^ω)=r.

For a middle (m,H)∈S_B choose its genuine witness v. Both z and v have content B. The power z^ω contains every finite B-word as a scattered subword: choose successive letters in successive copies of z. The scattered-subword characterization of Π₁ therefore gives z^ω≤_Π₁ v. The basic polynomial inequality at level C=Pol(Π₁) gives

    z^ω ≤_C z^ω v z^ω.

For given left and right items of X, replace the outside occurrences by their just-proved C-upper witnesses. The resulting word is a C-upper witness for z^ω and D-multiplicativity supplies all products of their outer ratings with H. This proves the U conclusion for every item of X S_B X, including its downclosure. Thus no table entry can introduce a false W pair.

## 3. Good profinite words and an auxiliary finite-valued map

Fix the terminal finite S,U. Call u good if δ(v)∈S for every profinite infix v of u, including u itself. An infix here means an actual factorization u=xvy in the free profinite monoid. Every finite word is good. Good words are closed under taking infixes and under multiplication. Indeed, an infix of u₁u₂ occurs in u₁, in u₂, or is a suffix of u₁ times a prefix of u₂. In the last case multiply the corresponding S-items by D-multiplicativity.

For clarity, that trichotomy holds for profinite infixes. For an equality u₁u₂=xvy choose successively finer recognizable neighborhoods of the five factors. The products of the two left neighborhoods and the three right neighborhoods are regular languages whose clopen closures contain the common product. Their intersection contains a finite word admitting both cuts. Pass to a subsequence with the same relative order of the cuts. Extract limits of all induced pieces. They exhibit one of the three stated positions, since the finite neighborhoods are cofinal. Equal boundaries cause no change.

For a regular language K define

    γ(K)=↓{δ(u):u good and u∈cl(K)}.

This is a finite family of S-items. It can be empty, and we never compute it. It is monotone, respects finite unions and satisfies γ(KL)=γ(K)γ(L) for regular K,L. Indeed cl(KL)=cl(K)cl(L) by compactness, continuity and density. A good point in the product factors into two good points in the indicated closures, and conversely products of good points are good. The rule for D then proves equality with the downward-closed product. For the language C_B of words of exact content B we have γ(C_B)⊆S_B.

## 4. A lower-level finite profile valid for all good points

There exists a finite morphism η on A*, with BΣ₂ fibers and determining content, such that for every fiber V_p=η⁻¹(p) and every r∈β(V_p),

    (r,γ(V_p))∈U.                                      (1)

We include the construction to avoid an oracle for a noncomputable semantic map. A bounded-height β-factorization forest gives, for every r, a finite Σ₂-cover of β⁻¹(r) by languages K satisfying (r,γ(K))∈U. For a finite word leaf take its singleton. At binary nodes use products of cover pieces. At an idempotent node all children have the same β-image r²=r and content B. By induction the children have a finite cover by pieces with types X_i=γ(K_i) and (r,X_i)∈U. Restrict pieces to C_B when necessary, taking subfamilies by monotonicity.

The following finite combinatorial construction handles unbounded arity and will be used twice. For any finite semigroup of block types, there is L such that every sequence of length L contains a nonempty idempotent subblock of length at most L. This follows by the finite Ramsey theorem applied to interval products. Choose a first such short block in the remaining sequence, leaving a prefix of length at most L. If there is a later disjoint short block of that same idempotent type, take the last one and swallow the intervening factors. If there is none, retain just the first block. The suffix now contains no short block of that type. Repeat at most as many times as there are types, leaving a final suffix of length less than L. This gives boundedly many pieces, with all retained blocks and intervening short prefixes of bounded length. In the swallowing case the two flanks have the same idempotent type. Empty middles are handled by ordinary multiplication. Consequently only finitely many expressions are needed for a cover.

Apply this construction to products of the X_i. Short retained products are in U at anchor r. For a swallowed nonempty middle the finite word between the retained flanks belongs to C_B. Replace the middle by C_B in the cover expression. If the matching flank type is X²=X, the whole expression has γ-value X γ(C_B) X⊆X S_B X, admitted at r by the first rule. Product closure handles bounded concatenations of such expressions. C_B belongs to BΣ₁⊆Σ₂, and Σ₂ is closed under finite unions, intersections and unmarked concatenation. This proves the claimed finite covers. The selections may depend on the semantic γ-values in this existence proof. No selection is an algorithmic step.

Let η simultaneously recognize all these finitely many cover pieces and content by their syntactic morphisms. Its fibers are BΣ₂, since syntactic classes of a Σ₂ language are Boolean combinations of finitely many two-sided quotients. If a fiber V_p meets β⁻¹(r), the corresponding representative belongs to an r-cover piece K, hence the whole V_p is contained in K. Monotonicity of γ and U-downward closure give (1).

## 5. Upper completeness by a second finite forest

Fix θ=(β,η). For a finite θ-factorization forest write h for its ordinary height and d for the maximum number of idempotent-arity nodes on a root-to-leaf path. Binary nodes count only toward h. The sets of words admitting a forest of bounds (h,d), with any prescribed root image, are regular: for fixed bounds their inductive description uses finite unions and products and homogeneous sequences of at least three children. The empty word may be handled separately as a leaf.

We prove that every u in the closure of any such bounded language has δ(u)∈S, by induction first on d and then on h. A useful trimming observation is that every nonempty infix of a finite word with bounds (h,d) has bounds (3h,d), using the leaf-height-zero convention. At an intersected homogeneous root, attach the truncated end children around the consecutive whole interior children. The whole children are combined with one homogeneous root if there are at least three, and using a binary root or a single child otherwise. At most two extra binary nodes attach the ends. A path through an end gains no new idempotent depth; a path through the interior gains at most the original contribution. A binary root is trimmed by preserving its binary structure. This proves the stated bounds recursively. For a profinite u in the closure of a bounded language and u=xvy, approximate x,v,y by finite words. Their product eventually lies in the same bounded language by regularity, so v is in the closure of the corresponding trimmed bounds, allowing all root images. Therefore, under induction on d, **every** point of an arbitrarily high but bounded lower-idempotent-depth language is good.

The leaf case uses finite singleton words. A binary root is handled by the induction hypothesis on h, compactness of the product factorization, and multiplicativity of δ. For an idempotent root fix its image (e,p)=(e,p)². Every child lies in the same regular language J of θ-image (e,p), with bounds (h−1,d−1). Every point u∈cl(J) is good by the preceding infix observation.

For each u∈cl(J) there is a W-neighborhood K_u with β(K_u)=D(u). Indeed, for each scalar outside D(u), compactness of its profinite fiber gives finitely many W-neighborhoods of u whose intersection excludes that fiber. Intersect them for all excluded scalars. Each scalar in D(u) occurs in the resulting language, since its upper witness belongs to its clopen closure. Intersect with V_p if desired: this preserves the equality since V_p is in BΣ₂ and all W-upper witnesses retain the profile p. Compactness of cl(J) gives finitely many of these neighborhoods K_i covering J. Retain one corresponding good point u_i∈cl(J) per neighborhood, so

    βu_i=e,       ηu_i=p,       β(K_i)=D(u_i)=F_i.

For any nonempty block of such child pieces its rating F=F_i₁⋯F_iₖ has an actual good witness u=u_i₁⋯u_iₖ in cl(V_p) with βu=e and D(u)=F. This uses p²=p, e²=e and closure of good points under product. Consequently (e,F)∈γ(V_p), and also (e,F)∈S.

If F²=F, (1) and the second rule give (e,F∪F{r}F)∈S for every r∈β(V_p). Multiplying these finitely many S-items produces a rating containing F∪F β(V_p) F: pad any one chosen sandwich with the other copies of F and use F²=F. Downward closure gives

    (e, F∪F β(V_p) F)∈S.                              (2)

Apply the bounded-block construction of Section 4 to a sequence of child types F_i. Keep the short pieces. For two matching idempotent flanks with a nonempty homogeneous middle, replace that middle by V_p. It contains every such actual middle since p is idempotent. Equation (2) admits the β-image of this expression at anchor e. Ordinary products admit the β-images of all concatenations produced by the construction. All resulting languages belong to W since the K_i are in W, V_p is in BΣ₂ and W is closed under concatenation. We have constructed a finite W-cover of the idempotent-root language with (e,β(K))∈S for every piece K.

For u in the clopen closure of the idempotent-root language, some cover piece contains u in its closure. Every W-upper witness of u stays in that piece's closure, so D(u)⊆β(K). Downward closure gives δ(u)∈S, finishing the induction. Finite unions over root types justify selecting a binary or idempotent root for any given limit point.

Simon's theorem supplies a uniform height bound for θ on all finite words. Thus δ(u)∈S for every profinite u. In particular every genuine W pair of N is output. Soundness from Section 2 gives the reverse inclusion, and projecting both coordinates gives the exact answer for α. The same proof gives completeness of the full joint ratings. No oracle for δ, the good words, γ, η or the cover pieces is used by the finite algorithm.

## Relation to the ordinary question

The ordinary full-idempotent procedure can compute the initial sound S family, and trusted later ordinary rounds may be used as additional seeds without changing the proof. A U-state remembers a family of entire S-items over one common lower Σ₂ source. In the ordinary scheme a lower pair on the current rated alphabet supplies a middle scalar instead. The completeness argument above requires both the auxiliary family product and the feedback operation X S_B X. An implication simulating these two operations using ordinary steps has not been proved. A proof for this variant would therefore resolve the request about a changed algorithm while leaving the original completeness problem open.
