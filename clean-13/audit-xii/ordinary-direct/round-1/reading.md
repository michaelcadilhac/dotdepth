# First readings of the integration

[TeX f449917d](paperman-xii.tex) · [PDF cfafe0a3](paperman-xii.pdf) · [Restricted extract](statements.txt)

The accounts below summarize the separate readings. The audience, stage and scope are in the [brief](../PROJECT-BRIEF.md). No first reader was asked to favor one result. The independent student read only the current manuscript and the role, writing and stage instructions.

## Student

The student read all 15 pages of the first integration and sent five separate reconstructions before opening the respective proofs. The lines below refer to this source. The later proofs confirmed the initial algorithm in each case.

| Stop before proof | What the student could reconstruct |
| --- | --- |
| [427](paperman-xii.tex#L427) | Normalize once, reduce each full map and try all lifts. Enumerate every allowable premise and middle. At level one the negative answer to separation in the order premise, comparison licenses the entire premise language. At higher levels join only a copy of the premise and ask for nonemptiness. In the unary parity monoid with trivial base, the all-identity premise on a level-one star gives the even words. A singleton middle with the nonidentity value gives odd words. Their inseparability permits the empty word for the edge with the two distinct labels. The student flagged the pending justification for using all premise words. |
| [529](paperman-xii.tex#L529) | Keep the full map after a successful lift, including repeated leaves discarded by reduction. In the parity example the two identical leaves can both be restored. The proof of the ordinary theorem supplies the two different roots and verifies that the second root's power preserves agreement with the first. |
| [554](paperman-xii.tex#L554) | For a two-vertex block and $n=1$, take the path $a,b,a,b$. Higher branches recur at each occurrence. Two outgoing branches of the same level can become identical siblings at the terminal vertex. Reduce again under the product morphism. |
| [586](paperman-xii.tex#L586) | With no permitted pairs only diagonal products occur. With just the parity example's pair, only the premise recurses. The language for the distinct labels contains the even words. This alone proves no acceptance claim. |
| [633](paperman-xii.tex#L633) | Upon traversal success, check every pair at each possible image, then the input separately with the same finite set. The student tested both images of a bidirected block carrying the nonidentity parity value and obtained an input witness using the identity replacement. |

The student could justify the two different premise roots, the product of single-branch factors, the maximal failure and the status of the finite bound. Acceptance was withheld pending reminders for symbols returning after a column at lines 235, 271–283, 440, 672 and 734. The student requested no extra example or general background.

## Architecture

A fresh `tcs_argument` received the [extract](statements.txt) only. This contains the headings, setup, definitions, statements, algorithms and proof titles in order, excluding proof bodies. The reviewer recovered both decisions, the distinction between the two calls to compute the ordinary language and the premise-only call for allowed pairs, and why a sufficient family would imply termination without a computed bound. They identified the need to license every premise word and anticipated a stronger induction over the closure in §8.

After returning this reconstruction the reader checked the proofs and [inventory](../inventory.md). The proof supplies the two distinct premise witnesses, the restoration of lower copies and the stronger induction with simultaneous recovery. The singleton-root invariance used in generation is in the proof of Lemma 4.2 and explicitly cited. No cycle or missing theorem was identified. The reader suggested citing Corollary 4.7 when justifying the reduced traversal test, correcting the description of reset in the inventory and giving the final applications their own heading.

## Progression

A separate fresh `tcs_argument` read the headings and then the full source and all rendered pages. Both procedures were reconstructible. The reader wanted the distinction between an arbitrary premise word and a separate comparison witness next to the test at line 425, the check on the chosen set at line 636, and a reason at line 688 for replacing a whole level together. The explanation of the second copy in the comparison, the reduction of each traversal and the successive choice of right and left copies should remain. Two broader suggestions about the illustration of lifting in §2 and the order of §5 fall outside the present change of algorithm.

## Precision

The independent `tcs_precision` read §§1–5 as dependencies and checked §§6–8 through the final applications, including all pages. The essential qualifications concern the choice of $z$ above a fixed $h$, the hypothesis on the set of pairs at the start of §8.5, and the particular maps constructed in the branch lemma. Two maps with identical projections can have different costs. The [scientific check](../science.md#first-integrated-check) gives concrete examples. The reader also distinguished setwise equality of classes in cut lifting from quotient multiplication, the separation input from the finiteness assumption, and the number of leaves from their level in the covering application. The reader found no missing algorithmic operation.

## Mathematical checks

Both auditors attempted the claims before the new proof was disclosed. See [independence and first attempts](../first-attempt.md), including the status-tool disclosure and the additional fresh audit. The first auditor checked the revised source, found no missing mathematical argument and recommended qualifying the joining level, the hypothesis on the set of pairs and the domain of the generator comparison lemma. The second independent auditor checked the same proof and all 15 rendered pages. The reviewer verified the two strict decreases, the preservation of arbitrary-context agreement, the two premise witnesses, reduction of traversals, leastness of the languages for allowed pairs, and the rank and common-root construction with unrestricted ordinary sources. In compression a positive root can map to a descendant at the same level. The attaching edge still maps to a path since the levels are nondecreasing. No additional induction or algorithmic input was needed. The second auditor independently flagged the joining level.

The [scientist](../science.md#first-integrated-check) checked the actual derivation and the inventory against the continuous record. The bounds in §6.3, the hypotheses at the start of §8.5 and the comparison-generation lemma, and the choice of maps used in the rank proof all merit explicit scope restrictions. The reviewed procedures themselves use the right choices.
