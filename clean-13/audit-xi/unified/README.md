# Paperman XI · Unified tests

[Source](../../paperman-xi.tex) · [PDF](../../paperman-xi.pdf) · [Scientific record](science.md) · [Prior brief and readings](../README.md)

## Revision brief

Retain the [expert note and its audience](../README.md#brief). Integrate the single comparison test from the proof search in §§4–6. Give one completeness argument and one proof of soundness for maps from ordinary trees. Keep the two stopping arguments separate. An ordinary input should require only ordinary trees. Preserve the hypotheses, attainment, applications and the choice of a finite starting set separately for each map. Use the existing typography and the authors’ conventions in [AGENTS.md](../../../AGENTS.md).

The previous revision is preserved in [TeX](baseline/paperman-xi.tex) and [PDF](baseline/paperman-xi.pdf). Their SHA-256 hashes are `f28b5fb5cd03d256d755dcb2294952634d12422a3b6222221dbdcc687616c3ad` and `e5fa87b6620dcdb4a6ef885909c61b21a93d1d604b804cc0a8f7462febabb0d3`. Earlier scientific checks and review verdicts apply to that text.

## Prior comparison

Two independent `tcs_auditor` checks of the proposal established the ordinary restriction, the threshold with replacements and the two uses of completeness. The `tcs_student` and `tcs_argument` comparison favored using the same tests from the outset. The possible increase in the ordinary search comes from testing additional replacements. Equivalence with the previous direct test on arbitrary sets of merges is neither required nor true.

Keep the convention that a same-level arrow can map to an empty path. The separate proposal using only nonempty walks would also change the comparison, the traversal and the compression argument. Its additional finiteness conclusion is unnecessary for the requested decision procedures.

## Integration and build

The [unified diff](paperman-xi.diff) takes the archived source to revision `64f8300968ab62bd7ddb633111d9a99d2efe71c1146b2d1dff41add072d3c54f`. Reapplying it to the baseline reproduced that hash. Sections 1–3 are byte-identical. The PDF has SHA-256 `d544564af823430b15236b4de32a4c28f8b89b573e22668fb1beb77d8253c559`.

The `tcs_scientist` checked the argument before editing and verified the text produced by `tcs_writer`. One [clarification to the dependencies](science.md#final-check) followed the first build. A single step must include all successive legal root duplications used in substituting languages. This matters both for survival within a fixed radius and for stabilization. The scientist checked the repair on the final source.

The `tcs_build` profile used the [existing recipe](../README.md#build) with the XI filenames. The final log has no warnings, unresolved references or box diagnostics. Both editions occupy eight pages with unchanged typography. TeXcount reports 4,510 and 4,573 words of text respectively. The revised text explains the ordinary restriction and how the same completeness argument serves the two decisions. The coordinator checked the PDF with qpdf and inspected pages 4–8, including the placement of §5 together on page 7.

## Independent readings of revision 64f83009

**Progression.** The `tcs_argument` reader read all eight pages and the source in order. The reader recovered why traversal bounds permit rejection, why acceptance needs one finite set of mutually passing merges, and how compression supplies it without computing the size bound. No repair requested.

**Specialist reconstruction.** The isolated `tcs_student` reader read the full PDF and source in order, reconstructing attainment, the rank decreases for both maps, the common root and the passage from traversals to stabilization. The reader distinguished rejection at the prescribed round from a later failure during stabilization, which calls for a larger radius. The reader also checked the case with no merges and a one-edge example over the trivial base. No repair requested.

All five named profiles for this integration ran directly with their installed settings, without substitutions. The two readers saw neither the proof-search comparison nor each other's assessments. These verdicts concern the expert note. External results were carried over from the earlier record. This pass did not include a new external-source audit or a full-paper referee review.
