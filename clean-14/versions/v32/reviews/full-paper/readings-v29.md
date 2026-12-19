# Full paper v29 · readings and decisions

[Changes and identifiers](changes-v29.md) · [Source](../../versions/v29/paper.tex) · [PDF](../../versions/v29/paper.pdf) · [Scientific recheck](../../science/paper-v29.md)

## Scientific and narrative continuity

The scientist checked the complete diff and all 25 pages after a full v28 reading against the complete proof. All five scientific points from the first reading are resolved. The roots, powers and marks in the overview have the right dependencies. The argument reader examined the same diff, dependencies, examples and all rendered pages. The explanation of shared witnesses now motivates the example, both comparisons have an explanation of how they recover an output, and the unit example and common class prepare the two cases of Lemma 4.8. No remaining objection from that reading.

## Adversarial review

A new reviewer worked from the entire source and PDF in isolation. The review covered all 2,414 source lines and all 25 rendered pages, including both examples, covering, recursion, limits, uniformity, applications and bibliography. Conditional on the citations as stated, the reviewer found no unsupported implication in transfer or the applications. The verdict called for minor revisions.

* On p. 3 begin with the single equation \(1p=m\) and explain a step as right multiplication. Outer entries come from a subset of the available middles. Above an idempotent these middles are closed under multiplication. A shortcut between two expanded equations extends with a prefix and suffix, yielding one admissible step across the original equations. Make the calculation behind the shortcut condition visible in the overview.
* On pp. 3 and 7 give Place's precise convention and explain why the block bound survives prenex conversion on nonempty words. The [direct source check](ranks-v29.md) confirms the required tests.
* On p. 2 specify the group operations. On p. 12 use the coordinatewise explanation for a product of finite groups to avoid a new term at its only occurrence.
* Check the fragment of Definition 1.3 at the top of p. 7 and the break in Lemma 3.7 across pp. 13–14 after the text reflows.

## Focused precision check

Both narrative readers found the v28 objections resolved. The precision reader checked all source changes, relevant dependencies and affected PDF pages. Retain “finite idempotent index” in full on p. 3. The congruence defined by all base tests can itself have infinite index.

## Scientific assessment before the local repairs

The scientist confirmed the proposed edits under the following conditions.

* In the abstract require \(\{x:uxv\in H\}\) in the base for every base language \(H\) and all words \(u,v\), including \(\varepsilon\).
* When introducing groups, recall that the product is associative and has an identity and each element has an inverse. In a product of finite groups the eventual factorial-power threshold can vary with the coordinate.
* In the discussion of [Place's tests](ranks-v29.md), rename bound variables apart and extract quantifiers from independent branches in matching block order, preserving the nesting within each branch. This applies on nonempty words. Rank may increase. Retain the argument at \(i=1\) as well as the two one-block sentences for \(i\ge2\).
* In the overview make clear that the unknown in \(1p=m\) is the new child entry, distinct from the earlier premise tuple. Only the larger set of possible middles needs closure under nonempty products. The shortcut itself is a factor of the extended product, which accounts for nonemptiness.

## Language recheck

The language editor's recheck of the v29 source and PDF found the earlier material objections resolved. Two local ambiguities remain. In the new overview write “there is a root” to avoid asserting uniqueness and use “finite idempotent index” in full. Replace “neither test” and “both tests” near lines 302–324 with a direct reference to the two cases \(k=1\) and \(k>1\). Each supplies a weaker condition from which the proposed output can be recovered.

The independent student's reading of the same frozen v29 is recorded separately. All these assessments concern the fixed text before the next changes.
