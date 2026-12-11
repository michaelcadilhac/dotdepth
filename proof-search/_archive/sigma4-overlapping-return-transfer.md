# Stationary ω replacement by overlapping returns

This handles arbitrary **noninjective** changes of token variants inside a recurrent component. It does not require return paths for permanent edges or common Green connectors on the compared tokens. The structural assumption is that **each token returns at both ends** of its grouped expansion. Interior positions, including positions switching irreversibly to a different component, are unrestricted.

## Theorem

Consider the [ranked rule](sigma4-ranked-token-matching.md) in zero-offset form, with arbitrary verified permanent edges, ground ω-term seeds and any of its permitted growth tests. Suppose that after a common positive grouping and advancing seeds for the finite observer, the nonerasing expansion g satisfies

    g(i) = i Z_i i     or     g(i)=i

for every token i. No assumption is made on Z_i. All comparisons and exact products on the limit tokens admit one simultaneous replacement by ground ω-terms with the same observer actions. The observer may have groups.

Take a further common grouping so the token-incidence relation is idempotent, recording eventual reachability, and the action vector is stationary at the required factorial residue. Call the advanced ground seeds β and their actions m. This uses the [common grouping convention](sigma4-scc-rank-elimination.md#normalization-and-proof-invariants). The first and last occurrences of every token are retained at all positive groupings. The ordinary occurrence proofs transport by following owners, and permanent matches expand pointwise.

Start with P⁰=β. For a fixed token keep its value. Otherwise iterate synchronously

    Pⁿ⁺¹(i) = ( Pⁿ(i) Pⁿ(Z_i) )^ω Pⁿ(i).

This is the return g(i) repeated with one common boundary occurrence. Write x=m(i), z=m(Z_i). Since xzx=x by stationarity, xz is idempotent and (xz)^ω x=x. Every iteration therefore has action m. Permanent edges are preserved: their grouped images have equal length, matching endpoints and pointwise comparable interiors. The same operations applied to both preserve every permanent comparison. A growth test still has its original common support since every expansion there uses only the corresponding invariant alphabet. It remains to prove

    Pⁿ(g(i)) ≡_{BΣ₄} Pⁿ(i)

for all sufficiently large n. Then the [stationary-seed criterion](sigma4-neutral-reset-rank.md#a-general-sufficient-certificate) finishes the proof. This argument constructs a new joint choice; it does not impose a word equation on the original morphic limits.

## Paths in an actual token component

Use the strongly connected components of the **actual tokens** under g, taking strict descendants first. A fixed token needs no proof. For a remaining component S write every g(i) as a string of S letters separated by words on the strict descendants. There is no exterior word by the endpoint assumption. Put an edge u→v for each successive pair of S occurrences in any such expansion and label it by the intervening lower word w, possibly empty. Each expansion is a closed walk at its own token. Every S letter occurs in every grouped g(i) with i∈S by idempotent incidence, so this graph is strongly connected.

We will show both eventual stationarity under g and eventual constancy of the BΣ₄ types of Pⁿ(i). By induction the types on all strict descendants are constant from some N on. Fix a raw representative W of each edge label by using Pᴺ(w); products and powers preserve BΣ₄ equivalence. Thus at every later evaluation we may use this same list of W when inspecting the recurrence on S. The expressions are finite products and ω-powers, so the replacement is valid also inside nested powers.

For vertex weights V_i, read a path as the first V, then the edge word W, then the next V, and so forth, with **one** occurrence of the common vertex at each join. A zero-edge path has weight V_i. We claim that at each level l=1,2,3,4 one can take vertex weights V_i=Pⁿ(i) at a finite common depth n≥N such that

    all finite paths with the same initial and final vertices have BΣ_l-equivalent weights.       (A_l)

For l=1 each Pⁿ(i) after one unfolding has the full scattered language on the common support of S. Indeed stable raw support follows by synchronizing the observation with alphabet content and each S-token has that same support. The repeated block contains its own full-support seed. Every W uses only that support. This proves (A₁). A path statement extends to limits of finite paths with the prescribed endpoints by clopenness of every fixed test.

## Raising the level

Assume (A_l) at V=Pⁿ, with l<4. For i∈S put

    L_i = Pⁿ(Z_i),        F_i = (V_i L_i)^ω,        V'_i = F_i V_i.

Use the fixed W on the lower parts of L_i as above. Thus V'_i represents Pⁿ⁺¹(i). Regard F_i as an idle loop at i and F_i V_i W F_k as the macro block for an edge i→k. Any nonempty composable string of these macro blocks from i to k has the **same BΣ_l type**. To see this, the final F_k may be replaced by F_k V_k L_k in an FO comparison, by aperiodic power absorption. The initial part through that newly exposed V_k is a limit of paths of the previous system from i to k. Indeed each factor V_a L_a makes a full return with its last a supplied by the following V_a, and adjacent F_a's multiply idempotently. This also covers the single idle loop. By (A_l) that path type is fixed, and the remaining tail L_k is fixed. The use of aperiodic absorption is only for comparing tests. It does not change any observer calculation.

Now a path on V' can be written as its macro edge list with arbitrarily many idle loops inserted at every visited vertex, followed by the final V_k. This follows by expanding V'_a=F_a V_a and using F_a²=F_a. By the [marked-product argument for paths](sigma4-history-tour-transfer.md#a-padding-lemma-for-paths), any two such paths with the same endpoints agree through BΣ_(l+1) if each contains arbitrarily many successive tours covering all edges and vertices. More precisely for each fixed test one needs only sufficiently many successive pieces, each visiting every edge and vertex. The order inside a piece does not matter. Each selected cluster of adjacent owner blocks can be placed in a separate piece. No comparison between different choices of the lower blocks is used.

At the V' resolution, Pⁿ⁺²(i) is the powered return along the particular g(i) walk, with its end vertex supplied. Pⁿ⁺³(i) repeats that walk with these expanded vertices. In each such outer return all vertices of S occur, since g(i) contains every S letter; when the final i is omitted to share the boundary, the initial i still occurs. Each expanded vertex visits every edge of its own defining walk. Thus each outer return visits every edge of the graph, and there are arbitrarily many such returns in factorial approximants. This argument also covers a component of a single vertex with a single return edge. An arbitrary path on the Pⁿ⁺³ weights contains such an expanded vertex even when it is the zero-edge path. It is a limit of the required rich paths on V', with the same endpoints. The marked-product argument gives (A_(l+1)) at n+3.

## Conclusion

With (A₄), both g(i) evaluated at the current weights and the next overlapping powered return are respectively a path and a limit of paths from i to i. Both have the type of the zero-edge path. Hence the next weights agree with the current ones through BΣ₄. The lower types have already stabilized. Congruence now gives the same conclusion at every further iteration. This completes the induction on components.

For example h(i)=i f(i) i for an arbitrary finite map f has the required property, even if f is a many-to-one collapse followed by a permutation orbit. Permanent edges may compare any variants with actual seed proofs and compatible images. No equivariant choice of inverses for f is needed. A repeated substitution with an ever-present lower-letter prefix or suffix is outside this endpoint test in general.
