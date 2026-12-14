# James reading of clean-5

I read the frozen source b9672a56 and all 32 rendered pages in order, including the examples, group extension, conclusion and bibliography. Page and line references below are to this revision. I used the local article for voice. I found no failure of the argument in this reading. I recommend revision at three transitions before the student reading.

## What carries the argument

The decisive sentence on p. 3 is “Any tuple of positions witnessing an existential sentence in \(a\) still witnesses it in \(ab\)” (111). I now know why asking for one sentence on a whole language is interesting. The last-position formula answers the question just raised, and lines 137–143 take me from three blocks to a procedure with \(j\) as input. Keep that opening.

The two examples earn their space. Example 2 rules out merging answers for two singleton sets at image \(0\). Example 30 shows precisely where the computation keeps \(\{0,aba\}\) and \(\{0,bab\}\) apart. Example 11 explains why even the exact supports of finite approximants can miss images at their limit. Its second use on pp. 11–12 distinguishes two words of image \(1\) when an insertion requires the particular set \(\{1,g^2\}\). Keep the sentence admitting that the full group was already available. It sets the right scope for the example.

## Three revisions

1. **First loss of the thread, pp. 6–7, lines 395–437.** I am asked to find sets at the children of a tree before I know how to get one at a letter. More importantly, once I know the letter case, multiplication already solves every finite word. What must the tree accomplish? Give the reader that question before the tree. The ingredients are in (5) and Lemma 22. For example, open “Why do the rules suffice?” with

   > At \(\epsilon\) we can insert all the images in \(D(\epsilon)\). For a letter \(a\), we have \(D(a)=D(\epsilon)\{\mu(a)\}D(\epsilon)\) (Lemma 22). Since \(D(uv)=D(u)D(v)\) by (5), this gives the full support of every finite word. Yet the full support at a limit can be larger than all the supports along the sequence (Example 11). We shall cover the finite words by finitely many closed sets, with one bound on the full supports throughout each set.

   State the need for a bound **in the enlarged family at every word of the set** when introducing the enlargement. Then the conclusion at 436–437 is immediate. In 405–411 replace “Only the original image” with “Here \(h\) need only agree with the words of the preimage under the morphism recognizing the enlarged family.” There are already three candidates for “original” including the input \(\mu\). At 417–430 trim the mechanics to the step the reader should remember. For example,

   > Two disjoint blocks with the same idempotent bound \(F\) allow us to replace everything between them, if nonempty, by the whole preimage of the common idempotent. The support between the blocks is then bounded by \(D(h)\). Insertion at \(h\) gives a set containing both \(FD(h)F\) and \(F^2\), the latter for adjacent blocks (Lemma 15).

   This also keeps the bound separate from the possibly larger set the rule actually produces. Leave the search for short blocks to §4.3.

2. **The first use of collection, p. 13, lines 943–948.** The illustration of (8) takes both arguments equal to the input morphism. The question that required a new operation in §3.1 had two different arguments. Give that instance here so I can see which value goes outside the new set. Replace the last sentence with

   > For (6) with \(i>1\), take \(R(z)=\{\hat\mu(z)\}\) and \(S(h)=\{(\hat\mu(h),G)\mid G\in P_n(h)\}\). Lemma 20 will give (7). In a relation collecting \(S\) above \(R\) at level \(i-1\), we seek a value \((m,K)\) with \((s,F)\in K\). The left inclusion in (8) gives such a value from witnesses to (6), and the right inclusion recovers the witnesses.

   Keep the general proof in (17). This small instance gives the reader a reason to follow the construction through §§4–5.

3. **Theorem 16, p. 14, lines 1028–1059.** The relation \(R\) of Definition 13 has become \([B]\), and I have to read to p. 20 to see a choice of \(B\). Connect the theorem to the two inclusions and give the first application now.

   > In (8) take \(R=[B]\). For a morphism we can take as generators the pairs for the letters and \(\epsilon\). For a closed stable submonoid \(Q\) satisfying the right inclusion in (8), the next theorem reduces the left inclusion to checking the generators in \(B\).

   Then retain the explanation at 1036–1039 that the intermediate enlargement may lose soundness. After Lemma 17, one sentence would separate the two issues of finiteness. “The number of rounds is now bounded, but a round still acts at every profinite word.” Lemma 19 is used in the proof of completeness. The algorithm in §6 does not need to find these refinements.

