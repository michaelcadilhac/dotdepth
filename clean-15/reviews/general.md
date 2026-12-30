# Arbitrary comparison trees and applications

The architecture reader first reconstructed the dependencies from the [statements](draft-statements.txt). The two searches and the need for a common root were apparent. It remained to explain how the finite comparison set could suffice in the absence of a computed size bound and how the recursion on higher parts could avoid circularity. The [full second pass](../versions/draft/) covered each outside paragraph and formal environment in the following ranges. The downward induction and the finite list at a fixed word supply the respective answers. There was no need to reorder these sections.

| Module, draft lines | Role and action |
| --- | --- |
| introduction 158–167, 169–178, 180–184, 186–195, 197–201, 203–209, 211–212 | Locate known levels, enumerate finite tree shapes, fix the rank convention, explain the shared word, compare computational scope, credit the earlier correction. Clarify the prefix convention and name the earlier stabilization step. |
| arbitrary 3–11, 13–16, 20–26, 28–35 | Give both searches and the root convention. Separate the definition of maps from pullback and composition. |
| 37–56, 58–80, 82–86, 88–118 | Explain the ordinary paths that test both directions, illustrate one traversal, handle repeated subtrees and pass to simultaneous limits. |
| 122–125, 127–134, 136–153, 155–159, 161–182 | Introduce the finite set of pairs, the language rules and the finite automaton. Prove termination and leastness. Specify where monoid states are multiplied. |
| 186–192, 194–198, 200–213, 215–219 | Quantify normalized ordinary sources rooted at zero. Motivate the comparison and explain the choice of the shared vertex and its paths. |
| 223–232, 234–244, 246–255, 259–276, 278–283, 285–290 | Explain why joining can increase size. Define replacements with lexicographic costs. Enumerate only target trees. State the checks, stopping conditions and proof obligations. |
| soundness 3–8, 10–24, 28–36, 38–46, 48–95 | State the aim, quantify the sources, locate the affected children, construct the duplicated maps and account for the remaining branches. Allow shared images. |
| 99–113, 115–155 | Separate paths in the source from costs in the target. Check both strict decreases. |
| 159–175, 176–211, 212–224, 225–240, 241–246 | Preserve all outer contexts, handle the premise and the comparison separately, then assemble one root and apply the result to the traversals. |
| replacement 3–8, 10–15, 19–28, 30–34 | Recall what soundness gives. Explain the proof-only size bound, moves to positive roots and finite test conditions. Specify ordinary edges and generation at the given word. |
| 36–41, 43–48, 50–96 | State the local objective. Use downward induction, removing whole levels to obtain local lists for the higher parts. |
| 100–201, 203–217 | Maximal failure, finite choices of representatives, assembly, induction on size and the return to level zero. At lines 133–135 invoke maximality and the definition of failure directly in place of a citation of the lemma being proved. |
| 221–224, 226–247, 249–299, 301–313 | Generate the joint comparison from one idempotent. Choose the finite set and prove persistence for bounded targets. Reconcile both searches and restore original coordinates. No effective numerical bound is assumed. |
| applications 3–5, 7–28, 32–40, 42–52, 54–62 | Apply the star construction to both problems. Deduce membership by testing against the complement and explain the empty word. |
| 66–69, 71–88, 90–129 | Separate enumeration from the argument that the same images work at every finite rank. Explain both prefix conventions. |
| 133–138, 140–147, 149–159, 161–164, 166–175 | Check group hypotheses, obtain separation from covering, add the empty word to the base and distinguish fixed and varying input. Specify both enlarged bases. |

The [developmental student](development.md) independently reconstructed both searches before the proofs, including a unary example. The recursion and compression auditors checked the actual maps, decreases, common source, finite comparison sets and termination argument. The Place comparison received an independent mathematical check as well. The resulting clarifications appear in [v1](../versions/v1/).
