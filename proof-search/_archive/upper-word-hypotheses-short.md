# Two jobs for a profile

This note shortens the hypotheses of [the upper-word certificate theorem](upper-word-certificates.md). It then gives a strict weakening on the supplied data with no new operation, and a structural alternative with a different uniformity requirement. The final observation concerns the joint calculation alone.

## Drop-in block with the audited strength

Let $P=\operatorname{Pol}(\mathcal C)$ for a quotienting lattice of regular languages. Observe each word by a finite morphism $\gamma$ and a profile $\pi$, a tuple of finite morphisms with fibres in $\operatorname{Bool}(P)$. Write $Q$ for the profile monoid of profinite words. Use finite actions containing $\gamma$ and isolating the empty word and letters. Fix images $s,t$ under $\gamma$, with $s^2=s$.

**Insert a middle.** For closed $X,Y\subseteq Q$ consider pairs $H,z$ with images $s,t$, $H^2=H$, and profiles $(e,q)\in X\times Y$. Return a closed set of $e\in X$.

* Include $e$ if some such pair satisfies $H\le_P z$.
* Each returned $e$ is idempotent and has a $q\in Y$ for which every such pair at $e,q$ satisfies $H\le_P HzH$.

Use these rules independently on $X,Y$, and separately on the diagonal of $X\times X$ (require $q=e$ throughout).

**Recognize the right upper word.** For $e=\pi(z)$ choose a finite union $T_{s,t}(e)$ of patterns on $h$ of image $s$, with $z$ of image $t$. Require
$$h^2=h,\ h\equiv_P z\ \Longrightarrow\ h\in T_{s,t}(e),\qquad
z\le_P h,\ h\in T_{s,t}(e)\ \Longrightarrow\ \pi(h^\omega)=e^\omega.$$
Here $\equiv_P$ means comparison both ways. Use finitely many shapes $I_0a_1I_1\cdots a_d I_d$ and all contiguous fragments, retaining endpoint intervals. Intervals are free or impose a finite budget on a fixed sum of letter costs in $\mathbb N\cup\{\infty\}$. Interpret languages by limits. Each displayed letter touches a budgeted interval. Require the following.

* Profiles and finite images determine $z\le_P h$ together with $h$ fitting one budgeted interval, and determine membership in any positive-letter fragment with free ends.
* If some upper of an idempotent fits a positive-letter fragment, no upper of that idempotent fits any of its budgeted intervals.

**Compute sets of profiles.** Require finite descriptions with finite-word singletons, empty set, finite unions, products, limits of products along accepting paths of finite graphs, both insertion modes and decidable emptiness. For the constantly free certificate this suffices. Otherwise use families with numerical budgets as variables and closed sections. Allow constants, finite unions, sectionwise closure and products splitting each cut budget into nonnegative parts with sum at most its bound. On fixed described sets at given images compute uniformly:

1. the first values with a partner in a budgeted interval under the preceding comparison test,
2. independent insertion after restricting the second set by the preceding free-ended membership test.

Test letters against patterns and form the closure of all $e$ in the section for a pattern selected at $e$ by $T_{s,t}(e)$. Only fixed sets require unbounded path products.

## Why this block says the same thing

The additive split law and $\varepsilon\in I(k)$ imply monotonicity. Assign to each letter its least accepted budget, or infinity. Splitting a finite word into letters shows that its least budget is their sum. Conversely the sum law splits at every cut, also on profinite words by finite truncation. Regularity and the finite-word languages determine their limits. At a fixed alphabet the cost table is finite. For uniform inputs retain the original effective presentation by the languages $I(k)$ and tests on letters, or supply costs explicitly. A machine computing the automaton at each $k$ need not decide whether any $k$ admits a given letter. The two insertion modes are the original $M,J$, including the different domains of their existential and universal clauses. Their semantic requirements apply to all closed sets; effectiveness is required only on described inputs. Thus the same conclusion holds with exactly the program contract and hypotheses on uniformity of the audited theorem.

## A strict weakening with no additional computation

Drop letter contact. For a fragment with at least one displayed letter and at least one bounded end, require only that an idempotent source admitting such an upper cannot have uppers fitting **both ends**, one at each end. A free end imposes no condition. Keep the free-ended test and all other operations unchanged.

Indeed, at the first insertion, if both whole outside uppers fit the two ends, both ends must now be free. This is the only place that needs such exclusion. At higher insertions the central upper containing no displayed letter can lie in a bounded interval: calculation 1 with the ordinary central call handles it. At the empty word a positive restriction can succeed only with both ends free, since $\varepsilon$ itself fits both ends. Use calculation 2 at source $\varepsilon$ for those fragments, and split $uav$ above a literal $a$ using these same calls on both sides. The finite example below satisfies this weaker clause as well.

