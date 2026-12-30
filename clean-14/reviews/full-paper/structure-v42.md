# Reading the preliminaries and finding the proofs

The starting point is [v41](../../versions/v41/paper.pdf) and [its source](../../versions/v41/paper.tex). The [brief at that point](../../versions/v41/PROJECT-BRIEF.md) and the earlier reviews remain in that archive. The full paper is for a first-year TCS doctoral student familiar with automata and logic. The authors asked that proofs of standard results offered for this reader appear in an appendix.

## The authors' presentation

The [sample](../../../src/main-flawed.tex) supplied the voice and the order in which to explain the objects. Its opening example decodes a logical fragment. Its preliminaries start with the languages to be separated, explain a relation by the possible images of one element, and introduce limits by asking what finite morphisms see. Later the sample returns to sets of words with fixed images. These are choices about exposition. The mathematical basis remains the accepted work in this directory.

Apply those choices in seven places.

1. Read the first formula as a sentence of a specified fragment, explain the order predicate and the meaning of membership for a language, and give a separator in the reverse direction. Explain what it means to pass a test.
2. Begin §2 with languages, separation and the levels. Introduce monoids by letting a word act on all states of an automaton.
3. Return to the factorial sequence once the reader can distinguish its limit from each finite word.
4. Display the extension of a morphism as a limit. Explain why the chosen sequence makes no difference before reusing the letter for the morphism.
5. In §3 fix a morphism and two of its elements. Apply the result on pairs to their two inverse images before asking for shared witnesses.
6. Interpret idempotence in the base by comparing a word with its square on the base languages. Give the connection to the finite-word condition where it is proved.
7. Explain a relational morphism first by the set of possible images of each element. Recover the graph description and its projection requirement.

## Decisions before editing

The architect reconstructed the argument from headings, definitions, claims and dependencies with proofs removed, then checked the proposed route against v41. The dual description of the levels and the comparison with the two possible sets of tests were the points that needed inspection. The first uses closure under marked products. The second identifies the possible outputs for a fixed premise, allowing a different middle. Attainment is independent of the computation that uses it.

The scientist checked that each of the seven explanations preserves the domains, directions and quantifiers. In particular, the two languages in the fifth item depend on the chosen morphism. The simplifier mapped uses of results outside §2, including the implication from a finite morphism distinguishing the required idempotent images to finite idempotent index in §7. The architect and simplifier favored keeping the paper's own results together with their proofs.

Give standard material in run-in paragraphs. Put supporting proofs in Appendix A with one entry on the first page and links to the individual parts at their points of use. Number formal statements throughout. Cite a result by number at each substantive invocation. A label by itself, or a reference to a section that contains several different arguments, does not identify the dependency. Ordinary proof headings inherit their statement's identity. Keep the full reasoning for specialized constructions, simultaneous choices and the algorithm in the body.
