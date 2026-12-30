# Paperman VIII — multiplying realizations in the set formulation

A research alternative to [the indexed version of Paperman VIII](indexed/paperman-viii.tex). Use the [set construction](paperman-viii-sets.md) through attainment. An expansion at \(j\) replaces \(F\) in \(p^2=p\) by \(G=F\cup FmF\supsetneq F\). Write \(g\) for its output. Keep the ranks, the search and the hypotheses on the base.

**Recommendation.** Use the factors of the premise visit and start each comparison at the middle attachment. The first change eliminates the choice of upper bounds on the costs of readings. The second obtains the comparison used in lifting in one step. Both arguments are local to §§4–6. The proof with three readings at the end is an alternative.

## Multiplication using factors of one visit

A reading keeps the visit tree and the attachment occurrences but chooses values in the edge sets afresh. A visit of a product splits into visits of its factors. Factor the chosen forest value on starting a branch and retain that factorization on every continuation at the same level. Repeat inside each higher attachment. At every vertex the tuple is a factor of the original one, so its costs cannot increase.

Take a visit of \(g\). For each root branch starting at \(j\) with an entry in \(G\setminus F\), write that entry as \(fmf'\). Split the branch accordingly. Retain its middle subtree for comparison. In the visit of \(p\) take both flanks and keep the unchanged branches. If nothing changed, induction on this premise visit suffices.

> Split the premise visit over \(p=p^2\). Adjoin both readings and repeat for every new reading, allowing all such splittings. Only finitely many readings of this fixed tree are possible. Join them at the root. If two roots realize the joined visit, their product does too. Indeed, for each reading, realize its two factors at the two roots and multiply vertex by vertex. Limits work by simultaneous extraction.

Equivalently, take all factors in all decompositions of the premise visit over \(p^n=p\), including \(n=1\). Splitting a factor keeps both parts in the collection by substitution. The **roots** are closed under products. No such claim is needed for the collection of readings.

Use this joined visit in the induction at the spelling \(w\in L_p\) and in each comparison. At the root, the maximum path list at \(j\) cannot increase under these copies, and \(c_j\) drops strictly. Each middle subtree loses the initial term of its \(j\)-path.

We get a root \(v'\) satisfying (2) and, for each changed branch \(a\), a premise root \(v_a\) and a middle root \(z_a\) satisfying the lifting hypothesis. All these premise roots realize the joined visit. Put
\[
 x=v'\prod_a v_a^\omega,\qquad
 l_a=v'\Big(\prod_{b<a}v_b^\omega\Big)v_a^{\omega-1},\qquad
 r_a=v_a^\omega\prod_{b>a}v_b^\omega .
\]
Each of \(x,l_a,r_a\) therefore realizes the premise visit. Use \(x\) for unchanged branches. For branch \(a\), lifting gives \(x\le_j l_a z_a r_a\), so multiply the flanks at \(l_a,r_a\) around the middle at \(z_a\). The check of (2) in VIII applies to \(x\) without change.

## A shorter comparison for sets

Test each attachment of \(m\) separately. At level one keep the existing inseparability test. At \(j>1\) use the attachment's representative as the source of the comparison. Start with the attachment tuple and append the following edges.

- At \(j\), a set containing the restriction of \(m\) to the subtree at that node.
- At \(j-1\), a set containing the following labelled forest. Its root bears only \(p_{\ge j}\). Below it hang one copy of the old \((j-1)\)-forest per member of its set, with the corresponding labels, omitting these copies if the edge is absent.
- At each old level \(i<j-1\), a set containing the whole old edge set at \(i\).

For each attachment require some such tuple \(C\) with \(C\preceq t\) and \(L_t\ne\varnothing\). All additional choices range over finite sets on fixed shapes.

For an actual expansion at \(h\) this attachment has a representative \(z\ge_j h\). Thus \(z\equiv_i h\) below \(j\), so all permissions at those levels agree at \(z\) and \(h\). The level-\(j\) subtree is permitted at \(z\). At \(j-1\) use the class of \(h\), with \(p_{\ge j}\) generated at \(h\) by deletion. Append full sets by attainment at \(z\), keeping the higher attachment tuple. Apply the finite basis as before.

Conversely, start at the middle with its subtree and all the lower branches of the joined premise visit below \(j-1\). One \((j-1)\)-step reaches \(p_{\ge j}\). Continue there with the higher branches and the old \((j-1)\)-branches, all available in that same labelled forest. On each \((j-1)\)-path the initial \(\sigma_j\) gives way to one or two strictly smaller terms. At the middle the old root is lost on each \(j\)-path. At the premise the edge cost drops. The remaining terms do not increase. Below \(j-1\) the initial higher rank drops before the edge cost is compared. Induction supplies \(z\le_{j-1}v\). Move the lower branches from \(z\) to \(v\) by equivalence below \(j-1\).

## The same comparison with indexed positions

In the indexed proof keep the original \(D_T\). Use the same comparison rooted at the middle attachment for \(j>1\). Each newly appended edge has **one** position. At \(j\) it is the retained subtree. At \(j-1\) it is the node bearing \(p_{\ge j}\) with the old \((j-1)\)-forests below, if any. At each old lower level take the disjoint union of the old positions as one forest.

These forests are all permitted at \(z\) by the same witnesses as above. Attainment appends them one by one. All lower branches of the premise visit transfer unchanged to the corresponding components, whatever the new root costs below \(j-1\). The rank argument and the move from \(z\) to \(v\) are identical. Use VIII's direct pointwise multiplication with one power per changed branch. No extra readings are needed for indexed positions.

This removes the auxiliary source and the joint list of requests. The price is several comparisons and possibly several powers at \(j>1\). This change can be made independently of the choice of readings.

### Why the old lower positions must be handled with care

Keeping lower multiplicities literally can make the new test fail at an actual indexed merge. Take the trivial base, \(A=\{a\}\), \(M=C_2=\{1,g\}\), \(\mu(a)=g\). Put \(h=a^\omega,\ z=a^{\omega+1}\). Unary languages at these levels are finite or cofinite by induction under complements and marked products, so \(h\equiv_3 z\).

At each of levels one and three take two positions, each a single node with an edgeless attachment. Merge the two level-three entries of the diagonal at \(h\) around \(g\), using \(z\). A comparison rooted at \(g\) retaining both lower positions would request \((1,1)\) there. Any replacement receiving these entries must still have a level-one edge with one coordinate per position and multiplicity two, by \(c_1=(1,-2)\). At that bound no merge can change the edge. Every spelling gives both positions the root image \(g\), a contradiction. Combining the lower positions first avoids this restriction.

## Alternative bound of three readings

There is a uniform bound if one is willing to treat products of length at least two separately. Take the vector in \(M^d\) of images at the \(d\) vertices of the premise visit.

> There are three readings in \(p\), of no greater cost at any vertex, such that the original visit is realizable at every product of at least two roots each realizing all three readings.

Read the visit in \(p^N=p\) for \(N>|M|^d+1\), where \(d\) is its number of vertices. Two nonempty proper prefixes have the same image vector. Cutting there gives three nonempty blocks, each reading in \(p\). For their vectors \(a,b,c\) we have \(ab=a\) and \(abc\) is the prescribed vector. In a product of \(n\ge2\) roots take the first reading at the first root, the last at the last root and the middle reading throughout the interior. Multiplication vertex by vertex preserves the comparisons and gives
\[
                          ab^{n-2}c=abc.
\]
This works at limits of such products by simultaneous extraction on the fixed visit.

Use these three readings together instead of all factors. In the nontrivial case each of \(x,l_a,r_a\) is a limit of products of at least two premise roots, using \(n!\) and \(n!-1\). The proof therefore still works. This argument needs no closure of the roots realizing the three readings.

Three can be necessary for this particular pointwise construction. In the matrix-unit semigroup \(F=\{0,e_{01},e_{11},e_{12},e_{02}\}=F^2\), the only product of length three in \(F\) giving \(e_{02}\) is \(e_{01}e_{11}e_{12}\). This is a statement about multiplying prescribed entries. It gives no lower bound on the number of witnesses in other proofs.

## Assessment

The student prefers the factors argument to the three readings and to the earlier visit enlarged by cost bounds. For the whole proof the student narrowly prefers sets and the shorter comparison. Indexed positions still give the simplest §6 in isolation. The set proof earns its extra work there by removing the multiplicity bound, the arbitrary-premise lemma and the rectangle argument in §3. It still needs nested power monoids.

Separate auditors checked multiplication and the comparison, including its indexed version. Neither change needs a new termination measure. The factors are used only in the proof. No list of visits is constructed by the algorithm.

Two other approaches had higher costs. Bounding only the rank at the root does not in general let us join visits. At two levels, joining a visit with one level-one step and a visit with one level-two step can increase the rank beyond both, combining the larger higher rank at the root with the longer lower path. A recursive requirement that each possible next step admit a witness supporting all its continuations also works with explicit local cost bounds, but introduces an extra semantic definition.