## Local repairs and cuts

- **Abstract, p. 1, lines 46–53 and 77–93.** “How many blocks” may suggest returning a minimum or detecting that no number suffices. Ask “Given \(j>0\), do \(j\) alternating blocks of quantifiers suffice to distinguish two regular languages of nonempty words?” Define the prefix immediately and mention that a positive answer yields a sentence. Cut the expansion of \(F[\{m\}]\) here. Equation (4) already does that job. Retain the common word, the greatest set, the bounded rounds and the reversal.
- **Compact separation, p. 10, lines 705–708.** “By density” skips the use of the common witness. Write “For each \(m\in F\) this member also contains a word above \(u\) of image \(m\). Approximating it by finite words gives a point of intersection with \(\mu^{-1}(m)\).”
- **Finite approximation, p. 15, lines 1106–1111.** “A possible middle value there” can read as \(m\in S(h)\). In Example 11 the middle value \(g\) comes from \(a\), whereas \(a^\omega\) has image \(1\). Write “We need one idempotent \(h\) carrying \(t\) in \(Q\) and satisfying \(h\leq_{\mathcal V}z\) for some \(z\) carrying \(m\) in \(S\).” Keep the warning about the two conditions holding at different words.
- **Compression, p. 17, lines 1306–1312.** Replace the implication after “This suffices” by the calculation that uses (11) on both sides. “For a word \(w_1 y w_2\) in the new product, with \(y\in P_e\) between the retained blocks, (11) gives \(D(w_1 y w_2)=D(w_1)D(y)D(w_2)\subseteq FD(v_e)F\). Adjacent blocks give \(FF=F\). Both bounds are contained in \(F[D(v_e)]\).” Keep the odd-length example above this step. It explains why the two outside products must survive.
- **Group extension, pp. 7 and 27, lines 462–465, 481–495 and 2105–2109.** The introduction ends its account of the extension with a question. In the full edition, give the answer after defining the half-levels. “For a quotienting Boolean algebra of languages recognized by finite groups, it suffices to decide separation of \(\{\epsilon\}\) from a regular language in the base to decide separation at every positive half-level (Theorem 34).” After Theorem 34 the trivial group base together with the finite lattice at 489 gives the dot-depth half-levels mentioned on p. 7. One sentence makes that connection.
- **Ending, pp. 30–31, lines 2350–2406.** Remove the forced page break before Example 37. It leaves four lines on p. 30, and the counterexample is a natural lead-in to the open question. Keep the table and calculation. In Perspectives replace “To compute which sets occur” with “At the logical levels we compute all pairs \((s,F)\) for which \(F\subseteq D(u)\) at some word \(u\) of image \(s\).” This avoids suggesting a test for the exact range of \(u\mapsto D(u)\). End with the question about polynomial closure. The logical edition already reaches sentence construction and the empty-word convention before its cut.

## Local recheck of D (8de452fb)

I checked the A–D patches, the changed passages in context and the 31-page rendering. **All three requested transitions are resolved.** Pages 6–7 now settle finite words first and distinguish the roles of \(\alpha\) and \(\beta\). On p. 13 the instance \((m,K)\) with \((s,F)\in K\) explains both inclusions in (8) and prepares (17). Page 14 identifies \(R=[B]\) and states exactly which inclusion Theorem 16 reduces to generators. The new example on p. 15 shows why identifying all words can destroy stability. The calculation on pp. 17–18 accounts for both retained intervals.

The abstract now asks the prescribed-block question. Keeping the explicit insertion product there and leaving the dot-depth specialization implicit are reasonable editorial choices. Example 37 fits on p. 30. The conclusion on p. 31 describes joint occurrence correctly, and reference [1] prints volume 54 without an issue number. I have no further required changes from this recheck.

I checked the D–E patch against rendered pages 7–8 of E (9635dcdf) and approve both clarifications, which make the equivalence defining the syntactic morphism explicit and correctly restrict the factorization to the image of \(\mu\).

I checked the F patch (276295fa) against the source and rendered page 13 and approve the reminder in Definition 14, which identifies the quotienting lattice used in (10) and its polynomial closure without changing the insertion rule.
