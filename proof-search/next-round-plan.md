# Next round of the direct proof

**Outcome.** The [exact addition lemma](exact-burst.md) removes the two bounds. The [group construction](direct-groups.md) includes a mixed finite lattice base and uses the group identity fibre to check negative separators. The [independent audit](exact-audit.md) records the checked versions. The [single-middle example](single-middle-boundary.md) explains the role of simultaneous additions. The original research brief follows.

The [audited proof](direct-audit.md) covers pure order. The claims below are proposed changes for independent verification. Use the [original draft](../src/main-flawed.tex) for the relational expansion, the difficulty with three unrelated witnesses and the pointwise forest argument. Its proposed iteration on the alphabet of rows does not justify the new construction.

## What the reader should see

Start with the concrete theorem for a Boolean quotienting algebra of group languages $G$ and $G^+=\mathrm{Bool}(G\cup\{\{\varepsilon\}\})$. For $C$ equal to either base, assume only decidability of $G$-separation of $\{\varepsilon\}$ from a regular language. Include pure order by taking trivial $G$. For $P_1=\mathrm{Pol}(C)$, $P_{i+1}=\mathrm{Pol}(\mathrm{Bool}(P_i))$, construct a correct, stable expansion at each positive half level. Prove $P_{i+1}=\mathrm{Pol}(\mathrm{co}P_i)$ from $P_i=\mathrm{Pol}(B)$ with $B$ Boolean, $B\subseteq\mathrm{co}P_i$, lattice closure and polynomial idempotence.

Keep the original three questions in view. Which upper images may share the same first word? Which lower comparison licenses a new sandwich? Why can the procedure stop? A row records **where** a support has been witnessed. The finite expansion records **which polynomial tests** hold. Its support consists of the images of states above it in the test coordinate. Strict enlargement descends in the two-sided ideal order and spends one layer of tests. This explains the reverse order of refinement before any recursion on levels. Give the algorithm, prove common-source correctness and stability, then use the forest implication to read off the graph and simultaneous supports. Distinguish pairs for the actual recognizing morphism from canonical monoid pairs requiring inverse morphism closure.

## A. Simplify the lower computation

Give one exact contract for a cut-admitting family $B$. At an arbitrary finite observer return every realized label with simultaneous subdemands $I$ from finitely many lower comparisons at that word. A target is product closed, admits cuts and already has the procedure one order below its request. Prove that closed product generation preserves this contract by induction on order. Retain the compact cover argument of [Section 2](direct-proof.md). At the limit the same bounded row must work for every initial lower observation. No saturation theorem is an input.

**Candidate exact addition lemma.** At an idempotent source $H$ carrying $t=(l,F)=t^2$ in $Q_n$, allow simultaneous middle sets $J_a$ in all top coordinates and add
$g=t[J]=(l,F\cup FJF)>t$. These additions have the old singleton rule's hull by multiplication, absorption and weakening. For each idempotent tuple $(t,c,I)$ of old label, observer and lower subdemands, compute all eligible middles $J_a^*$. At order $j\ge2$ eligibility of $r$ means
$$
 (z,r)\in R_a,\quad z\le_{P_{j-1}}h,\quad
 (h,t)\in Q_n,\quad \xi h=c,\quad I\subseteq D(h).
$$
Decorate $Q_n$ by **all** additional requests and $\xi$, restrict this existing procedure to order $j-2$, and use it as the sole level-$(j-1)$ target in the call on $R_a$. No splitting of the lower demands between endpoints is needed.

Emit the weakened strict output $t[J^*]$ with $c,I$. For necessity choose the full idempotent demands at the actual $H$. For sufficiency combine one $h_k$ per eligible slot into $(\prod_k h_k^{\omega+1})^\omega$. Split around each $h_k$ as in [the same-word lemma](../src/main-fix.tex) (`lem:sameword`). Both flanks carry $t$. Their top upper witnesses convert the middles to $J'=FJ^*F$ at this one source, with $t[J']=t[J^*]$. Verify preservation of $c,I$ and exactness after weakening. Check cuts on $Q_n\cup Q_n\,\mathrm{Fresh}\,Q_n$. If this succeeds, remove both bounds. Keep the audited two-bound proof as the fallback.

## B. Generalize the base independently

**Candidate alternative for each strict update.** In [Section 1](direct-proof.md) seek either a lower separator of the *idempotent* old sources in cell $c$ from the middle fibre, or a witness for the enlarged label in the next row at $c$. These outcomes may overlap. Power the flank witness before applying the gap implication. This avoids deciding the original unpowered comparison at the group base.

At order zero represent each joint entry's exact group projection by $\pi(\overline K)$ for a regular $K$. Check closed generation by regular path languages. At the first step require an old entry in the specified idempotent cell, a middle trace containing $1$, and matching emptiness for $G^+$. Power the old source. Fresh outputs have trace $\{1\}$. For a level-one literal use $E=D_1^R(\varepsilon)$ and $E R(a) E$, testing the identity on the appropriate target entry. Higher literals are isolated. At higher additions test whether the same-word proof in A dispenses with the older shift argument. Compare the [group audit](group-half-level-independent-audit.md).

Check enumerability separately. For a regular language with syntactic group $\alpha$, test separation of $\{\varepsilon\}$ from $\alpha^{-1}(\mathrm{im}\,\alpha\setminus\{1\})$. A separator's syntactic group $\beta$ has kernel contained in that of $\alpha$. Appending a representative of the inverse of $\beta(v)$ proves $\beta(u)=\beta(v)\Rightarrow\alpha(u)=\alpha(v)$. Conversely syntactic fibres of $G$-languages belong to $G$. Reject nongroup syntactic monoids. This supplies enumeration even from the singleton oracle.

## C. Independent audit and failure tests

Assign A and B separately, then have a fresh reader reconstruct the two directions of the addition lemma and the first two group steps. Require a terminating sequence of lower calls for $\Pi_2\to\Sigma_3$ and $\Pi_3\to\Sigma_4$ before computing higher supports. Check the following points.

* A powered source can have extra demands. Only full demands at a genuine idempotent are needed for necessity. Never infer that the same middle works after powering, or that $Fs=sF=F$.
* At $\varepsilon$ a target may carry more than its unit. A group trace describes possible images, not a regular set of witnesses. Avoid intersecting arbitrary traces or demanding ordinary $\omega$-term witnesses.
* Reject lower-only output refinements by the [plateau example](direct-plateau.md). Any return to row-alphabet pairs must address the certified omissions on M777 and M8953.
* Keep the general question separate. For an arbitrary positive variety, can ordinary lower separation implement the alternative in B? Negative certificates alone do not answer it. No strict weakening of $X_e$, integer-level result or complexity bound follows from this plan.
