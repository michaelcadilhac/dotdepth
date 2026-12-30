# Paperman XII · Normalization before enumeration

[Source](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Diff](paperman-xii.diff) · [Brief](PROJECT-BRIEF.md) · [Scientific check](science.md) · [Previous inventory](../concise/inventory.md)

The two changes in §6 concern the shared preprocessing and output. Normalize once, enumerate the full maps on the normalized tree and reduce each separately. Sections 7 and 8 still test reduced maps into the product image. Return the set of restrictions of successful full maps to the original vertices. Reduction may have dropped some of those vertices. Enumeration can now include additional choices at new parents. The termination arguments and both applications to separation remain unchanged.

The baseline source and PDF have SHA-256 prefixes 8c938717 and b4d298dd. The new source and PDF have prefixes c9fc4881 and 5b4dc5d3. The diff applies cleanly in both directions. The 50 labels and 84 references are unchanged, and all internal PDF links resolve.

Under TCS-writer 32a693f the only manuscript editor was tcs_writer. The tcs_scientist profile verified the change before and after integration. The tcs_build profile regenerated the 11-page PDF in build/normalize-first and copied it to the source directory. The final LaTeX pass and qpdf check were clean.

The returning tcs_student checked page 6 of the revised PDF and its uses in §§7–8 after the [previous reading](../concise/README.md#checks). The reader could distinguish the full map, the reduced map tested with the product morphism and the final restriction, and requested no repair. All four named profiles were used without substitutions.
