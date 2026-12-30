# Start with the output

Proposed outline for discussion. The [baseline](../archive/clean-6/main.tex) remains unchanged. The mathematical proposal is [deletion](clean6-deletion.md).

The reader is promised a decision on a finite input. The first object of computation after the input morphism is $\mathcal T_j$. At each subsequent step the question is again which tuples occur at *some* word. The tree records the type of a tuple and the insertions still allowed. It does not represent a profinite word.

## A possible contents page

1. Separation through common witnesses
   * Why pairs of images do not suffice for an insertion
   * The greatest set of images above a word
   * How to compute which pairs occur
2. Preliminaries
   * Languages and monoids
   * Profinite words and separation
   * Cutting and inserting words in a polynomial closure
3. A finite algorithm for $\mathcal T_j$
   * Can obtaining $F$ require a strict insertion from $F$?
   * The first two reversals of a comparison
   * The recursive computation on finite monoids
   * Why the recursion terminates
4. What the computed tuples mean
   * The least family at a word and why deletion preserves the premises
   * Adding one set while keeping the same first witness
   * From occurrences to common witnesses
5. Why the greatest set occurs
   * Cutting a product at any prescribed position
   * Lifting letters and insertions
   * Approximating a stable relation by finite morphisms
   * Passing from generators to limits of products
6. From $\mathcal T_j$ to separation and separating sentences
7. Group bases
   * Which comparisons require agreement with the empty word?
   * Regular languages representing the possible group images
   * The finite changes to the recursion
8. Perspectives

## What the first computation should look like

Use the [worked example](clean6-example.md) before introducing trees. To justify insertion **from** $F$ we need a derivation of $F$ at its word. A strict insertion from $F$ decreases the number of distinct right products of this coordinate. No subsequent multiplication, powering or insertion can ever increase that number. Thus we can forbid this use of $F$ on this coordinate everywhere while looking for the premise. We still allow $F$ as a value. Section 4 proves the assertion including passage to limits.

At level one the two words can be chosen independently. Use ordinary finite monoid generation. At level two let $(s,F)$ be the desired value at $h$. We forbid using $F$ for insertions into that coordinate. The next finite question asks for $(m,K)$ with $(s,F)\in K$ at some $z$. Now $K$ is a set of pairs. Its purpose is to combine several possible values at words above this one $z$. The comparison inside this call is at level one. Even there we still have to compute the values of the original problem with the selected insertion forbidden.

At level three we can reverse twice. Consider a candidate insertion into $K'$ from $(m',K')$, with a middle pair $(s',F')$ in the restricted original problem. That pair need not be the original $(s,F)$. On reversal we need $(s',F')$ at the lower word *and* a set containing $(m',K')$ above it. This produces $((s',F'),J)$ where $(m',K')\in J$. The old set $F'$ must remain attached to the lower word. This is the first reason for two set coordinates at one vertex. One morphism still supplies all the images. Introduce the general finite tree only now.

## Where the proof changes direction

The display of the finite algorithm should end with the top-level output and taking subsets. It uses only finite images, set products, permission deletion and calls to itself. The next question concerns its meaning. Attach a word to a value only in the proof. The critical theorem is about the effect of adding one unrestricted edge. Its ordinary one-edge instance and its use to justify reversal should appear together. Prove the reduction to this theorem before opening the factorization forest argument.

In the proof of the theorem fix the old tuple and the set being added. Explain why the unit and letters lift, then why a new insertion lifts. State exactly what still fails at a limit. This creates the need for finite approximation and the forest argument. The general theorem on arbitrary compact generators can become a local implication about the particular generators just constructed. Its hypothesis on all generators has already been proved when it is invoked.

Keep the distinction between three kinds of finiteness. The tree and its possible values are finite input data. The set of values occurring somewhere is the finite output. The finite morphism preserving stability at a particular word is an existence assertion in the completeness proof. The algorithm never searches for it.
