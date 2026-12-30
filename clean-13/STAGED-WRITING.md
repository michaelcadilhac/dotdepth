# From Paperman V to a full paper

Open Codex at the root of `dotdepth` with **GPT-6.3 Astra, Extra High** as coordinator. Copy **one prompt at a time**. Review each deliverable before issuing the next prompt. Each block can start a fresh session. The scientific record carries the argument across sessions.

[Paperman V](paperman-uniformity.tex) ([PDF](paperman-uniformity.pdf)) is the accepted expert note, the first of the [four manuscript stages](../.agents/skills/tcs-writer/tcs-writing/references/STAGES.md). The five requests below cover the three remaining stages and two separate reviews. The [project brief](../clean-14/PROJECT-BRIEF.md) identifies the protected sources, reader and mathematical scope.

| Request | Result in `clean-14/` |
| --- | --- |
| 1. Structure the note | `structured.tex` and `structured.pdf` |
| 2. Audit the structured note | Independent findings and proof obligations in `reviews/` and `science/` |
| 3. Complete the proof | `proof.tex` and `proof.pdf` |
| 4. Write the paper | `main.tex` and `main.pdf` |
| 5. Review the full paper | Checked final revision, PDF and review reports |

Use the installed [research profiles](../.codex/agents/tcs-writer/). The architect, scientist, auditor and adversarial reviewer use Astra Max. The simplifier, writer, student, argument reader, precision reader and language editor use Astra Extra High. The copy editor uses Astra High. Mechanical checks use GPT-6.2 Sol Medium. When starting a new session, give the coordinator any decisions you made since the last handoff.

## 1. Structure the note

```text
Use $tcs-writing and $mathematical-structure with the installed research
profiles. Read clean-14/PROJECT-BRIEF.md. This is the explicit request to
produce the structured note. Stop at that stage.

The accepted starting point is clean-13/paperman-uniformity.tex and its
eight-page PDF. Preserve both. Work only under clean-14/. Do not read
src/main-flawed.tex, earlier drafts or the research archive to learn the proof.
Only the scientist may consult an earlier argument for a specific missing
justification. Record the reason and verify its applicability. Never consult
the arXiv version of the flawed manuscript.

Write for an algebraic language theorist who knows the usual background
but has never seen this proof. The reader should be able to reconstruct
the argument from the definitions and formal statements in order.

1. Have the scientist extract the claims, hypotheses, shared witnesses,
   applications and dependencies. Start a versioned scientific record
   under clean-14/science/. Link each claim to its proof or identify the
   missing justification.
2. Use both the architect and simplifier briefs. Give an independent
   architect only the headings, definitions, proposed statements,
   dependencies and central ideas. Obtain a reconstruction before showing
   the proofs. Separately, have the simplifier identify unnecessary names,
   generality and changes of viewpoint. Compare both accounts with the
   actual argument before writing.
3. Have one writer produce clean-14/structured.tex. Preserve the order,
   notation, objects and arguments wherever possible. Make types, scopes
   and quantifiers explicit. Use theorem, lemma and proof environments.
   Distinguish definitions, propositions, examples, corollaries and remarks
   where useful. Keep local choices in prose. Label sketches and distinguish
   routine omissions from genuine gaps.
4. Have the scientist check preservation and an independent reviewer assess
   the resulting structure. Resolve supported objections and recheck the
   revised passages. Save versioned reports under clean-14/reviews/.

Defer background, an expanded introduction, related work and pedagogical
explanations. Report any proposed change to the mathematics before pursuing
it. Do not launch a new proof search.

Build structured.pdf with latexmk, check references and link both files.
Compare mathematics, exposition and length with Paperman V separately.
Identify new terminology, changes of order and open proof obligations.
Stop for my assessment before the independent proof audit.
```

## 2. Audit the structured note

```text
Use $tcs-writing and $mathematical-structure with the installed research
profiles. Read clean-14/PROJECT-BRIEF.md. Audit clean-14/structured.tex
and its PDF. Leave all manuscript sources and PDFs unchanged. Write only
the scientific record and review reports under clean-14/science/ and
clean-14/reviews/. Never consult the arXiv version of the flawed manuscript.

Have the continuing scientist recover the indexed arguments and prepare
the exact statements, definitions and hypotheses of the pivotal claims.
Give an independent auditor only these materials and agreed prerequisites
at first. Withhold the proposed proofs, previous verdicts and private
explanations. Obtain an independent proof attempt or counterexample before
revealing each argument. Preserve the first assessment. Use separate
contexts if reading one proof would give away another.

Check in particular
- shared profinite witnesses and the distinction between input trees and
  recursive trees,
- the passage from tuples at a prescribed root to finite computable sets,
- exactly what level-one insertion preserves and what each separation
  procedure decides,
- the direction of the recursive comparison and termination of every call,
- the multiplicity bound and simultaneous attainment through limits,
- where finite idempotent index is used and which effective data are
  required when the alphabet or base varies.

Have the auditor compare the proposed proofs with the independent attempts.
Have the scientist trace each issue through its dependent claims and check
the scope against Paperman V. Report the first unsupported implication in
each disputed argument. Distinguish an omitted routine step, a missing
explanation, an open mathematical gap and a refuted claim. Treat a timeout
as inconclusive. Record evidence and the exact revision examined.

Return a linked audit report and an ordered list of obligations for the
complete proof. Stop without rewriting the manuscript or starting the
next stage.
```

