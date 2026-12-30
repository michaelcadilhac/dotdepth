# Structural review of the opening and preliminaries

The fresh architecture reader received [the statement extract](front-statements.txt) for the [front snapshot](../versions/front/) first. They identified the two separation questions, the shared left witness for covering, the reversed comparison required to insert a word, the class equality required to cut many words, and how the repeated factor with an idempotent limit confronts a failure of inclusion. They reserved judgment on the two algorithms and the purposes of the finite monoid and two set-valued functions before reading the proofs. On the full second pass, the opening of §4 explained the finite component and the inclusion. The second reader was the developmental student, with [separate feedback](development.md). The table condenses the architecture reader's paragraph and environment record against the frozen sources. Keep the indicated passages for these functions, with local changes indicated.

| File and lines | Roles and decisions |
| --- | --- |
| paper 1–43, 44–68, 70–94 | Metadata and title, logical promise and input parameter, transfer via polynomial closure, consequences, navigation. Retain the order. Repair the LIPIcs command clash. |
| introduction 3–21, 23–34, 36–41 | Prefix example, smaller block bound and lower bound, general problem. Clarify the nonempty word convention. |
| 43–54, 56–66, 68–79, 81–90 | Separation and membership, covering with separate avoided sets, marks as witnesses, class operations and quotients. Keep the connection to the example. |
| 92–111, 113–122 | Iteration and correspondence, syntax and the empty-word exception. Give the syntax its own paragraph. |
| 124–139, 141–146, 148–155 | Finite index on words with examples, theorem and scope of consequences. |
| 158–166, 168–174 | Prior use of shared words and prior algorithms. |
| overview 3–11, 13–20, 22–34 | Parity, two criteria and simultaneous limits. Include negative tests in agreement patterns. |
| 36–51, 53–59, 61–68 | Separate pairs can have incompatible roots, even with a common recognizer. Tree projection resolves the issue. |
| 70–75, 77–96, 98–113 | Circularity, merge, bounded doubling. Show the intermediate inequality and what grows. Distinguish failure at a generator from failure at a limit. |
| 115–127, 129–134, 136–145 | Ordinary decision, negative and positive searches. Explain nonemptiness and the role of the oracle. |
| preliminaries 3–5, 7–16, 18–26, 28–34 | Goal, finite representation, automata equivalence, factorial powers. Remove the inadvertent nonempty-alphabet assumption. |
| 36–46, 48–56, 58–107 | Complement description, closure result, attribution and proof by quotients, aligning marks, replacing gaps, concatenation and iteration. |
| 109–114, 116–121, 123–130, 132–140, 142–149, 151–166, 168–178, 180–185 | Every coordinate, enumeration, limits, closure and diagonal arguments, products, powers and recognized languages. Retain the elementary arguments. |
| 187–198, 200–212, 214–221, 223–231 | Order, compatibility, lower levels, idempotent index equivalence. |
| 233–242, 243–262 | Shared tuple criterion. Move finite intersections from 248–254 before the lemma since they recur in cut lifting. |
| 264–270, 272–279, 280–309 | Reverse comparison, base case and replacement of an unmarked copy. |
| 311–318, 320–328, 329–355, 357–359, 361–366, 367–383 | Uniform cuts, maximization and return comparison, two exact-cut uses and common finite tests. Explain the objective before maximizing. |
| factors 3–8, 10–19, 21–30, 32–34 | Product vs. limit question, roles of word and finite value, finite forest input and importance of ends. |
| 36–51, 52–70, 72–74, 76–82, 83–107 | Depth statement and proof on finite images. Equal images to equal factors via bounded blocks and successive limits. |
| 109–122, 124–139, 140–196 | Closed graphs, two exclusions and the fixed approximation followed by increasing precision. Explain why both exclusions matter. |
