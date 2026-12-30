# Paperman XI · Expert note

[Manuscript](../paperman-xi.tex) · [PDF](../paperman-xi.pdf) · [Unified tests and current checks](unified/README.md) · [Original scientific record](science.md)

## Brief

Write for an algebraic language theorist who knows the separation problem, polynomial closure, finite monoids, factorization forests and profinite words via finite morphisms and sequences, but is new to this proof. Preserve the mathematics, density, notation, figures and typography of [Paperman X](../paperman-x.tex). Use the opening and preliminaries of the original paper only as samples of voice. Protect X and all earlier versions.

The question is how to compute all projected realizations of comparison trees. Preserve the base assumptions and uniformity qualifications. Through §4 develop the tests and prove soundness for maps from an ordinary source to an arbitrary target. In §5 use the identity on an ordinary tree and conclude half-level separation. In §6 handle arbitrary trees, distinguishing unbounded traversals from the need to recognize success, then conclude Boolean separation. Keep the two covering cases together at the end. Make the short ordinary section visible as a unit. Stop at the expert note.

## Baseline

- [X source](../paperman-x.tex) SHA-256 `bb9d9e00f083b98dce9e77834c0a40d3ed1bda30eab3c5a2d92c788a33e25585`
- [X PDF](../paperman-x.pdf) SHA-256 `10ffd8a199a7b79179aa47a9730d3c0d5ac337fb1cd36b7041718fb59d0f6d0b`
- [Prior proof check](../audit-x/proof-check.md)

## Checks

Check the order of claims before revision, then compare the actual text, dependencies, cross-references and rendering. Independently read the result for progression and specialist reconstruction. Record any first inference the specialist cannot supply and its resolution.

## Revision f28b5fb5

The contents of §§1–3 match X byte for byte. The 21 mathematical displays agree after accounting for the section reference in the implication chain. The proof of soundness now ends §4. The identity-map decision in §5 and the opening of §6 face the reader together on page 7. In §6 the threshold is recomputed after allowing replacements. The search uses enlarged dependencies. Covering ends on page 8.

- [XI source](unified/baseline/paperman-xi.tex) SHA-256 `f28b5fb5cd03d256d755dcb2294952634d12422a3b6222221dbdcc687616c3ad`
- [XI PDF](unified/baseline/paperman-xi.pdf) SHA-256 `e5fa87b6620dcdb4a6ef885909c61b21a93d1d604b804cc0a8f7462febabb0d3`

### Science and integration

The `tcs_scientist` verified the split before editing and checked the revised argument against X. The first draft allowed an overbroad reading of the failure test. The [scientific record](science.md#scope-of-the-failure-test) gives a counterexample and the [final check](science.md#final-check) establishes the correction. The sole manuscript writer, `tcs_writer`, restricted the test to reduced labellings and kept the choice of a starting set and spelling explicit for each map.

### Build

The `tcs_build` profile compiled the frozen source with the recipe of the existing build script adapted to XI. From `clean-13/` run

```sh
latexmk -norc -pdf -outdir=build -interaction=nonstopmode -halt-on-error -file-line-error paperman-xi.tex
cp build/paperman-xi.pdf paperman-xi.pdf
```

The final log was clean. The coordinator checked the PDF structure with qpdf and inspected the rendered final two pages. Both X and XI occupy eight pages.

### Independent readings of the final revision

**Progression.** `tcs_argument` read the whole source and all eight pages. The reader recovered how the two rank decreases give the threshold, how the identity map gives the first decision, and how the traversal-dependent bound motivates the search for one finite family. No required repair. The reader suggested an optional pointer at line 53 to the use of augmentation when combining witnesses. We kept §1 as written because the proposed reference to a root condition precedes its introduction.

**Specialist reconstruction.** `tcs_student` read the final source and PDF in isolation, in order, with the agreed prerequisites. The student recovered both procedures, including the difference between rejection by round n and loss of the query later during stabilization, which requires increasing n. The reader also recovered the two applications to stars with a common source. No repair requested.

All five named profiles were instantiated directly with their installed settings. No substitutions. These checks concern the expert note, with no fresh audit of external results or full-paper referee verdict.
