# Separation in the Alternation Hierarchy of First-Order Logic on Words

[Full paper](main.pdf) · [Logic only](logic-only.pdf) · [LaTeX](main.tex)

The paper asks whether **one prenex sentence** with a prescribed number of quantifier blocks separates two regular languages of nonempty words. Remark 45 gives the reduction for arbitrary inputs. The proof studies the images that occur above one word. It characterizes the answer as the least relation closed under insertion and compares it with the least stable expansion on a finite refinement.

- **Sections 1–2** state the two characterizations, give the eight-element example and develop the language and profinite prerequisites.
- **Sections 3–5** prove finite completeness, convergence and exactness when the image of the first witness under a finite morphism is prescribed. The eight-element example gives an explicit separator. The length-modulo-four example shows why even a fine refinement can give extra answers at a particular word.
- **Sections 6–8** show why the computation has to retain earlier information at the same word. Two identities reduce this problem to insertions and a terminating recursion.
- **Section 9** constructs one expansion for all pairs recognized by the input morphism at a fixed polynomial level. Proposition 44 shows that restricting $\Sigma_i[<]$ languages over $A^*$ to nonempty words gives exactly the languages defined by a $\Sigma_i[<]$ sentence.
- **Sections 10–11** give the extension to group languages and finite enrichments, and discuss the remaining questions.

Run `./build.sh` in this folder with latexmk, pdfLaTeX and Biber. Both PDFs use the same source and the bundled [LIPIcs document class](lipics-v2021.cls). The contents are on page 2 and the introduction begins on page 3. The shorter version ends after the logical application and includes its own bibliography.

The [mathematical skeleton](../../proof-search/stability-skeleton.md) and [audit](../../proof-search/stability-skeleton-audit.md) precede this draft. See the [writing brief](brief.md), [scientific record](records/science.md) and [review record](records/revisions.md) for the checks that apply to the manuscript itself. The [previous version](../clean-1/README.md) is unchanged.

The [fourth review](records/revisions.md#review-4) introduced the [sentence and column checks](harness/STUDENT.md#check-every-sentence-as-you-reach-it) alongside the [narrative review skill](../../.agents/skills/tcs-writer/mathematical-exposition/SKILL.md), tcs-writer and [CHARLES.md](../../CHARLES.md). A reader should be able to explain the purpose of each sentence upon reaching it. A variable returning after a column away needs a local reminder.

The [fifth review](records/revisions.md#review-5) asks [what each new name distinguishes](harness/STUDENT.md#ask-what-each-new-name-distinguishes). Algorithm 1 now gives the finite family of languages explicitly. Examples 2, 15 and 25 follow the same two words through the proof, from the need for a common first witness to the construction of a separator.

The [sixth review](records/revisions.md#review-6) asks [why a detail is singled out](harness/STUDENT.md#ask-why-a-detail-is-singled-out). The stopping criterion treats all depths together, and the proof introduces the comparison at the empty word where it first computes the supports of letters.

The [seventh review](records/revisions.md#review-7) adopted a single sentence as the definition of a $\Sigma_j[<]$ language.

The [eighth review](records/revisions.md#review-8) moves the logical problem to $A^+$. The algebra uses $\Sigma_i[<]=\operatorname{Pol}(\Pi_{i-1}[<])$ on $A^*$ because two adjacent marks leave an empty word between them. Only the extension to general bases needs the separate notation $\mathcal P_i,\mathcal V_i$. See the [changes to the manuscript](records/review-7-to-8.patch).

The [ninth review](records/revisions.md#review-9) asks the reader to [try each informal description on a concrete example](harness/STUDENT.md#give-a-concrete-example-before-reading-on) before continuing. The introduction now marks the last two letters of $aba$ and identifies the three words $a,\varepsilon,\varepsilon$. The insertion argument shows which old images survive when new ones are added. See the [manuscript changes](records/review-8-to-9.patch).

The [vocabulary revision](records/revisions.md#vocabulary-of-the-original-draft) restores the projection $\eta$ and relational morphism $\rho$ of the original draft. The [student reading log](reviews/student-14.md) and [manuscript changes](records/review-13-to-14.patch) document this pass.

The [notation revision](records/revisions.md#notation-for-quantifier-alternation) uses $\Sigma_i[<]$ for both sentences and languages. Equation (1) and Proposition 44 make the domain explicit. See the [manuscript changes](records/review-14-to-15.patch).
