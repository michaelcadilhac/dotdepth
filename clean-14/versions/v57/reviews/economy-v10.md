# Focused mathematical economy review · version 10

The simplifier inspected [the implementation](../versions/v10/structured.tex) and all [eleven pages](../versions/v10/structured.pdf) after the preimplementation [assessment](simplifier-v10.md). The coordinator recorded the conclusions independently of the other readers.

The neighborhood \(C\) is an output for one \(t\). Choices are fixed only for the finite substitution in use. The proof needs neither compatibility between requests nor a product law for the chosen sets. The two types of call are clear in §3.2. Keep Corollary 2.2 and Proposition 3.1 despite the nonemptiness test of Lemma 3.5. The direct route computes the image without constructing the neighborhood for each target tuple. Keep both rotations and both examples. The local use of \(C\) in §4 causes no ambiguity.

Suggested economies and clarifications, in reading order:

- The tree data \(V,E,\lambda\) have no later use. The root, edges and labels suffice.
- State that a premise used in a merge at \(h\) may occur at \(v\) as well. Its presence at \(v\) alone would not justify the original merge.
- The comparison between groups and aperiodic monoids in §3.3 supplies optional intuition. The last sentence on the empty preimage repeats the direct consequence already in Lemma 3.5.
- In the word factorization, distinguish the diagonal case from the case using Lemma 2.5 and (2). Only the latter calls for the lemma.
- In §4.1 prefer “Merging arbitrary tuples at an idempotent root” to avoid “input tuple”, which suggests a relation to input trees.

The reader recommended no mathematical or structural repair.
