# Paperman XII · Decision problem and augmentation

[TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Brief](PROJECT-BRIEF.md) · [Inventory](inventory.md) · [Scientific check](science.md)

The [baseline](baseline/paperman-xii.tex) has source hash prefix c9fc4881 and [PDF](baseline/paperman-xii.pdf) prefix 5b4dc5d3. The change concerns the opening of §6. The two procedures in §§7 and 8 answer the same decision question for different classes of trees.

## Reading and verification

The installed TCS-writer revision was `32a693f`. The named profiles ran without substitutions.

* The continuing `tcs_scientist` checked the statement and the algorithmic inputs before editing. The scientist distinguished the fixed auxiliary morphism from its effective construction for varying bases.
* In a separate context `tcs_argument` reconstructed the order from the statements and dependencies alone. The reader recommended stating the first-coordinate test and the reason that each map stays reduced.
* The sole `tcs_writer` revised the authorized passage and checked its links to normalization, reduction, lifting and both algorithms.
* The `tcs_auditor` independently established the claim before seeing its proof. The initial argument counted acceptance vectors of idempotents for lists of base languages. The manuscript instead counts idempotents in the image of an onto morphism with all element preimages in the base. The auditor checked that these preimages make the induced map on agreement classes well defined. Taking powers gives surjectivity and equal counts give injectivity. The product of the distinguishing syntactic morphisms attains that count. The auditor found the final count argument recoverable without a further reference to condition (*).
* The scientist verified the product-image tests and the role of the two applications of (*) to the factors of a word and their rotations in Lemma 6.9. The only changes to numbered statements beyond Lemma 6.1 are the shifts in §6 numbering.
* A fresh `tcs_student` read all eleven pages of the first pass in order, independently. The student reconstructed the problem for a single reduced map, the finite search on the product image, and the distinction between choosing and computing the extra coordinate. The reader identified the use of (*) in Lemma 6.9, the identity map in §7 and the ordinary traversals and modified tests in §8. There was no missing inference at the expert-note stage. The same student then checked pages 6–11 of the final PDF. The common-root calculation on page 9 provides the detail left to that proof on page 6. No ambiguity arose from the edits or shifted page breaks. No repair is pending.

## Text and build

The first pass had TeX hash prefix 3f4aa180 and PDF prefix 1b3f7aa5. The last two lines of the proof were on page 7. The second pass tightened the wording in lines 350, 353 and 360, leaving the proof and both varying-base alternatives unchanged. The scientist and proof auditor checked these edits too.

The `tcs_build` profile ran the following in the source directory and copied the verified PDF alongside the TeX.

```sh
latexmk -norc -pdf -outdir=build/augmentation-lemma -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex
qpdf --check build/augmentation-lemma/paperman-xii.pdf
```

The final TeX is `f05929ba9124566ad52abc6aeb1450a528027f5e83cf3b7eb138343a4eef8386` and the PDF is `7718c5cb99c2f4b1fac3c0f326500eb103bc0db8268e792879959c972735bd6e`. TeXcount text words went from 5,903 to 5,966. The note remains 11 pages. The lemma and proof fit on page 6 without changes to typography. The final LaTeX pass was clean. The coordinator verified that the diff applies both ways with zero fuzz, all 90 internal PDF links resolve, and the new label for Lemma 6.1 shifts the other §6 results by one. Formal merges through the end of the TeX are byte-identical to the baseline.

