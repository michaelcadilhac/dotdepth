# Independent referee review of v7

**Verdict — approve the v7 revision.** The three uses of “expression” have been disentangled. I found no blocking regression in the revised passages or their dependencies. One local wording issue concerning the table in (14) merits a small correction.

## Scope

I reviewed the frozen clean-1/records/v7/main.tex, SHA-256 014511ed76a89f6cf7f81314bc8192e29d341ee11c7273b2be1920cc267dabfe, against the complete v6 review. This was a revision review. I checked every source change, followed the changed definitions through the cover, both evaluation procedures, termination, enumeration and the algorithm, and searched the whole source for residual uses of the old terminology. I did not independently reprove unchanged results or repeat the external literature checks. All five local checksums verified. The bibliography and macros are unchanged. I inspected the affected rendered pages 8–17 of main.pdf and the last page of logic-only.pdf. Extracted layout text agrees through page 13 apart from citation numbering on page 8. Both versions have complete references and the shorter version closes the logical proof. No clipping or missing cross-references were apparent.

## The three constructions

1. **Height in the cover, lines 1057–1072, 1084–1139, 1734–1739 and 1769.** The revised definition assigns height to a construction of a language. A given language can occur at several heights. The initial list has cost zero and a gap language is a fixed choice at the node. Only the two outside arguments affect the additional height. Lemma 19 now asserts existence of a construction within the bound. This is precisely what is needed to generate a finite list without deciding which languages certify which pairs.

2. **Relations and instructions, lines 1245–1289, 1328–1409, 1426–1463, 1522–1556, 1595–1669 and 2131–2288.** The instructions include the starting morphism, the coordinate and index at each round and recursively the instructions for its second argument. Distinct instructions may give the same relation. Soundness is explicit as a hypothesis. The empty sequence is covered. Proposition 24 constructs new instructions using both starting morphisms and copies the old second arguments unchanged. The proof explains why the finite rewrite does not require evaluation of an intermediate relation. Observer attachment preserves this structure. Theorems 25 and 41 ask for finite input, even though their tables and projections are defined semantically. The termination argument erases the morphisms, observers and coordinate names explicitly. Its resulting lists account for prefix calls, the second argument and the additional lower-index rounds. The group proof fixes the relation and automaton languages at the same prefix in (19).

3. **Language enumeration, lines 1710–1724, 2097–2103 and 2322–2332.** The two searches enumerate automata by the operations defining their language classes. In the group case the finite lattice enrichment and the subsequent hierarchy operations are distinguished. The search uses those automata for disjointness and the joint observer for containment. It does not assume a procedure for recognizing every possible presentation of a relation. No occurrence of “expression” remains in the source.

## Local editorial findings

- At lines 1544–1545, “Compute their table” gives the rounds grammatical ownership of a table. By (12) the table belongs to a relation at an observer. The immediately following display (14) uniquely identifies the intended object, so this does not leave the procedure unspecified. A direct repair is “Use Proposition 24 to obtain the starting morphism and rounds for the request. At the trivial observer, check whether the table of the resulting relation contains …” This also covers a request constructed with zero rounds.
- For the next terminology pass, distinguish pairs in the graph from pairs in a finite table whenever both occur in the same argument. Lines 965–978 could say “For each such m choose a word h_m with g_m(t) in Q_{d+1}(h_m) and observer value c. Multiply these pairs in Q_{d+1}.” Lines 1449–1459 then explain exactly how a finite pair lifts to a graph pair. This preserves the distinction in Example 21 between having a source in (2) and occurring in a particular round.

This verdict applies only to frozen v7. It does not assess subsequent edits.
