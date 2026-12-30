# Paperman XII · Using pairs of premises and middles

[Revised note](../../paperman-xii.pdf#page=11) · [TeX](../../paperman-xii.tex) · [Diff against the baseline](paperman-xii.diff) · [Scientific record](science.md) · [Notation and definitions](inventory.md)

The [brief](PROJECT-BRIEF.md) fixes the scope. The author chose [formulation M](verification/M.md) from the earlier comparison, replacing the [previous representation of $E$](../finite-questions/README.md). The only changes to the note are in §8. The original rejection test and direct compression proof remain unchanged.

## What changes

Each element of $E$ is an ordered pair of labelled trees, an idempotent premise $p$ and a middle $m$. The set records which merges are allowed. It does not prescribe the flank positions, the matching or the order of the conclusion. The four rules define the least family $P_E$. The merge rule keeps the finite word and applies to every legal choice of ordered flanks. With the conventions of §6.3 fixed from $p,m,b$, a single comparison at each vertex $b$ serves all these choices. At level one the two languages are compared by the supplied separation procedure. At higher levels a nonempty language for a replacement suffices. The input is checked independently with the same set.

Lemma 8.7 now takes all enumerated pairs on bounded premises witnessed at a common idempotent for the two entries of each pair. The idempotent may vary with the pair. This set exists for fixed parameters. The algorithm simply enumerates finite sets and checks the languages they yield.

As a separate check on the flank order, the coordinator used the first-letter monoid on two letters $a,b$, with identity $1$ and both letters left zeros. Denote a star with level-one leaves by its root and leaf values. Starting from the unit on three leaves, the pairs $((1,1,1,1),a)$ and $((1,1,1,1),b)$ give the empty word at $(1,a,1)$ and $(1,1,b)$. Their product gives the same word at $(1,a,b)$. For this premise and middle $1$, the two flank orders yield $(1,a)$ and $(1,b)$ respectively. A finite closure calculation confirmed both outputs. For the trivial base the diagonal letters and the unit suffice on the comparison side of the checks. The scientific record gives a second derivation with the same two final outputs.

## Review

The installed TCS-writer revision was 32a693f. The scientist recovered the argument from the previous durable record and verified the new formulation before the sole writer edited the note. The proof auditor returned an [independent attempt](verification/first-attempt.md) before seeing the integration. After sending initial guidance, the scientist saw the auditor’s first-attempt summary. The scientist continued the record separately from the independent reviews. The auditor, student and argument reviewer each inspected the integrated text in separate contexts. Their reports were collected before sending revisions to the writer.

The [first reading](round-1/reading.md) records the student’s reconstruction and parity example before reading the proof, followed by the full reading and the independent progression and proof checks. The [final changes](final/changes.diff) clarify which comparisons are shared, recall the conclusion of a merge, and tighten the proof of Lemma 8.7. The student confirmed the same pre-proof account after the four changes. The argument reviewer’s concern about the introduction of the comparisons and the student’s reminder about $g$ were resolved. The auditor and scientist both verified the shorter proof of Lemma 8.7. The auditor suggested “adapt” as an optional alternative to “use” for §6.4’s comparisons. We retained the explicit statement of the higher-level replacement immediately following it. No mathematical objection remains in scope.

| Revision | TeX and PDF SHA-256 prefixes | Pages | TeXcount body words |
| --- | --- | ---: | ---: |
| [Baseline](baseline/paperman-xii.tex) | f7518d49 / [82e43620](baseline/paperman-xii.pdf) | 14 | 7,650 |
| [First integration](round-1/paperman-xii.tex) | e897fb3a / [e8da3966](round-1/paperman-xii.pdf) | 14 | 7,655 |
| [Final](final/paperman-xii.tex) | 337d3082 / [8e7e47bc](final/paperman-xii.pdf) | 14 | 7,665 |

The profiles used were `tcs_scientist`, `tcs_writer`, `tcs_auditor`, `tcs_student`, `tcs_argument` in progression mode and `tcs_build`. There were no substitutions. This local expert-note review covered the revision and affected dependencies. It assumed the external results cited in the note. No full-paper referee or separate typography review was commissioned.

## Delivery checks

From `clean-13` the builder ran

```sh
latexmk -norc -pdf -outdir=build/premise-middle -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex
```

The final build completed without warnings or box problems. The PDF passed the qpdf structural check. Its 143 internal link actions have matching destinations, and every TeX reference resolves. Pages 1–10 matched the baseline at 90 dpi. The coordinator inspected the rendering of pages 11–14, including the displayed rules and page breaks. The delivered files match the frozen final files byte for byte. The cumulative patch reproduces both sources, checked forward and backward with zero fuzz.
