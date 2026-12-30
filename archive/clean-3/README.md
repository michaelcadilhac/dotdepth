# Separation in the Alternation Hierarchy of First-Order Logic on Words

[Full paper](main.pdf) · [Logic only](logic-only.pdf) · [LaTeX](main.tex)

For a given number of quantifier blocks, can one sentence separate two regular languages of nonempty words? The paper gives a decision procedure and constructs such a sentence whenever one exists.

## How to read the proof

Fix a morphism $\mu$ onto a finite monoid $M$. A pair $(s,F)$ belongs to $\mathcal T$ if a single profinite word of image $s$ has words above it with every image in $F$. The first word must stay the same as the requested image varies. Example 2 shows what goes wrong when the first word is allowed to vary.

* **Sections 1–2** give the question, the example and the characterization by insertion at a word. Theorem 3 asks for one language $B_m$ per image $m$. Each $B_m$ avoids the preimage of $m$. For every absent pair $(s,F)$, the languages indexed by $F$ must together cover the preimage of $s$. Equation (5) says exactly what this requires at a word $w$. All images $m$ for which $w\notin B_m$ must occur above one word of image $\mu(w)$. For $aaa$ in Example 35, that witness is $aa$.
* **Sections 3–4** use factorization forests to cover words with finitely many languages. A bound on rounds and a compactness argument explain why, after projection to $M$, the finite computation eventually gives exactly $\mathcal T$. This proves the characterization at a word. It leaves open how to recognize a successful finite stage.
* **Sections 5–7** compute which pairs occur, independently of the finite stages. To reverse an inequality at the next alternation we need the earlier information at the very same word. Section 5 introduces relations where this first becomes necessary. Theorem 24 identifies the least relation stable under insertion on the added coordinate before bounding the number of rounds. To retain a value of $R$ at a word while collecting values of $T$ above it, Section 6.4 copies the outer rounds of $R$ and returns to the new coordinate after each copy. Section 7 proves termination.
* **Section 8** uses the computed $\mathcal T$ to stop the finite construction. Algorithm 1 obtains the $B_m$ directly from the forest languages. Intersecting the $B_m$ for images of the second input gives a separator whenever possible. Example 35 finishes the calculation of Example 2. Proposition 37 gives the translation into a single sentence and Remark 38 treats inputs containing the empty word.
* **Sections 9–10** give the extension to bases of group languages and finite enrichments, and the open questions. The extension uses separation of the empty word and a finite description of a restricted preorder.

The [preceding version](../clean-2/README.md) contains a separate theorem on finite relational expansions. Here the finite morphism records the images needed for the proof. Its projection to $M$ is just the first coordinate. See [what changed and why](records/revisions.md) for the scope of this simplification.

## Build and checks

Run `./build.sh` here with latexmk, pdfLaTeX and Biber. Both editions use the bundled [LIPIcs class](lipics-v2021.cls). The short edition stops after Section 8 and includes its own bibliography. The contents are on page 2.

The [second narrative pass](records/revisions.md#second-narrative-pass) explains how the pointwise criterion, the least relation and the worked calculations fit together. Run `python3 records/check-family.py` to check the simultaneous cover and separator claims for the eight-element example.

The [brief](brief.md), [proof record](records/science.md), [revision log](records/revisions.md) and [reader reports](reviews/) document the review under [CHARLES.md](../../CHARLES.md), the [student instructions](harness/STUDENT.md) and the [narrative review](../../.agents/skills/tcs-writer/mathematical-exposition/SKILL.md). The [checksums](records/current.sha256) identify the delivered copies. Rebuilding can change PDF timestamps.
