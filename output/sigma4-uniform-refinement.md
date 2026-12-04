# Uniform refinement near recurrent comparison sources

Fix k≥3, W=Σ_k, B=Bool(Σ_{k−1}) and an arbitrary finite observing morphism α. Call a source uniformly good here if for **every** finite morphism η with B fibers, all its true W upper actions for α×η can be realized simultaneously by a ground star at its own α×η action. In the following region the star can even be chosen FO-equivalent across the roles. Thus one may refine by a lower separator selected *after* the source region has been fixed.

## Local Green hypothesis

Fix L≥1 and a J-class J in the reachable α image. Use the clopen regular region D where all factors of lengths L through 4L have image in J. Words shorter than L are allowed. Every point of D is uniformly good, and so is every factor of such a point.

In fact every point of D has the following stronger property. For every η as above and any finite list of its W uppers there are FO-equivalent ground words with the prescribed α×η actions, one per role. Enlarge η by the tests for literal factors, prefixes, suffixes and exact words of lengths through 4L, including all their two-sided quotients. These tests and their signs are in B, so η still has B fibers. It determines D, and determines the full word whenever its length is at most 4L. Every W comparison preserves this new η exactly.

For later use, on words of length at least 4L in D the α-image lies in J, with R-class determined by the first L letters and L-class determined by the final L letters. Partition into chunks of lengths L through 2L with the first and last of length L. Every chunk and adjacent pair is in J, hence stability propagates the first R-class and last L-class. The same statements hold at profinite points by clopenness. The region is factorial.

## Descent on the lower observation

Use induction on the J-order of the reachable η image, handling strictly higher classes first. Write x for the source, y_i for its uppers, p=η(x)=η(y_i) and s_i for their α×η images, including x as role zero. Short x gives equal words. Consider a long x.

If p is not regular, cut x=l a r with a a single letter and η(l),η(r) both strictly J-above p. In a finite approximant of image p take the first letter at which the prefix enters the J-class of p. The suffix strictly after it cannot be in the class, for otherwise two adjacent factors and their product would be in the same class, forcing regularity. This follows from finite stability: for cd in the class of c,d take u,v with cdu=c and vcd=d, so cd(uv)cd=cd. The initial empty prefix is strictly higher since p is nonregular. Pass to a limit of these cuts. Transfer the cuts from x to all y_i at W by positive concatenation and compactness. Every matched part has the same η-value as its source part. Apply induction to the prefix and suffix stars and take the common literal a in the middle. Products give the conclusion.

If p is regular take a finite word v with pη(v)p=p. Every word x_i v x_j, writing x₀=x and x_i=y_i otherwise, has η-value p. Thus it belongs to D, is long, and has α-image in J. Since the x_i are long with common end windows, all α(x_i) and all α(x_i v x_j) are in one H-class. Put t=(α,η)(v). In the reachable product monoid every s_i t s_j has the same η coordinate p.

For precision, all the s_i are H-related **inside the reachable product monoid**. Right multiplication by α(v x_i) maps the common α-H-class bijectively to itself: it sends α(x_i) into that class, so Green's lemma gives the permutation. Consequently s_i(t s_i)^n=s_i for some positive n, and likewise (s_i t)^n s_i=s_i. To see the cross-role right divisibility, right multiplication by α(v x_j) also permutes this H-class and sends α(x_j) to another member. Equivalently left multiplication by α(x_i v) permutes it. Choose n such that left multiplication by α(x_i v)^n is the identity there. Then (s_i t)^n s_j=s_j, proving s_j is a right multiple of s_i. The reflected argument gives left divisibility. These identities hold on η because each sandwich returns p. Taking the same role twice also proves regularity of each s_i in the product monoid.

Finally use the [common H-class reconstruction](sigma4-morphic-address-credits.md#what-survives-after-forgetting-literal-image-equations). For a mutual inverse t' of s₀, the elements s_i t' belong to the group at s₀t'. Multiply finite representatives of all these elements to ω in fixed order with just the ith power increased to ω+1, then append a representative of s₀. The ith term has action s_i, and all terms agree on all FO tests. This completes the induction.

## Consequences

For every fixed α the union of these regions contains a neighborhood of every infinite point all of whose fixed-length factors are from one uniformly recurrent word. A J-minimal factor image of that word recurs inside every sufficiently long factor. This supplies L and J for the test. The assertion is uniform in all later finite lower refinements. It also holds globally for group observers by taking the single J-class.

Thus the closure of sources failing uniform goodness avoids these recurrent points, even though failure under some observer refinement is a union of closed bad sets and need not itself be closed. This is stronger than proving goodness separately at a single recurrent point. It does not say that the complement has a J-maximal uniformly bad source.
