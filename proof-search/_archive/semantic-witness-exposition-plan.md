# Which word has to stay the same?

## A possible opening for the separation proof

A pair tells us that *some* word with the first image works. To use two pairs together we may need the same word twice. Take the quotient on \(a,b,x,y\) that identifies all words longer than three with zero and imposes \(ab=ba\). The image of \(ab\) has exactly two representatives, even among profinite words. At \(\Sigma_1[<]\) it reaches the image of \(axb\) by scattered inclusion, and it reaches the image of \(bya\). Those two target fibres are singletons. The first requires \(ab\), the second \(ba\). There is no common first word.

Now return to the insertion in [the manuscript's discussion of the difficulty](../../src/main-flawed.tex#L948). We already know how to move from one word \(h\) to each of several alternatives. We want to put a middle word \(z\) between two of them. In pure order, the enabling comparison goes **from the middle to the old source** one level down. Ask for the following witnesses together.

\[
 z\le_{j-1}h,\qquad h\le_j u_f\quad(f\in F).
\]

Here \(z\) has image \(r\), and \(u_f\) has image \(f\). Assume the old image and \(F\) are idempotent under multiplication. Powering retains the alternatives at \(h^\omega\). Write \(v_f\) for these powered witnesses, which need not be \(u_f^\omega\). Then
\[
 h^\omega\le_j h^\omega z h^\omega
             \le_j v_f z v_g\qquad(f,g\in F).
\]
Thus one source supports all of \(F\cup F\{r\}F\). The important change of viewpoint comes *before* insertion. Start the lower-level question at \(z\), and describe the required \(h\) by everything it must already support. This is why a target in the next question can itself have targets.

## What to put in the foreground

1. **State the obstruction to a cover.** One word in the closure of the input has an upper word in the closure of each obstacle. Every positive neighbourhood of that first word meets every obstacle. Conversely, in the absence of such a word, intersect finitely many tests to miss one compact obstacle at each point, then take a finite subcover. Separation is the one-obstacle case.
2. **Draw a finite tree of comparisons.** At each vertex choose one profinite word with a specified image. All outgoing comparisons use that word. Children have private witnesses. For the generated labels, a downset lists simultaneous requirements with weaker consequences included. This drawing forgets names of private witnesses, multiplicities and choices of particular representatives. It cannot express that two branches meet again. For arbitrary label monoids in the propagation theorem keep the family predicate \((h,t)\in B\) at the vertex. The drawing alone cannot recover it.
3. **Cut, concatenate, insert.** Cutting the source transports a cut to every alternative. Heredity lets each target label split with enough information on both pieces. Conversely, concatenate witnesses independently. These are the two inclusions in \(D(uv)=D(u)D(v)\). Insertion is the displayed calculation above. Its lower question needs access to the old family with its requirements still attached. A list of which old labels occur somewhere cannot answer it.
4. **Explain why finitely many insertions suffice.** At a long repeated product keep equal idempotent flanks and allow a whole lower-level test class in the gap. A cover must account for *every* target this admits. Either the old alternatives suffice or an enlargement is strict. In the latter case one may change the flank witness while preserving a coarser list of lower tests. Each strict enlargement descends in the finite two-sided ideal order of the full label. Start with enough refinements to afford every such change. Different middle labels may require different new flanks. Multiply the resulting witnesses to recover one source, keeping the exact product label. Compactness over arbitrary initial lists restores the original lower Boolean theory. This preserves every pending lower request, without asserting equality to the original word.
5. **Only now give the program.** The semantic family records which words carry which requirements. The procedure answers further finite questions about that family. In the [propagation statement](pdf/positive-level-propagation.tex) an entry retains possible base values \(\pi(h)\), covers the required family and stays inside the permitted family. At the full query the bounds coincide. Replacing the entry by a bit loses compatibility of base values in general. Pure order has a single base value. Put the two bounds, program orders, path elimination, quotient refinements, forest bookkeeping and loop bounds in the respective technical lemmas.

## A local mathematical simplification to check

In [Fresh](../all-level-finite-feedback-algorithm.md#fresh_jqu) for pure order \(j\ge3\), keep **all** pending lower requests \(C\) on \(h\). Form
\[
 V=\operatorname{Decorate}(Q,C)\big|_{j-2}.
\]
Ask the middle's procedure \(R\) just the one question \((j-1,T[C],V)\). In an answer \((r,X)\) choose \((t,L_C)\in X\) with both coordinates idempotent. Return \((G(t,a,r),L_C)\).

* This is well typed because \(Q\) already takes arbitrary lists through \(j-1\). On any further list \(B\) through \(j-2\), the decorated procedure asks \(Q\) for \(C\) followed by \(B\). In the [semantic proof](../all-level-compact-feedback-proof.md) the same argument gives \((j-2)\)-ampleness. Closed membership and multiplicativity of each \(D\) give compactness, heredity and product closure of the decoration.
* For soundness the joint answer already puts \(t,L_C\) on the very same \(h\) above \(z\). Powering preserves both and insertion adds the new alternatives. For coverage use the actual \(Z\le_{j-1}H\) with all \(D_i(H)\) attached to \(H\). They are idempotent because \(H^2=H\). This removes the split of \(C\) and the transfer of its lower part by reversal **in this step**.
* The price is potentially repeated levels in later calls. The one-slot-per-level size argument no longer follows. The bottom case, the compact approximation argument and any extra base guards remain separate. The propagation file states the step and proves applications from it. Its general-base step needs its own justification. In particular the pure-order insertion formula should not be applied to an unrestricted base without its hypotheses.

## Separate account of staged synthesis

The [ordered-address construction](sigma4-staged-multilimb-synthesis.md) asks for one labelling and one accepting run on the entire ordered output. A path inspects part of that fixed choice. Commit both children's boundary states before the digit is chosen. A check spanning a boundary needs evidence about the increments since the preceding reset. Within a block settle the internal checks and expose only the unbroken end pieces, their positivity, the first break's check bit and requests for a large contribution. A large crossing sum has a large summand or many positive summands. On a binary tree a route to an increment counts disjoint positive siblings. Among \(M>0\) increments some route branches at least \(\log_2 M\) times. Every route is followed by some path. Revealing the tested route to the labeller in advance would change the quantifiers.

The [memory argument](sigma4-staged-hierarchical-max-strategy.md) is a second lemma. Histories merged at a vertex must all afford the promised real credits, and a continuation must still exist. Group by saturated counters, then by first difference from the least arrival. The common lower bounds are affordable for the group. Feasibility follows by comparing the encoded prefixes to the least arrival. The hierarchy permits lower credits to be recomputed when a higher counter changes. Only the group index travels with a play. The resulting tables preserve high guaranteed scores up to uniform threshold changes. They lose exact counts and need not encode every labelling. Further whole-track choices require their own selection lemma.

The common teaching point is the order of choices. One word serves every comparison, or one run serves every path. Neither the path game nor the bounded-memory result is a premise of the compact separation argument.
