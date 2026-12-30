# Paperman for the impatient

[LaTeX source](../paperman-impatient.tex) · [PDF](../paperman-impatient.pdf) · [Brief and input hashes](brief.md) · [Walkthrough coverage](walkthrough.md) · [Scientific record](science.md)

The new note follows the forty points in the walkthrough. It uses Paperman XII's exponential bound. The proof allows repetitions in a list of branch labellings. All entries must be generated with the same old labelling at one word. The bound for reduced inputs remains distinct from the allowance for intermediate trees. The proof of attachment uses neither continuation equations nor a duplication lemma.

The walkthrough asks for credit to Almeida for ordinary cut lifting. Lemma 1 retains that credit and proves the fixed-alphabet version. Its link to Almeida, Klíma and Kunc gives a related result for pseudovarieties. A separate historical reference for the attribution was left to the author in point 19.

## Checks

The installed TCS-writer profiles were used without substitutions.

- `tcs_scientist` checked the proposals against XII and maintained the scientific record. `tcs_auditor` independently checked the pivotal claims and subsequently checked the written proof.
- `tcs_writer` prepared the source and incorporated local corrections. `tcs_build` compiled the PDF.
- `tcs_student` read the first draft in order, including the examples and both decision procedures. `tcs_argument` checked progression. `tcs_precision` checked the scope of the assertions and the choices of representatives. They read independently before their recommendations were combined.

The first reading used the 16-page PDF at SHA-256 `e8fcd4780b502a525512b2e2d0db3f370fedf4d118946138e9cb1ed4b622b81f` and source `92a2ceb708d34fef7a5e3c0daef0122368a19881bf79320041bc903d6b764ab4`. The student could reconstruct the doubling step and both termination arguments. The auditor identified no missing mathematical step. The scientist checked a qualification to the motivation for the interval maximum. Inclusion alone gives no bound on the rank of an intermediate set from those of the endpoints. Additional multiplication identities may give a bound in a particular instance.

## Final revision

The [review changes](repairs.diff) distinguish hierarchy and comparison levels, motivate the two tools, fix the scope of the examples, and identify the choices made before lifting to an arbitrary representative. In §4 the comparison proof follows a path to the required representative and the cost argument specifies a finite size bound. In §6 the last contradiction now exhibits the two maps and their composition. The patch applied to the first reading reproduces the final source byte for byte.

The auditor approved the revised text at `e75b99eb`. The only subsequent change keeps section headings with the text that follows. The scientist checked the final source. The student confirmed the two concerns about the spelling witness and the last compression step were resolved. The argument reviewer confirmed the revised motivations and order. The precision reviewer confirmed that all four scope and witness concerns were resolved.

| Artifact | SHA-256 |
| --- | --- |
| [Source](../paperman-impatient.tex) | `0fc99de7ff059672a04f85d1d0ba5b8bb6cbc8cb33c44ea3eb13cef547bced41` |
| [PDF](../paperman-impatient.pdf) | `c79e26550deed2d2a721890a34250785778521f120ce361c8344f8f9791a1483` |

The note runs to 17 pages with 8,493 text words by TeXcount. The baseline XII runs to nine pages. The final page contains the applications to bases and covering. The coordinator checked the rendered pages and verified the baseline hashes. The final log had no warnings, unresolved references or box diagnostics. All eight equation labels resolved. The PDF passed `qpdf --check`.

To rebuild from `clean-13/`, run

```sh
latexmk -norc -pdf -outdir=build -interaction=nonstopmode -halt-on-error -file-line-error paperman-impatient.tex
cp build/paperman-impatient.pdf paperman-impatient.pdf
qpdf --check paperman-impatient.pdf
```
