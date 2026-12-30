# Separation and covering in concatenation hierarchies

Expand [Paperman XII](../clean-13/paperman-xii.tex) from the [frozen version](../clean-13/audit-xii/augment-before-reducing/final/paperman-xii.tex), SHA-256 prefix efa559955180. Deliver a self-contained, readable long-form paper in paper.tex and paper.pdf with all build inputs in this directory. Only clean-15 is authorized for new files. Protect all earlier papers, working changes and the framework. No submission, commit or publication. Use the [project conventions](../AGENTS.md), the [voice guidance](../clean-14/PROJECT-BRIEF.md#voice-of-the-paper) and [earlier manuscript](../src/main-flawed.tex) for style, example and background level. Do not import earlier mathematical claims, priority claims, complexity bounds, authorship, dates, affiliations or grants.

The full-paper reader knows automata, basic logic and regular languages at entry to a TCS doctorate. Develop the algebra and elementary profinite tools as in the sample, deriving what is needed from finite recognition and eventual agreement. No topology prerequisites. Use a nontechnical abstract. Lead with decision questions for sentences on words and their Boolean combinations. Work through an example, give the transfer result precisely, relate prior work with verifiable references, and give the proof strategy. Keep all algorithmic hypotheses explicit, including conventions at the empty word. Use examples and diagrams to justify choices as they arise. Give executable descriptions, proofs and applications. There is no page limit. Preserve clarity over density.

The claims and algorithms of XII govern. The central construction computes simultaneous projections for arbitrary comparison trees. Use the same notation as XII unless a change is justified. Respect the ordinary tree stopping point, level-one versus higher tests, distinction of maps from projected realizations, admissibility of attachment by doubling, the preliminary augmentation before any reduction and the arbitrary-tree argument using tree maps, traversal tests, pairs of trees, finite replacement and compression. Preserve covering, base and varying-base qualifications. The structural and scientific record starts at [XII](../clean-13/audit-xii/augment-before-reducing/README.md), including its [inventory](../clean-13/audit-xii/augment-before-reducing/inventory.md), [scientific addendum](../clean-13/audit-xii/augment-before-reducing/science.md) and linked earlier dependencies. The other clean directories are historical only.

Work under the pinned TCS-writer revision 26a453d. Treat the existing structured note as the initial statement and proof source. Verify the expanded proofs and examples, check [notation and definitions](inventory.md), collect independent reviews of the full rendering, repair and recheck, then review language and final layout. See the [scientific record](science/README.md) and [review log](reviews/README.md).

## Format and source wording

The author requests LIPIcs and the previous title and abstract, preserved as far as the mathematics permits. The unmodified class file is from clean-12. Use its draft convention without venue, author placeholders or fabricated metadata. Keep a clickable contents list and avoid compressing text to force it onto page one. The earlier paper’s stronger transfer and complexity claims and priority language remain excluded.

The author confirmed the reference for this choice is src/main-flawed.tex. Use its exact title, “The Alternation Hierarchy of First-Order Logic on Words is Decidable”, and preserve its abstract wherever supported by the present theorem.

## Related work amendment

The author requests reuse from the Related work section of clean-14/paper.tex, lines 223–276, and explicit credit to Thomas Place for identifying the flaw in an earlier version of this paper. Adapt the old scope to XII, which includes the Boolean levels. Prior material about comparisons is permitted specifically for this request. See science/sources.md.

## Author amendments after the first reading

The author now requests the byline of [src/main-flawed.tex](../src/main-flawed.tex#L91) in the same order. Use those four names and affiliations, with no inferred contact details, funding or publication metadata. This overrides earlier byline restrictions.

The [editorial handoff](IMPORTED-FROM-v14.md) applies after the independent reading of v1 and before language and typesetting review. Preserve the requested wording of the title and abstract subject to the new theorem's scope and a readable explanation of covering. Apply the [author's diction](../clean-14/PROJECT-BRIEF.md#notation-and-diction) while keeping the mathematical notation of XII. Exclude “data”, “record”, “designated” and “prescribe” with their inflections in the manuscript. Languages and membership should be called by their names. Keep algorithmic uses of “test” and “pass to a subsequence”. The proof of XII and subsequent author directions take precedence over the earlier paper. Retain the reader's ability to begin at the preliminaries. No constraint on page-one contents or page count.

The author supplied Corentin Barloy's complete ORCID 0000-0001-5420-8761 and subsequently requested all four ORCID links. Use the other three identifiers in src/main-flawed.tex and the full HTTPS URLs required by this LIPIcs class.

## Algorithm presentation

The author asks for exactly three numbered algorithms. Use “Computing all projected realizations”, “Deciding ordinary trees” and “Deciding arbitrary trees”. Give each its input, return value, calls and stopping conditions. Integrate the other four procedures of [v2](versions/v2/paper.pdf) into the definitions and constructive lemmas. Present the common construction of the multiplication automaton once. Keep separate the choices of generator languages and the reasons why the two recursive constructions terminate. State which finite searches the arbitrary decision performs, including the input condition for the same set of pairs. The sufficient family of replacements is used in the proof of termination alone.
