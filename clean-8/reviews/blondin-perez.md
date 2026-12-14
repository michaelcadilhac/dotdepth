# Joint Blondin–Pérez reading of clean-8

**Approve B. A for precision, A for mathematical structure and A for economy.** I prefer B to clean-7 Q. The same count explains which insertion inputs can be excluded, why an earlier tuple is available in the induction and how to recover a premise from finite approximations. Section 5 keeps its problems fixed throughout. One integer per set coordinate records the restrictions that arise in the recursion. This supports the stated decision and construction results without a claim about running time.

## Revision A

**A− for precision, A for structure and A for economy.** I found two ambiguities in the account of the computation. Both formal statements were correct.

* Page 6, lines 442–446. The two monoids alone do not specify which tuples are available. In the passage to \(L\times 2^N\), say that we keep the old restrictions and allow every idempotent input set on the new coordinate. The latter condition matters for Theorem 21.
* Page 14, lines 1045–1046. Remembering which insertions gave the values suggests storing derivations. Write “We must remember which insertions are allowed in each problem.”

The opening follows the local original paper's progression from a concrete choice to a decision problem. The example of \(a\) and \(ab\) fixes the direction of separation before Theorem 1. Example 2 explains the quantifier order in (2), and Example 28 returns to the same monoid to show why the output takes subsets separately. The two reversals justify Definition 15 before the algorithm appears. The table on p. 14 lets me trace both occurrences of \(X^-\) more readily than the drawings in Q.

## Checks on the proofs

* **Theorems 1, 3 and 5.** Given \(j>0\) and two automata on nonempty words, we decide separation and search for a sentence after a positive answer. Proposition 29 allows empty factors until the last prenex conversion. With a multiplication table and generating letter images the finite output is \(\mathcal T\). The greatest member theorem holds at every word for any quotienting lattice. It requires no decision procedure for that lattice.
* **Examples 13–14 and Lemmas 16–19.** The deepest product gives \((x^3,\{y^3,f\})\) since \(y^4=f\). Thus one word gives \(x^3\) with \(f\) above it. Both copies of \(X^-\) retain bound 16. Safety counts only the displayed factors and permits arbitrary safe additions at lower levels. Lemma 18 preserves occurrence at equality with the raised bound, while insertion requires strict inequality. Remark 20 bounds simultaneous rounds at all words separately from the recursive computation.
* **Theorem 21.** At a prescribed cut the two pieces need only belong to the original families. This permits the intact insertion on the other copy of the idempotent word. In Lemma 25 both \(t\) and \(t^\omega\) have strictly more right products in \(M_Y\) than the result. In Lemma 26 the count is in \(2^{M_X}\). Fixing the same coarse image throughout the subsequence supplies the contradiction. At the forest leaves the old generator value retains its count at the representative word. The bound in (12) holds throughout the product of preimages, including at the limit where the enlargement agrees with the original family.
* **Theorems 32–34.** The group condition survives repetition of each old insertion at its original word. The comparison uses the two original \(\delta\)-images. The regular languages preserve each syntactic group image, and the output tests ordinary nonemptiness before projection and taking subsets. Example 35 gives \(011\) and \(000\), confirming the need for the forward comparison.

## Revision B and verification

The [B changes](../records/b.patch) resolve both concerns. Page 6 identifies the lower and upper tuples and specifies both permissions. Page 14 distinguishes the allowed inputs and asks for \(t\) before powering. The sum on p. 15 reads correctly, and the question preceding Example 28 now fits on p. 24. No further repair recommended.

I read the complete [A source](../records/a.sha256) in order, checked the bibliography and inspected the full and logical editions, sharing identical pages. I verified both manifests and compared the PDF text and renderings. Only pp. 6, 14–15 and 24–25 changed in [B](../records/b.sha256), identically in both editions. I checked Pin’s Theorem 4.1(3) in the local survey. I did not consult external texts.

I reran the [finite checks](../records/check-examples.py). All passed, including 1,239 bound pairs and the 119 occurrences giving 430 output pairs. Independently, for \(C_4\) at level one I obtained \(c(\{1\})=16\), \(c(\{1,g^2\})=4\) and \(c(M)=2\). At \(\varepsilon\) the middle set still occurs with bound 4 by insertion from \(\{1\}\). At bound 16 only \(\{1\}\) remains. This tests both the equality case and the need to specify the new coordinate's initial bound.

## Local recheck through E

**Approve E. A for precision, mathematical structure and economy.** I checked the C–E changes against B, verified the [E manifest](../records/e.sha256) and inspected pp. 1, 7, 14, 19 and 24 in both editions. No other pages changed.

Page 7 now keeps both matching blocks and replaces only a nonempty intervening product by the whole preimage of \(e\). This agrees with p. 24, where adjacent blocks give \(F^2=F\). The length estimate closes the induction on forest height. Passing to the limit and recovering equality at the chosen word proves the step in the descending induction on \(d\), the number of right products in \(M_Y\). Both transitions are explicit. No further repair recommended.

## Focused recheck of F

**Approve F. A for precision, mathematical structure and economy.** I verified the [F manifest](../records/f.sha256) and checked the two reminders in context. On p. 23 both editions identify \(D_X(u)\) as the values of \(X\) above \(u\) and require this whole set with each old tuple at \(u\). On p. 28 the full edition identifies \(c(t_k)\) as the count for the input set on coordinate \(k\). The test in (14) retains the condition on the first word. Both reminders are accurate and concise.
