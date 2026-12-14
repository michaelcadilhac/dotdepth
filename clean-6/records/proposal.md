# Candidate for comparison with clean-5

For a finite morphism μ and polynomial closure W=Pol(V), keep singleton images, products and limits. Replace the insertion rule by
$$
F^2=F\in P(h),\quad h\le_V z,\quad m=\hat\mu(z)
\qquad\Longrightarrow\qquad
F\cup F\{m\}F\in P(h^\omega).
$$
Here $h^\omega$ is the limit of the factorial powers of $h$. In a general round generating a closed submonoid, the new generators are
$$
 (l,F)\in Q(h),\quad F^2=F,\quad h\le_V z,\quad m\in S(z)
 \quad\Longrightarrow\quad (l^\omega,G)\text{ at }u=h^\omega,\quad G=F\cup F\{m\}F.
$$
No idempotence test on h or on l. No changes to the greatest-member statements, the common witness relation, output or round bound are proposed. The precise intermediate relations change. In the group extension only, require h (hence z) to agree with ε on all group-base languages, throughout the construction.

## What changes in the proofs?

* To replace one copy of h in a long power, choose a subsequential limit v of $h^{n!-1}$, so $u=vh$. For the images or relation values D above words in W, $F^2=F\subseteq D(h)$ implies $F\subseteq D(v)\cap D(u)$ by products and limits. Since $u\le_V vz$, polynomial insertion at u gives $u\le_W u(vz)u$. Thus $F\{m\}F=FF\{m\}F\subseteq D(u)D(v)D(z)D(u)\subseteq D(u)$. Any other coordinate bounded by the corresponding values above h stays bounded by products and limits.
* At u, $t^\omega=(l^\omega,F)$ is already available by powers and limits for a closed submonoid Q. With r the inserted value, $t^\omega r=rt^\omega=r$ since $FG=GF=G$. This is all splitting a generator needs. For a strict enlargement, $GE\subsetneq FE$ in $E=2^H$. Equality would make left multiplication by G permute FE, yet $X=FX\subseteq GX$ there. Every cycle would be constant, contradicting $GF=G\ne F$. Successive-round induction is unchanged. Finite approximation transfers from a common refined witness v to the conclusion using equality of the coarser images of $v^\omega,h^\omega$.
* Multiply individual updates for $m\in J$ once each. The result contains $F\cup FJF$, since all other factors can supply F. No equality in general. This is enough in the forest. At ε with F={1}, taking $J=D(ε)$ gives exactly J since J is a submonoid. Powers of the product recover $F(JF)^*$ in the same round if desired. Example g of order four: insertion into {1} gives {1,g}, cubing gives the whole group.
* In a copied round, the attached greatest set D(h) powers to $D(h)^\omega$, which may be smaller than D(u). Multiply the inserted triple at u by the old $(l^\omega,F,D(u))$ available there. This recovers D(u), since $D(h)^\omega D(u)=D(u)$. Indeed $u=h^n v$ for any n and suitable v, so choose n with $D(h)^n=D(h)^\omega$. The old coordinates of subsequent rounds project to powers of old pairs, hence remain in the required closed submonoid. Recovery of greatest sets at limits continues as before.
* The recursive comparison is precisely the premise of insertion. Positive answers adjoin $(l^\omega,F\cup F\{m\}F)$, then take products. The power lemma disappears. In the group extension, restricting witnesses in all the rules preserves the compactness and refinement arguments because agreement with ε is closed. The forest and letter proofs use only idempotent witnesses, which always qualify. A copied round reuses the same witness. Compare the original δ coordinates before powering them, then add the ε transition with the powered output. The unrestricted and restricted procedures need agree only on the final common witness relation.

## Further questions for the readers

1. The semantic promise (11) on inputs of the computation appears dispensable, since the power lemma was its only use on inherited coordinates. Preserve the bound on the designated coordinate where a greatest member is required, in particular when adjoining a new coordinate. Exact evaluation would hold for any finite well-typed sequence. Does this improve the account?
2. There is a distinct possible generalization. Allow arbitrary F and put $G=F^{\omega-1}(F\cup\{m\})F^\omega$ with the eventual positive power one step before the idempotent power. This is the literal choice in a single copy of $h^\omega=h^{\omega-1}hh^\omega$. At idempotent F it gives the union above. Compare the cost of explaining this version against keeping only the proposed rule.
