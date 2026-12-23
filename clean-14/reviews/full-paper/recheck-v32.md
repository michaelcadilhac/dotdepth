# Final checks · full paper v31 and v32

[Full student reading](student-v29.md) · [Adversarial review](readings-v29.md) · [v30 recheck](recheck-v30.md) · [Scientific verification](../../science/paper-v31.md) · [Build and comparison](build-v32.md)

## Scope of the repairs

The [v31 source](../../versions/v31/paper.tex) has SHA-256 cac3d02c619597bf74445d8231293b854752ae13f8c8de21386207a8c1427c8b and the [PDF](../../versions/v31/paper.pdf) has SHA-256 8ea52ad07b21a31fef631e27d234e41c222f929cb0cf7dafe926eb88221a901c. The [v32 source](../../versions/v32/paper.tex) and [rendering](../../versions/v32/paper.pdf) have the [identifiers in the build record](build-v32.md). The four v32 additions are reminders about tuples. Since the isolated reading there has been no change of audience, mathematics or proof order. These revisions qualify for the [focused recheck rule](../../../.agents/skills/tcs-writer/tcs-writing/references/STUDENT.md#choose-the-scope-of-the-reading).

The student had no access to the developing revisions during the independent reading. After that reading the student checked the direct v29–v31 diff and followed all 25 pages of v31. The quotient operation, simultaneous answers to regular tests and automaton output in the abstract were now clear. The student checked the split in the group of order two and the extension of a shortcut against Lemma 4.3. The same tuple at the two roots is explicit before Lemma 1.7. The finite/cofinite base, the set-of-letters morphism and the two inclusions around an idempotent are recalled in §4. Atoms precede the first use in §5. All five barriers were resolved.

The remaining issue was the distance between uses of the tuple monoids after reflow. The student withheld approval of v31 until these reminders were added. The scientist checked their types against Definition 1.3.

| Page | Repair in v32 | Mathematical check |
| --- | --- | --- |
| 8 | Definition 1.5 introduces the displayed operation as a map on tuple monoids. | This is a map on the underlying sets. No assertion that it preserves multiplication is needed. |
| 9 | The opening of §2 identifies \(K_T\) as the tuple monoid. | The product with \(\delta\) is taken before forming this monoid and imposing the bound. |
| 12 | The explanation after Proposition 3.4 explicitly requests a tuple \(t\in K_T\). | The range includes tuples with empty preimage. |
| 17 | After Remark 4.1, \(K=K_S\) is identified as the tuple monoid of \(S\). | Each new position in \(K_T\times K^n\) is a whole tuple of that type. |

## Verdicts

* **Student.** Accepted v32 for the stated reader after checking all four revisions and the next uses on pp. 8, 9, 12 and 17 and following the reflow through pp. 18–25. This verdict comes from an isolated complete reading of v29 and focused checks of v31 and v32. The student suggested that the proof concluding attainment on p. 22 could also call \(m\) a child tuple above \(u\). We retained the direct specialization \(x_1=1,\ y_1=m\). The student found its role clear in that assignment and considered the extra words optional.
* **Scientific author.** Passed v32. The [full v28 check](../../science/paper-v28.md) against the accepted complete proof was followed by scientific checks of [v29](../../science/paper-v29.md), [v30 and v31](../../science/paper-v31.md) and all four additions above with the affected rendering. Both recursive comparisons, the proof of attainment, the applications, and the scope of the conclusion are unchanged.
* **Adversarial reviewer.** Approved v32 after an independent review of all of v29. The reviewer checked v30 and v31 in context including all pages, then the four changes in v32 against Definition 1.3 on pp. 7–9, 12 and 17. No material objection remains.
* **Language editor.** Following a fresh reading of v28 and a v29 recheck, the editor approved the revised v32 passages. The existential choice of a root, the full phrase “finite idempotent index” and the two cases for \(k\) are unambiguous. The editor found the abstract and proof revisions consistent with the authors' style.
* **Argument reader.** The [full v28 reading](readings-v28.md) and rechecks of v29 and v32 found that the overview's two sets and the shortcut calculation now agree with Lemma 4.3 and its applications in Lemmas 4.7–4.8. A change of quantifier rank in prenex conversion does not affect the simultaneous limit, and the empty word is addressed separately.
* **Precision reader.** Following the independent v28 reading, the reader rechecked v29 and the changes from v29 to v32 in context. The two sets of entries and the index condition are distinguished correctly. The abstract, quantifier convention and reminders about quotients, witnesses and neighborhoods agree with the proofs. No material issue remains.

The verdicts concern this manuscript under the stated prerequisites. External dependencies and the limits of source verification are documented in the [source checks](sources-v28.md), [rank convention](ranks-v29.md) and [inherited publication record](../complete-proof/sources-v24.md).
