# Project brief

Rewrite the full proof in records/insertion-quotient-proof.md as a self-contained TCS article in clean-1/main.tex. Preserve the precise hypotheses, construction, complete proofs, examples and applications. The result under examination is effective construction of correct stable expansions and separation at positive levels over the stated bases. It is research under review. The audit in records/audit.md concerns the preceding version before local clarifications. The prior proof and checker are alongside it. The fuller history is indexed in ../proof-search/direct-ledger.md and ../proof-search/FUTURE.md.

Follow ../src/main.tex as closely as possible in structure, notation and style, including its mathematical typography. It contains a flawed proof. Do not import unsupported statements, historical priority claims, author endorsements or a generic propagation claim from it. Never consult its arXiv version. Use local sources. Do not use a saturation-completeness theorem as a black box.

Use the tcs-writer harness at revision 72c834e3cb38755985bda9aec516070f9fd87274. The audience is a first-year TCS PhD student oriented toward ICALP Track B. No page limit or submission format is imposed. Use LaTeX, latexmk and a local bibliography as needed. Keep all new documents under clean-1/. Preserve every existing source outside it. The writer alone edits main.tex. The coordinator handles builds and versioning. The scientist maintains records/science.md. Independent reports go in reviews/. Track revisions and issues in records/revisions.md.

## Revision after v3

The reviewed [revision 3](records/v3/main.tex) is the preserved baseline. Reorganize the article around the proof for first-order logic with order. Present the common mathematical construction independently of groups. Give the direct finite existence calculation at the trivial base, prove termination, construct the expansion and deduce the logical theorem before introducing groups. Then give a separate extension explaining and proving the necessary changes, including the full general hypothesis, finite enrichment and first-jump example. Preserve the earlier proof's scope. Keep the abstract, opening and core proof free of the machinery used only in the extension. Retain the style of src/main.tex. Follow the same harness and review the new structure as a whole.

## Revisions after v4

Starting with the reviewed revision 4, implement the six agreed simplifications to terminology, product law, morphism initialization, order of presentation, reversal and group automata. Keep both pointwise starting cases explicit. Then conduct another proof and exposition simplification round. Preserve the full scientific scope and group-independent logical proof. Compare both actual versions with their predecessors using the four grading agents, and apply the harness review process. Keep earlier reviews and frozen versions. The scientist maintains the continuing record, the writer integrates all manuscript changes, and the coordinator builds, freezes and checks manuscripts.

## Revisions after v6

First remove the ambiguous use of “expression” and organize Section VI around effective closure under iterated insertion. Preserve the distinction between a relation and the finite instructions constructing it. Then use this missed ambiguity to guide a new review of vocabulary and mathematical concepts across the paper. Give fresh student readers only their permitted materials. Check scientific dependencies and compare the actual grades before accepting changes. Retain the style of src/main.tex and the group-independent proof in Sections I–IX.
