# Paperman X · Project brief and review record

## Scope

The deliverable is an expert note for an algebraic language theorist familiar with separation, polynomial closure, finite monoids and factorization forests. The note uses the finite-morphism and sequence conventions of this project. It keeps the shared definitions and attainment proof, and gives the ordinary-tree decision procedure before introducing the extra work for bidirected trees. Preserve the theorem on all projected realizations, both separation results, covering, the choices of oracle and the uniformity qualifications.

The protected baseline is the working [Paperman IX source](../paperman-ix.tex) and [PDF](../paperman-ix.pdf), including the final clarifications in §§3 and 6. The [IX review record](../audit-ix/proof-check.md) supplies the earlier arguments. No earlier note, archived version or full paper is an editing target.

| Baseline | SHA-256 |
| --- | --- |
| IX TeX | `b55438cee5eb71c5644794d03563d7f01a10463de01d300ae030779bdfef0e0f` |
| IX PDF | `4aff78721d2260d73482e93da709b2e4e38f849bf18ab67c8803ea87d8a3fd2c` |

## Review scope

Use the installed TCS-writer profiles. Check the statement order, the new finite decision procedure, the extension of the tests and the resulting stopping argument. Read for mathematical precision, language and progression at expert-note density. Keep the existing typography, with no hard page limit. Compare the final renderings in two independent readings with neutral identifiers. This is an assessment of the notes as arguments and as a basis for expansion.

## Review history

The coordinator gave each worker the corresponding installed brief and model settings in a separate context. The client launches agents by task name, so these are the roles assigned through prompts. The project skills matched the local TCS-writer checkout at `1ce7bdb`. The assignments used the research profile.

| Assignment | Model and effort | Scope |
| --- | --- | --- |
| Scientist, proof auditor, referee | GPT-6.3 Astra Max | Continuing scientific record, independent verification of changed proof, independent complete expert-note assessment |
| Writer, argument readers, precision reader, student readers, language editor | GPT-6.3 Astra Extra High | Manuscript, statement order, progression, notation, specialist reading, authorial idiom and the final independent comparisons |
| Build | GPT-6.2 Sol Medium | LaTeX, logs and PDF checks |

- The architecture reader saw the statements and dependencies alone. The reader identified the need to distinguish simultaneous witnesses on one tree from separate realizations of successive traversals. This distinction separates the ordinary decision from the compression argument.
- The scientist treated IX as the baseline. The independent proof auditor reconstructed the finite test, threshold recursion and extension before seeing X. See the [scientific record](proof-check.md) for the mathematics.
- The auditor read the changed §§4–7 in draft `2570e327` and checked the resulting corrections in `80550076`. The dependency calculation includes every replacement and the rank recursion includes the corresponding composite maps. The size bound concerns root branches. The referee read the whole note during the transition from `80550076` to `95af1ce7`, accepted the argument for the expert audience and requested a check on the frozen text. The referee treated group separation as an external input.
- The scientist and progression reader checked `95af1ce7`. The progression reader found that the reason to keep a second copy of a vertex in a comparison became apparent only in §5. The precision reading flagged the order of restriction to the first finitely many languages in §3 and the underlying tree of a labelling in §4.
- The student read all eight rendered pages of `95af1ce7` and reconstructed the threshold and both cases of the compression proof. The reader asked for local reminders of the base quotient, the higher branches retained at a vertex, the premise and middle of an actual merge, and the recognizing morphism.
- The language editor read `95af1ce7` against the author samples. The requested changes named the flanks at the rule, distinguished languages from merge tests and replaced vague descriptions of finite parameters.
- The coordinator checked the comparison with the polynomially closed pseudovariety result of [Almeida, Klíma and Kunc, Theorem 3.1 and Corollary 3.2](https://arxiv.org/pdf/1601.08237#page=7). The note supplies its own fixed-alphabet argument. For the group application, [Place and Zeitoun, §IV](https://arxiv.org/pdf/2205.01632#page=5) supplies the decision procedure assumed at the base.

## Frozen expert note

[Source](../paperman-x.tex) · [PDF](../paperman-x.pdf) · [Scientific record](proof-check.md#final-check)

| Artifact | SHA-256 |
| --- | --- |
| TeX | `bb9d9e00f083b98dce9e77834c0a40d3ed1bda30eab3c5a2d92c788a33e25585` |
| PDF | `10ffd8a199a7b79179aa47a9730d3c0d5ac337fb1cd36b7041718fb59d0f6d0b` |

The scientist and proof auditor checked the final changes, including the finite language intersections, the scope of the joint induction and the two termination arguments. The referee reread the entire frozen note and accepted it at the expert-note stage. The original student checked the changes and reflow over eight rendered pages and accepted the revision. The progression reader confirmed that a map can stay at a vertex, explaining the extra copy, and that the new branch in a higher test may contain the whole premise. The precision and language readers checked the resulting passages and reported no remaining issues.

The ordinary decision procedure ends on page 6. Its separation corollary opens page 7. Sections 6–7 then handle the quantifier over all ordinary maps, replacements and compression. The general algorithm enlarges the set of dependencies before testing survival to stabilization. The shared proof of attainment and the rank induction each occur once.

The build used `latexmk -norc -pdf -outdir=build -interaction=nonstopmode -halt-on-error -file-line-error paperman-x.tex` from `clean-13`. The final LaTeX log has no warnings, unresolved references or box diagnostics. The PDF passed `qpdf --check`. Both notes have eight pages with matching typography. TeXcount reported 4,171 text words for IX and 4,549 for X, an increase of 378 words (9.1%). Its installed Perl script emitted two precedence notices on both inputs. A separate typesetting review was outside the assignment. Checksums matched both IX files and the archived revisions.

## Blind comparison

Two fresh readers received different pairs of neutral identifiers in opposite reading orders. Each read both versions under the expert-note criteria without drafting history, scientific records, other reviewers’ assessments or chronology. The comparison sources omitted the note numbers in the headers and PDF titles. Both copies were rebuilt with the same date. The extracted body text on each page matched the corresponding delivered PDF after ignoring whitespace and the running header.

The verdicts were collected independently before decoding and comparing the answers. Neither reviewer received the other’s verdict.

| Reader | First | Second | Preferred expert note | Recommended basis for a full paper |
| --- | --- | --- | --- | --- |
| Student | Linden (IX) | Willow (X) | X | X |
| Argument reviewer | Topaz (X) | Quartz (IX) | X | X |

**Student.** The ordinary algorithm could be reconstructed from the smaller maps and the identity threshold. The reader could then explain why the traversal family calls for one finite set valid for every round. The map that collapses two successive vertices explains the extra copy in the comparison. IX has the advantage of a single test. In X the explicit composition in §6 keeps the cost of learning the second test small. For a full paper the student would illustrate that collapse and give the two successive limits in §3 particular care.

**Argument reviewer.** The reader preferred seeing the costs in the rank proof before invoking the inequalities for replacement. The fact that a new branch can contain the entire premise explains exactly which tests change. IX offers one definitive test and a useful implication diagram. For expansion the reader would retain X’s order and bring back the diagram from IX when the finite-set objective appears.

These suggestions concern future expansion. The comparison was made on the frozen expert notes and led to no post-comparison edits.
