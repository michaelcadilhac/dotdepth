# Independent readings of §6

The reference is the [14-page PDF](../premise-middle/final/paperman-xii.pdf) with hash prefix 8e7e47bc and the [TeX](../premise-middle/final/paperman-xii.tex) with hash prefix 337d3082. This is a review of the expert note by section, including the claims of §§1–5 used there and applications in §§7–8. The accounts below summarize the agents' reports. Each reader returned findings without seeing the others' assessments.

## Architecture · tcs_argument

**First account.** The [restricted extract](statements.txt) retained original line numbers and order, headings, definitions, statements, construction data and brief dependencies. It withheld proof environments and parts of the informal explanations. The reader recovered both computations, their quantifiers and the ordinary decision by the identity map. Traversals would give eventual rejection on arbitrary trees. A separate argument would still be needed for acceptance.

Reading backwards, the reviewer reconstructed the common-root argument and the distinct purposes of the maximum, sorting and cost. The first major missing assertion in the extract was the generation of each comparison at a suitable root. A realization of that comparison would be insufficient because its projection may be unreduced.

**After access to the proof.** The reviewer checked the full source and the [§6 inventory](../root-languages/inventory.md) with the [§8 update](../premise-middle/inventory.md). The proof supplies the missing argument at [480–484](../premise-middle/final/paperman-xii.tex#L480) using invariance of generation under resetting a singleton root from [205](../premise-middle/final/paperman-xii.tex#L205). It also gives both decreases at [511–513](../premise-middle/final/paperman-xii.tex#L511). There is no proof cycle. The argument about generated comparisons should be visible independently of the induction on depth, especially in view of [671](../premise-middle/final/paperman-xii.tex#L671). The reviewer considered a run-in claim sufficient and found no reason to permute the major proof stages.

## Progression · tcs_argument in a separate context

The first break occurs at [352–355](../premise-middle/final/paperman-xii.tex#L352), p. 6. The question concerns a fixed tree. A second tree appears before the reader has a reason to vary it. The traversal idea in [358](../premise-middle/final/paperman-xii.tex#L358) would motivate the new object. At [360–362](../premise-middle/final/paperman-xii.tex#L360) the reader learns about tests, resetting, duplication and powers before seeing what has to be recovered. The common-witness difficulty appears after the proposed test.

The reviewer would state the root-language theorem under the idempotent hypothesis before proving augmentation. They would keep the order of §§6.2–6.6. In §6.2 the need for two flanks at every affected branch motivates duplication of the whole source. In §6.3 explain why resetting destroys the possibility of collapsing the first step. A higher subtree can then be needed twice. The reviewer favored keeping the whole-target equivalence to explain restoration. In §6.4 the update should explicitly anticipate the two applications of induction. In §6.6 the change from one term to two smaller terms explains the sorted lists.

## Precision · tcs_precision

The specialist could follow the intended proof. Four formulations admit readings with different consequences.

1. **[397–401](../premise-middle/final/paperman-xii.tex#L397), [460–467](../premise-middle/final/paperman-xii.tex#L460), [491](../premise-middle/final/paperman-xii.tex#L491).** Requiring a genuine merge here would import a semantic existence test into the computation. Enumerate every idempotent premise and every middle of the prescribed types, within the bounds, retaining all orders, positions and matchings.
2. **[467](../premise-middle/final/paperman-xii.tex#L467).** At a shallow depth the set of premise roots may be empty even when a finite word is admitted. The argument for an arbitrary initial root applies only once induction supplies that root. See the example below.
3. **[446–451](../premise-middle/final/paperman-xii.tex#L446).** A realization on the mapped ordinary source is what recovery gives. The argument to restore moved subtrees belongs there. The analogous equivalence about the whole target is true but unused.
4. **[496](../premise-middle/final/paperman-xii.tex#L496), [513](../premise-middle/final/paperman-xii.tex#L513).** Count all ordinary subtrees of the given level in the second cost component. Duplication of a smaller one must count too. At a lower level merging two identical moved target copies into one can raise the cost from $(1,-2)$ to $(1,-1)$. The list of ranks decreases first and takes precedence.

### A test of the two readings

This example supplied by the precision reader belongs in the review. Take the trivial base, its base-separation oracle, the unary alphabet and $\mu$ recording presence of $a$ with Boolean OR as product. Let $T$ be one ordinary level-one edge, $f$ the identity, $S$ a leaf. Choose $p=(1,0,0)$, $m=0$. The premise is idempotent. Its depth-zero language is $A^+$ and the comparison language is $\{\varepsilon\}$. The trivial base cannot separate them. Thus the update contributes every word of $A^+$ to $L_1((1,0))$.

Yet no realization of the duplicated source has projection $p$. The language $A^*aA^*$ belongs to $\mathcal W_1$, so an occurrence at the root forces one at each child. Here $X$ is empty. Among choices giving output $(1,0)$, OR forces both flanks to be zero, so restricting to genuine merges would indeed change the answer at this depth. This is consistent with Theorem 6.3. Recovery only applies at sufficient depth.

## First reading · tcs_student

The student read from §1 and stopped after §6.1 before seeing the rest. They recovered normalization, reduction and lifting and both computational outputs. They expected separate proofs of the construction, persistence, recovery and eventual acceptance in the general case. They could infer the role of the ordinary source from the preview.

The first unresolved question arose at [362](../premise-middle/final/paperman-xii.tex#L362). Whose agreement is preserved by inserting powers? After reading on, the student distinguished lifting for each pair $(v_a,z_a)$ from preserving the contextual agreement of $v$ with $v\prod_a v_a^\omega$. Replacing each separate $v_a$ by that product in its own comparison would be unjustified. The reader recovered the remaining arguments and both uses in §§7–8, and recommended stating this distinction before the calculation.

## Continuing scientific check · tcs_scientist

The scientist traced the claims through §§7–8 using the inventories. The three reusable results are the branch-map construction and extraction at [449–451](../premise-middle/final/paperman-xii.tex#L449), generation of comparisons at [480–484](../premise-middle/final/paperman-xii.tex#L480) and strict decrease at [501–513](../premise-middle/final/paperman-xii.tex#L501). The target equivalence and uniqueness in the reset construction are dispensable as statements. The explicit map preserving the higher images is essential for the decrease proof. The level of the higher part itself is retained in §8. Only a copy has its root reset.

The target is capped, the ordinary source has unrestricted multiplicities, and reducedness is needed to pass from a projected realization to generation. For the fixed base the additional morphism is fixed. For varying bases either oracle works with a supplied coordinate, or base separation with the exact class count suffices to compute one. The depth depends on the map including its two trees, $k$, the augmented morphism and fixed construction conventions. It is independent of $t$ and the test results. The rank proves termination of the depth calculation. There is no use of that depth in the general acceptance test.

No reader identified a need for a new mathematical argument. This is a structural and expository review with a dependency check. It does not certify the entire manuscript.