Equivalently, test that no idempotent supported only on letters costing zero at both ends has an upper fitting the fragment. If such a source exists it fits both ends itself. Conversely every letter occurring in an idempotent occurs arbitrarily often as a subsequence of its every upper word, since $H^n=H$. It must therefore cost zero in any interval that can contain a whole upper. Treat the free end as identically zero.

## Shorter structural alternative

Keep both semantic jobs and the forms of the patterns. **Delete** the letter-contact condition, the entire prohibition on idempotent uppers, and the free-ended membership test. Require only the budgeted comparison on a whole interval. In calculation 2 above, instead allow the independent match with a fixed first operand and a second operand of the form
$$Y_0(k_0)\{\pi(a_1)\}Y_1(k_1)\cdots\{\pi(a_d)\}Y_d(k_d),$$
where $Y_i(k_i)$ restricts a fixed described set of realizable values at a fixed finite image to its interval. Free intervals leave the set unchanged. Use also finite unions of these products from the same pattern. Include the finitely many zero-cost interval tests in the finite word action $\mu$. No joint match or unbounded product on families is required.

**The advantage.** The interior test need not be determined by the profile of the whole word. Costs at the outside may be nonzero, even on upper words of idempotents. The additional effectivity is limited to a fixed number of factors. This is a trade in the generic algorithmic assumptions, not a claim that an arbitrary implementation of the original operations already allows these new calls. The constantly free case has exactly the previous interface. In Presburger descriptions the bounded product and the minimum-gap match are uniform, also with finite lattice enrichment. For those implementations the new condition only removes restrictions.

**Why one-interval restriction is free.** If $z\le_P h$ and $h$ fits an interval, so does $z$. Indeed excess cost is witnessed by a finite subsequence whose summed cost is too high (including a single forbidden letter). Such subsequence tests belong to $P$. At fixed bound there are finitely many minimal witnesses after ignoring zero-cost letters, so this remains true at limits. Applying calculation 1 to the same set twice therefore returns exactly its values fitting the budget, by reflexivity in the other direction.

**Why the middle is computable.** Cut the required middle target along its prescribed pattern. Enumerate actual row records whose product dominates the requested one. For an interval use the just-derived restriction, and for a displayed letter check nonemptiness at its isolated finite action. Concatenate the values as above. Target cuts give coverage and permitted products give soundness. The same operation at source $\varepsilon$ handles a pattern on any of its upper words, since $\varepsilon z\varepsilon=z$. For a literal $a$ distribute the pattern over $uav$ with $\varepsilon\le_P u,v$. The two exterior calls are just the preceding empty-word calculation; no prohibition on where a displayed letter can occur is needed.

**Why costs can be moved off the flanks.** The only new case in the order-one proof is an actual insertion at idempotent $H$ where the displayed letters of an upper $U Z V$ all fall in $Z$. Here $H\le_P U,Z,V$, the old source record is idempotent, and the first and last intervals may be bounded. If $U$ lies in the initial interval of budget $k$, write $H=H^{k+3}$ and transfer these cuts to that very $U$. At most $k$ factors have positive cost. Thus we can write
$$U=U_- U_0 U_+,\qquad H\le_P U_-,U_0,U_+,\qquad \operatorname{cost}(U_0)=0.$$
Take an interior zero-cost factor and combine the copies before and after it. Similarly write $V=V_-V_0V_+$ at a bounded final interval. At a free end keep the original whole flank as $U_0$ or $V_0$ and omit the corresponding other parts. In particular no comparison $H\le_P\varepsilon$ is assumed for omitted factors.

Leave $U_-$ and $V_+$ as separate pieces without displayed letters, and take the new middle $Z'=U_+ Z V_-$. It satisfies $H\le_P Z'$ by multiplicativity. The central target is now $U_0 Z' V_0$. Its outside letters cost zero in their respective budgets. Split the original target records by cuts and combine their products. The old source record and all ordinary requests can be distributed over the at most three copies of $H$ just as in the audited proof. The additional no-letter pieces merge into their adjacent intervals, preserving the bound $2d+1$ for $d>0$ displayed letters. This is a semantic decomposition at fixed budgets. The program only enumerates three pieces and finite records, with existentially split bounds.

For soundness request the two old outside uppers in a common idempotent downset as before, using records with the required zero-cost flags. At coverage the full unpatterned target support at $H$ is idempotent and contains both records. Use the independent match on the middle restricted by the whole pattern with the remaining bounds. Powering preserves the requested outside records. Substitution into the sandwich leaves both end budgets unchanged, since the chosen outside words have cost zero or their end is free. All extra fixed-budget conditions are closed, so the original compactness argument applies.

