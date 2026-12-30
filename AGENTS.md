# Authorial conventions for this project

## Voice of the paper

Use the abstract, opening example and preliminaries of `src/main-flawed.tex` as the authors’ style sample. Take the mathematical claims, hypotheses and proofs from the current paper and its project brief. The [guide to the authors’ voice](clean-14/PROJECT-BRIEF.md#voice-of-the-paper) applies throughout the manuscript.

Write for a colleague versed in automata and logic who is encountering this proof for the first time. Lead with what we prove and what it lets us decide. Let an example pose the next question. Use the standard vocabulary of formal languages and a short formula when it makes the assertion easier to read. In a proof, give the reason for the next choice and say which earlier choices it must respect. Cut repeated announcements and explanations of familiar material. Keep the steps that justify the mathematics.

## Profinite words

When writing or revising the dot-depth paper, assume no background in topology. The authors want the elementary treatment of profinite words illustrated around line 424 of `src/main-flawed.tex`. Use that passage for voice and prerequisites only. Follow the current manuscript's project brief for the mathematics and the permitted sources.

Develop convergence through eventual agreement under each morphism into a finite monoid. Use sequences of words and profinite words, simultaneous subsequence extraction, continuity as preservation of limits, closure by limits of sequences, and regular languages recognized by finite monoids. A presentation by finite coordinates is welcome.

Give the actual sequence or finite-test argument wherever the proof needs one. Avoid general topological vocabulary and prerequisites, including open sets, clopen sets, open covers, Hausdorff or metrizable spaces and general compactness arguments. This applies throughout the paper, including the introduction and proofs. Keep profinite machinery out of the abstract.

This is a standing preference of this project's authors for subsequent versions and writing sessions. Keep it local to this repository. Leave the general-purpose TCS-writing framework unchanged.

## Using tcs-writer

Run `git submodule update --init --recursive -- tools/tcs-writer` from the repository root after cloning or pulling a new framework revision. The two links under `.agents/skills/` and `.codex/agents/` expose the pinned skills and research profiles. Fork the conversation or start a new one after changes to profile names, descriptions or paths.

When using tcs-writer, follow the [assignment table](.agents/skills/tcs-writer/tcs-writing/references/ROUTING.md) and use the installed skills and named agent profiles exactly as configured. Report the profiles actually instantiated and any substitutions. Do not silently substitute generic agents or simulate independent reviews.
