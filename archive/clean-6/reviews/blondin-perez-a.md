# Joint Blondin–Pérez reading of clean-6 A

**Prefer A to clean-5 O.** I grade A’s mathematical structure A, economy A and exposition A−. Against O I see a gain in structure and economy and a modest gain in exposition. I found no gap in the proofs of the stated results. I recommend the local clarifications below.

I read the complete frozen source in order (SHA-256 starting 19ac9c89e2ea), checked the text and all 32 rendered pages, and inspected selected breaks in the shorter edition. Page references below are to the full edition unless specified. I used the local voice sample and bibliography. I did not independently verify the cited papers.

## What the change buys

The question about the last letter earns the general question on p. 3. Examples 2 and 29 then explain why one must retain a common first witness and take subsets separately at the end. The new rule keeps the same \(h\) for the old value and the comparison. In particular (16) is exactly the existential question in (9). Lemma 26 no longer needs an argument changing witnesses to meet an extra test. Theorem 25 can evaluate a finite tree of rounds even when the old coordinate lacks the bound (11). The algorithm uses the starting morphisms, coordinate choices and rounds. It never needs a procedure for recognizing the finite refinement of Lemma 19.

The new cost is visible and justified. Proposition 10 uses the two left factors in \(F\{m\}F=FF\{m\}F\) to accommodate \(u\) and \(v\). Lemma 17 uses the orbit of \(F\) in \(FE\), so the number of rounds is unchanged even though the new set can fail to be idempotent. Lemma 19 transfers the conclusion by powering the common coarse image. In the forest the inclusion in Lemma 15 suffices. The letter case obtains equality from the submonoid \(I_0\). Lemma 20 splits the powered old value on the cut copy. Proposition 24 keeps (11) for the new coordinate, projects subsequent updates into the old closed submonoid and restores \(D(u)\) at the generator before applying Theorem 16 to recover it at limits. The calculation on p. 22 works because \(hv=vh\).

For the extension the restriction applies in every round, including copied rounds. The change to the closed set in Lemma 19 and the use of idempotents in the forest and at \(\varepsilon\) justify the greatest sets. The regular languages in Theorem 35 preserve the possible images for each syntactic morphism. Compact separation supplies one occurrence agreeing with \(\varepsilon\) on all the base languages at once. The projection for \(\theta\) then recovers precisely the requested relation. Theorem 1 still constructs a sentence by enumeration after deciding separation. The open questions retain the distinction between one step and all positive half-levels.

## Local repairs

* **p. 10, line 689.** “To apply insertion we need idempotent words” suggests a condition on \(h\). Write “The insertion rule gives a set at the idempotent power of a word. Let us recall how to take this power.”
* **p. 14, lines 1065–68.** “Uses only” omits the last inclusion in Proposition 10. Replace the dependency list with “Repeat the proof of Proposition 10 with \(D=D^S_{\mathcal W}\). Lemma 12 gives products and limits, and \(m\in S(z)\subseteq D(z)\). The last inclusion again follows by transitivity, since \(u\le_{\mathcal W}w\) implies \(D(w)\subseteq D(u)\).”
* **pp. 19 and 23, lines 1479–86 and 1784–88.** Make the type check explicit at the definition of the input. “Give the index \(i>0\) and the instructions for \(S\). If \(S\) takes values in \(H\), designate a coordinate of \(Q\) with values in \(2^H\).” In Theorem 25 specify “rounds at the levels of (1)” to keep its computational scope clear when read apart from its introduction.
* **p. 29, lines 2351–57.** Give separate reasons for using the old coordinates and reading them from the values. “We compare \(\delta_t,\delta_m\) because (19) concerns \(h,z\). Powering \(t\) would give the image of \(h^\omega\), which can differ from that of \(h\). Words in the regular languages need only preserve group images.”
* **Short edition, pp. 13–14.** Keep Definition 14 together if possible. In A the premises end p. 13 and the conclusion starts p. 14. On pp. 23–24 the introduction of the two moves sits apart from both items.

## Worked checks

In Example 11, \(a^4\le_{\Pi_1}a\) gives \(\{1,g\}\) at \(a^\omega\), its square adds \(g^2\), and its cube adds \(g^3\). In Section 3.1 insertion of \(g^2\) gives the subgroup \(\{1,g^2\}\) at \(a^\omega\). At \(a^4\) the only possible image above the word is \(1\). For Proposition 24 this same example gives \((1,\{1,g\},\{1\})(1,\{1\},M)=(1,\{1,g\},M)\) at \(a^\omega\). The printed symbolic calculation suffices. The call in Example 27 has \(2r+1\) outer rounds, explaining why their number cannot establish termination.

I enumerated the common scattered subwords in Example 2 and multiplied the sets in Example 29. The square is all eight elements and the two supports are \(\{0,aba\}\) and \(\{0,bab\}\). For Example 36 left-to-right composition gives \(\mu(ab)=011\), \(\mu(ba)=002\), \(\mu(bb)=000\), and \(011\cdot000\cdot011=000\), as required.
