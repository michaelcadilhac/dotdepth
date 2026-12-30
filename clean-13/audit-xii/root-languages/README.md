# Paperman XII · Computing regular languages for the root

This is an expert-note revision under the [project brief](PROJECT-BRIEF.md). The [frozen source](baseline/paperman-xii.tex) and [PDF](baseline/paperman-xii.pdf) precede the change. Sections 1–5 and the typography are protected. The scientific record and the notation inventory are [here](science.md) and [here](inventory.md). The prior [search](search/search-record.md) and [proposal](search/section-6.md) are distinct from the checks on the actual text.

## Independent attempt before reading the revised proof

The continuing scientist checked the proposal before the writer began the revision. Independently, the auditor received [the statements](search/challenge/questions.md), [the prerequisites](search/challenge/prefix.tex) and [tree constructions and compression results](search/challenge/deps.tex). The assignment concerned the depth-indexed construction, its use with replacements, and the two decision procedures. The alternative recursions in the research materials remain outside the manuscript.

The auditor recovered both guarantees, the strict decrease on maps, and the finite-table argument. In particular the initial premise root can be chosen independently of the root used to compare against each middle. The contextual calculation uses the two products $d v h y$ and $y d v h$ with $h^2=h$ and $\mu(vh)=\mu(v)$. In the final rotation one uses $(d v y)^\omega d v=d v(y d v)^\omega$.

An independent check on the stopping rule used $A=\{a\}$, trivial base, $\mu(a)=0$ in $\{0,1\}$ with zero and a single ordinary level-two edge with values $(1,0)$. Here $L_0=L_1=\{\varepsilon\}$ at this entry. The unit word is available at depth zero on the premise with values $(1,0,0)$ and the middle value 1 passes the depth-zero comparison. Yet $\varepsilon\le_2 z$ would force $z\equiv_1\varepsilon$, hence $z=\varepsilon$. The algorithm in §8 must compare consecutive whole tables.

## Reading record

The framework was the installed TCS-writer revision `32a693f`. The continuing `tcs_scientist` established the mathematical obligations, and `tcs_writer` alone edited the manuscript and tracked definitions, notation and algorithmic status. A separate `tcs_auditor` reported the independent attempt before seeing the revised proof, then reviewed the written arguments. The other profiles used were `tcs_argument` in progression mode, `tcs_precision`, three independent `tcs_student` instances and `tcs_build`. No substitutions.

| Snapshot | Source and PDF SHA-256 prefixes | Pages | TeXcount text words | Reading |
|---|---|---:|---:|---|
| Baseline | 9bb218b0 / aed8b1dd | 12 | 6,310 | [Previous review](../finite-tests/README.md) |
| First | 0b0b3213 / 9257dd7d | 13 | 6,645 | [Full reading, specialist reports and repairs](round-1/reading.md) |
| Second | 840e6948 / e95710f9 | 13 | 7,038 | [Full reading and rechecks](round-2/reading.md) |
| Third | 1beb000d / 92919851 | 13 | 7,078 | [Reader reports and checks](round-3/reading.md) |
| Final local check | 85551905 / 90b80fdb | 13 | 7,092 | [Five changed lines](final/changes.diff) |

Each new student received only the corresponding PDF and source as mathematical materials. Each was asked to formalize claims as encountered, record competing meanings before reading on, try boundary inputs and report the algorithm before inspecting its justification. The earlier readers also returned to the revised pages. The first two records identify any incidental views of proof lines. The revisions were checked against the expert-note criteria, with the implementation restricted to §§6–8. No full-paper referee or external bibliography review was undertaken.

## What the computation does

Theorem 6.3 links generation to the decreasing regular languages. The closure of every approximation contains every generating root. For a specified ordinary source map, at the computed depth each word in the closure gives a realization on the source with a root satisfying (1) for every context. The word need not itself be that root. For a reduced ordinary target, the identity map makes a single nonemptiness decision sufficient. At higher levels in §8 the calculation allows replacement and the corresponding depths serve only in the proof.

A table is a finite indexed family of regular languages. The index is the ordered tree and the map on its vertices. At a fixed size bound the table changes by simultaneous updates. For rejection the evaluation includes every argument needed down to depth zero. To certify success, all entries must have stabilized under the same update. A later empty input entry in the bounded calculation calls for a restart. The existence of the compression bound is enough for the proof of eventual acceptance.

## Delivered revision

[TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Frozen output](final/paperman-xii.pdf)

The procedure on regular languages replaces formal merges, survival, the dependency radius and deletion rounds. Both branches of the decision now use the same computation, with the replacement option for higher comparisons in the general procedure. In §6 the changed presentation accounts for 399 additional text words, §7 loses 5 and §8 gains 388. These are TeXcount text counts, excluding headings and formulas. The additional page uses the original fonts, margins and spacing. The obsolete forced page break before §7 is gone. The source through §5 and the final proof of the separation and covering applications match the frozen baseline byte for byte.

The scientist, proof auditor, precision reviewer and third student checked the final five wording changes against the third revision. The mathematics and scope, including the fixed-base and varying-base conditions, are preserved. This audit assumes the cited external results. Earlier observations about the statement of normalization and reminders in §§1–5 were recorded in the first reading. The use in §6.1 specifies a normalized output with root level zero. No earlier section was edited.

From `clean-13`, the build used `latexmk -norc -pdf -outdir=build/root-languages -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex`. The last LaTeX pass reported no warnings, missing references or box issues. The two Perl precedence warnings came from TeXcount. The PDF passed `qpdf --check`. The 112 internal links have real destinations, and the source has 54 distinct labels. Applying and reversing the cumulative patch with zero fuzz reproduced the two frozen sources exactly.