## 3. Complete the proof

```text
Use $tcs-writing with the installed research profiles. Read
clean-14/PROJECT-BRIEF.md, the accepted structured.tex and its PDF in
clean-14/, the scientific record and the independent audit. Write
clean-14/proof.tex for a researcher in algebraic language theory.
Preserve all earlier versions. Never consult the arXiv version of the
flawed manuscript.

Have the scientist work through the audit obligations in dependency order.
Supply the deferred arguments and check every implication, both directions
of equivalences, boundary cases, witness dependencies, examples and
external results against their precise hypotheses. Verify the algorithm,
termination, attainment, the two separation assumptions, uniformity and
each application. Record exactly where each nonstandard hypothesis enters.

Keep the agreed structure and notation. Have one writer integrate the
verified arguments. Use a developmental student to compare explanations
of difficult steps. If a substantive change is needed, use
$mathematical-structure with both the architect and simplifier briefs.
Obtain an independent challenge to any new pivotal claim before adopting
its proof. Report any required change to the main result or construction
to me before proceeding with that change.

Defer the full introduction, general background and pedagogical expansion.
Have the scientist and reviewer check the implemented proof. Update
clean-14/science/ and clean-14/reviews/. Keep any unresolved gap explicit
and identify the conclusions it affects. A substantive gap prevents
calling the proof complete.

Build clean-14/proof.pdf with latexmk and verify the references. Link the
source, PDF and review findings. Compare mathematics, exposition and length
with the structured note. Stop before writing the full paper.
```

## 4. Write the full paper

```text
Use $tcs-writing and $mathematical-exposition with the installed research
profiles. Read clean-14/PROJECT-BRIEF.md and the accepted clean-14/proof.tex
and PDF. Have the scientist recover the current scientific record and check
for outstanding dependencies before presenting the theorem as established.
Write clean-14/main.tex. Preserve all earlier versions.

Write for a first-year TCS doctoral student with the prerequisites in the
brief. Develop the motivation, introduction, related work, background,
overview, examples and applications around the verified proof. Keep the
transfer theorem central. Make the table of contents and overview reveal
how the algorithm and proof fit together. Distinguish fixed-base uniformity
from the effective requirements for varying bases.

Use src/main-flawed.tex only for the authors' voice and compatible notation.
Never consult its arXiv version. Preserve the verified mathematics and
terminology. Introduce specialist concepts before use, distinguish words
from profinite words and prefer direct mathematical reasons to a sequence
of rhetorical questions. Keep the research history out of the paper.

1. Have one writer integrate the text. Use a developmental student to
   compare explanations. Have the scientist check changes of meaning,
   citations, examples and claims in the introduction.
2. Give the argument and precision readers the same complete draft in
   independent contexts. Collect both readings before sharing findings.
   Resolve objections with the writer and scientist. Check the actual
   changes with the relevant readers.
3. Have the language editor read the revised manuscript in a fresh context
   with the audience, confirmed preferences and representative passages
   from the authors' writing. Withhold earlier verdicts. Have the writer
   apply accepted repairs and the editor recheck them in context.

Build clean-14/main.pdf with latexmk, resolve references and bibliography,
and update the scientific record and review reports under clean-14/.
Link the source and PDF. Compare mathematics, exposition and length with
the complete proof. Stop for my assessment before final independent review.
```

## 5. Review and finalize the paper

```text
Use $tcs-writing, $mathematical-exposition and $mathematical-typesetting
with the installed research profiles. Read clean-14/PROJECT-BRIEF.md.
Review and finalize clean-14/main.tex and main.pdf. Preserve a recoverable
copy of the starting revision under clean-14/ and leave earlier stages
untouched. Never consult the arXiv version of the flawed manuscript.

Identify the exact source and PDF under review. Use separate contexts.
Collect independent findings before sharing reports.

- Have the scientist verify the final claims against the durable arguments,
  examples and sources. Independently audit any new pivotal implication.
- Have the adversarial reviewer assess the actual manuscript before seeing
  earlier objections or verdicts.
- Give a fresh student only the reading instructions, stage, agreed
  audience and prerequisites, and the complete identified manuscript.
  Withhold the project brief, this prompt, earlier drafts, scientific
  record and private explanations. Require a sequential reading.
- Obtain independent argument and precision readings of the full paper.
  Check that the introduction and overview promise exactly what the
  results and proofs establish.

Have one writer implement supported repairs. Refer changes of meaning
to the scientist. Recheck affected dependencies and examples. Apply the
student scope rule. Use the same student for minor repairs in context
and a fresh complete reading for substantive or cumulative changes.

After scientific and narrative checks, obtain an independent language
review. Recheck accepted wording before the copy editor inspects the
rendered pages. Correct layout within the agreed format. Rebuild with
latexmk, verify references and bibliography, and inspect the final PDF
after reflow. Keep the manuscript and all records under clean-14/.

Return links to the final source, PDF and reports. Identify what each role
actually checked, the versions covered, the changes since the starting
revision and any unresolved objections. Distinguish full readings from
focused rechecks. Stop after the final assessment. Do not submit or publish.
```
