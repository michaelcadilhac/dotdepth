---
name: paper-narrative-review
description: Revise a mathematical paper with independent James and joint Blondin–Pérez readings of its argument, then check the exact prose and rendered proofs. Use for a whole-manuscript exposition pass or an introduction whose story must carry through the proofs.
---

# Review a mathematical paper from the reader’s side

Read the current paper, its bibliography, its project brief and any coauthor decisions. Establish the intended reader, the source to edit, and the claims the paper promises. Build the baseline in the paper’s own format. Carry over the review method across repositories. Take notation, voice, proof placement, page allowance and publication instructions from the destination project.

## Two independent readings

Give each reviewer the complete manuscript, including proofs, examples, captions and appendices. Ask them to read it in order before comparing findings. The names below identify editorial briefs.

- **James** reads for the shape of the argument. At what sentence does the reader first know why the problem matters? What was known, what obstacle remains, and what representation makes the next proof possible? Flag an abrupt question, an example whose purpose arrives too late, or a lemma whose conclusion is needed before its meaning is clear. Identify the first place the reader loses the thread and propose the smallest repair.
- **Joint Blondin–Pérez** reads for precision and economy. For each main statement, identify the input, hypotheses, conclusion and witnesses. Track which choices must work simultaneously, in which direction an implication is used, and which representation is charged in a complexity bound. Check attribution against the closest statement actually used. Test proposed simplifications on a worked example. Respect the current authors’ terminology. Use the author’s chosen writing sample to calibrate how the introduction moves from the model to the open question and then to the contribution. Give both readers the actual introduction. For Cadilhac and Pérez, one such sample is their discounted-sum paper with van den Bogaard, [*The Impatient May Use Limited Optimism to Minimize Regret*](https://arxiv.org/abs/1811.07146).

Ask each reviewer for a source location, the consequence for the reader, and proposed wording. Distinguish an error in the argument from a missing sentence that would explain it. Preserve disagreements until the proof or source resolves them. If only a single reading is available, describe it as such.

## Revise and read again

Start with the opening and the transitions on which the later proofs depend. Put the reader in a position to ask the paper’s question. A concrete failure, a gap between two known bounds, or a small example can do this. Keep a rhetorical question when the preceding text makes it natural and the next argument answers it. Introduce a gadget where the reader can see what must be represented or tested. When the same proof occurs in the introduction, overview and body, give each occurrence a distinct job and keep the full argument at an identifiable location.

Write short statements that still bind their variables and delimit their claims. Check both directions after moving or shortening a proof. Follow every reference to moved material, including references in prose such as “the preceding example.” Give readers one calculation they can follow through the definitions. Prefer a verified source and a precise locator where a borrowed result enters. Keep US English in manuscript prose unless the authors specify otherwise.

Return the revised manuscript to both reviewers. Use a fresh first-year reader for unresolved dependencies when the project calls for one. Give that reader the draft without the previous diagnoses. For the Humanizer pass, read the final wording in context and check antecedents, suppressed hypotheses, old examples, and attributions against the text just reviewed. Use the repository’s full Humanizer brief when available.

## Check the rendered result

Build the exact revision with its bibliography and cross-references resolved. Compare theorem and proof coverage and check the worked numbers. Give the Knuth reviewer the rendered pages where statements, displays, figures and examples cross a break. For space, first address widows, short final lines and repeated explanations. Keep proof steps and assumptions intact. Verify the last body page against the project’s budget. Report the revisions and checks actually completed. Commit and push when the author has requested publication.
