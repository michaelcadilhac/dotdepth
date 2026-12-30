# Fresh student reading of clean-2

**Acceptable for the stated reader.** I read the complete `main.tex` in order, from the abstract through Perspectives, with no prior draft or review. SHA-256 `649fe705bd3b3e403437a1659963918cc58c7a562301f0d35105aff7055b9235`. This assesses what a first-year TCS PhD student can follow in the manuscript. I did not check external references or independently certify correctness.

I found no unresolved barrier. My first pause was at “prove convergence at each fixed round” (376–377). From “Once λ is sufficiently fine” (339–340) I understood which parameter varies. Adding “as we refine the states” at 377 would make that explicit.

## Reading record and transition checks

- **41–214, 570–615.** Separation is directional. Compact separation explains why absence of a comparable pair suffices. The `aba` and `bab` example shows why several images above one source demand more than separate singleton answers.
- **220–345, 668–925.** “As long as we keep” the image (275–276) identifies what can be forgotten. Completeness concerns every word, correctness one common source (308–317). The finite rule checks its inputs independently (690–694). The forest cover gives completeness, leaving excess sets possible.
- **930–1158, 1165–1339.** “A derivation could use more and more insertions” motivates the uniform bound. Larger sets handle weakening (995–1029). Projection lifts factors without fixing the word (1134–1142). The finite subcover keeps the prescribed observation (1202–1230). Parity distinguishes exact images from exact answers at each word.
- **1345–1690, 1695–1937.** Reversing the comparison must retain the set already available at the upper word (1364–1376). This motivates collecting values of relations. Cuts are needed for the second argument (1750–1756). The intact copy in the insertion proof and the unit calculation for letters explain why the rewritten rounds suffice.
- **1942–2134, 2169–2366.** Dropping word idempotence was flagged at 1357. For occurrence alone, the update can move to the idempotent power (1975–2000). The recursion may grow, but safety handles lower-index additions (2108–2123). The checks preserve the source image (2192–2195), and the successful cover supplies the tests for the input automata.
- **2371–2765.** The extension identifies three uses of the base. Restricting comparisons to words agreeing with the empty word on group languages preserves actual insertions (2535–2538) and eventual success (2676–2682). The six-map example explains why reversing alone fails at the first alternation for a non-Boolean base.