At higher orders split $H$ into $d+3$ copies as before. A whole interior upper factor contains no displayed letter. Its interval may now be bounded. In that case use calculation 1 with the ordinary central call and a separate target, exactly the zero-letter rule. A free interval uses the ordinary call itself. Thus the central calculation can still use its one internal restricted comparison. There is no new recursion on budgets or on sets of witnesses.

**A strict distinction on supplied data.** On $\{a,b\}$ take the finite quotienting lattice generated by the languages of words not starting with $b$ and not ending in $b$, and their quotients. Use the trivial profile and a finite $\gamma$ recognizing the lattice, $\varepsilon$ and occurrence of $bb$. The pattern $A^* b \{\varepsilon\} b A^*$ uses an interval charging infinity to each letter. The word $abba$ is above $\varepsilon$ (check the two end tests and their quotients), so the original prohibition fails for this fragment. No upper of $\varepsilon$ starts or ends with $b$, so the two one-letter fragments satisfy the weaker exterior clause. No other idempotent has an upper in $\{\varepsilon\}$. The bounded interval comparison is just $z=h=\varepsilon$, and all descriptions are finite. Choose the pattern when the first image forces occurrence of $bb$, and the free interval otherwise. The power equation is automatic. This shows a genuine relaxation on the data, not that this finite lattice is newly decidable. For a separate example excluding the free-ended membership condition, take the trivial lattice, profile and morphism. Allow $A^*bA^*$ in addition to the constantly free option. Its membership cannot be read from the trivial data, though the refined action isolating $b$ in the program suffices. No semantic property of the whole middle is needed to compute its restricted target values.

## Can the joint operation disappear?

At levels $j\ge3$ it can. The lower comparison already gives agreement on $P$ and hence equal profiles. On its answer $Y$, independent matching $M_{s,s}(Y,Y)$ keeps every required idempotent value by the pair $H,H$. It returns only idempotents, which is all the existing shifted calculation needs there.

At level two there is still a shared-value test. The abstract independent axiom on singleton inputs shows that any mandatory pair $H\equiv_P Z$ at $s,t$ forces safety at $s,sts$ on the shared profile $e$. Apply it to $H,HZH$ and $X=Y=\{e\}$. This observation does **not** compute the safe subset of an infinite set. The independent match on equal operands may use an unrelated partner, as the $A^*\setminus\{b\}$ example in the audited note shows.

For precision, one may instead use the following single filter on the described sections $Y_A$ returned for every upper pattern $A$, including the free one, at finite images $s,t$. Here $A$ indexes a shape and a bound tuple, so equivalent descriptions need not produce identical allowed traces. The filter takes formulas or set descriptions, never a program on words. Define $B_A$ to contain $q$ when every $z\le_P h$ with images $t,s$, $\pi(z)=q$ and $h\in A$ satisfies $\pi(h^\omega)=q^\omega$. Define $D$ to contain idempotent $e$ when every $x^2=x,\ y=xyx$ at images $s,sts$ and common profile $e$ satisfies $x\le_P y$. Return a closed set between
$$
\{\pi(Z): H^2=H,\ H\equiv_P Z,\ \gamma(H)=s,\ \gamma(Z)=t,\
          \forall A\ni H,\ \pi(Z)\in Y_A\}
\quad\text{and}\quad
D\cap\overline{\bigcup_A(Y_A\cap B_A)}.
$$
The old operation computes such an intermediate set by the prescribed selection, closure and joint matching at $s,sts$. Conversely the lower bound gives coverage because all sections containing the actual $H$ must keep $\pi(Z)$. In the upper bound take convergent subsequences of witnesses at the indicated profiles. The power equation survives the limit; the old descending-powers argument gives the same profile on the shifted flank. Membership in $D$ now gives the required comparison. This reformulation relaxes the intermediate specifications, but does not make the joint calculation disappear. The two jobs in the short block are easier to verify separately.

## Size and examples

Counting whitespace-separated tokens in the normative paragraphs of the audited note (lines 9, 13, 15–16, 18, 24, 26–27, 45–50, 54–56, 62, 64, 66–67, 69) gives 813 versus 406 in the drop-in block, about half. Both exclude the theorem conclusion, proofs and worked examples. For uniform presentations use the cost-table qualification immediately following the block.

For the old local case the certificate is constantly free, $M_{s,t}(X,Y)=X\Join_{s,sts}Y$ and the joint mode is $X\Join_{s,t}X$ as in the audited proof. For shortest gaps, including a finite lattice, give $a$ cost one and $b$ infinite cost. The zero-cost interval is already the singleton empty word. Independent matching is the Presburger condition on the minimum profiles together with the finite comparison at $s,sts$. The bounded unary comparison uses $i\le j$ and the ultimately periodic permitted length difference from the audited application. The revised right operand uses finitely many products and existentially quantified interval bounds, all Presburger. The graph operation remains confined to fixed sets.
