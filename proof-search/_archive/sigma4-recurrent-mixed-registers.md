# Recurrent mixed witnesses: a terminal omission and an exact substitution rule

The four ports are `w,u,v₁,v₂`, with `w≤₃u`, `u≤₄v₁` and `u≤₄v₂`. A comparison preserves all sentences of the indicated pure-order positive fragment upwards. One tuple of actual profinite words must realize its whole comparison diagram. On a finite observer record the four scalar values together. In a product combine two independent whole tuples, preserving all four roles. A copied tuple or port always refers to the same choice of words. Do not combine individual arms of independently obtained tuples on the basis of matching scalar values.

## Failure of synchronized one-token composition

Consider streams `(# {a,b}*)*`. Give the initial binder **all** genuine mixed tuples of single complete tokens. Include the empty diagonal. Close under coordinatewise products and simultaneous ω-power, allowing arbitrary finite derivations. This is the synchronized one-token architecture. The lower binders may be exact, and the number of tokens may be unbounded. The following example excludes a true mixed query and a true upper pair at the terminal closure.

Use the four-letter automaton below, whose seven heads are numbered `0,…,6`. Each row lists the image of every head, and words act from left to right.

```
a  0 1 3 4 4 5 6
b  0 1 2 2 4 5 6
c  0 2 5 5 2 5 6
d  1 6 6 6 6 1 6
```

Let `p₁=a`, `q₁=ab`. For `j=1,2,3` take `m_j=ε,c,d` respectively and define

```
p_{j+1}=(m_j q_j)^ω,        q_{j+1}=p_{j+1} (m_j p_j) p_{j+1}.
```

Scattered inclusion proves `p₁≤₁q₁`; literal multiplication and the polynomial inequality give `p₄≤₄q₄`. Direct transformation multiplication gives the following powers and target values:

```
p₂  0 1 2 4 4 5 6          q₂  0 1 4 4 4 5 6
p₃  0 4 5 5 4 5 6          q₃  0 5 5 5 5 5 6
p₄  5 6 6 6 6 5 6          q₄  6 6 6 6 6 6 6
```

The generated transformation monoid has 37 elements including the identity, all aperiodic. One finite check starts at the identity, repeatedly appends each of the four generators until no new vector appears, then compares powers 7 and 8 of every generated vector. The [synthetic seven-head regression](../../experiments/sigma4-blind/test_search.py) uses this gate.

Encode `a,b,c,d` by the four words `#aa,#ab,#ba,#bb` respectively, using the word morphism `h`. Let `D` consist of all streams of these exact blocks. Let `E` consist of those in `D` whose decoded action sends 0 to 5, and `F` of those in `D` whose decoded action sends 0 to 6. Use the reachable product of the syntactic morphisms of `D,E,F` as observer `α`. These languages are first-order definable: enforce the bounded block grammar, use the `#` positions as the decoded order, and read each letter by the two immediately following symbols. The decoded gate automaton is aperiodic. Thus the observer is aperiodic as well.

Put `p=h(p₄)`, `q=h(q₄)`. Inverse morphism preservation gives `p≤₄q`, and the finite actions give `p∈cl(E)`, `q∈cl(F)`. The four-role query with domains `E,E,E,F` is true by `w=u=v₁=p`, `v₂=q`. The ordered pair `(α(p),α(q))` has distinct entries.

For any one-token tuple, if one of its words is in `cl(D)`, that single token is one of the four finite codewords. Every such word and its complement are available at both comparison levels. Along every edge either orientation therefore forces equality with the finite word. All four ports are identical. If no port is in `cl(D)`, all are invalid. Within the monoid of complete streams, `D` is factorial with respect to complete-stream cuts: a bad token cannot be repaired by adding complete streams on either side. This property passes to profinite streams by the clopen validity test and continuity of multiplication. Consequently every product or power in the stated calculus is either invalid at all ports or has the same scalar at all ports. The true mixed tuple and the displayed upper edge are impossible in every derivation.

The same invariant survives release `u^ω≤₄v₁^ω w v₂^ω` followed by recycling via reflexive arms, exact-middle transitivity, or same-role reuse preserving the proved comparisons. For valid inputs with common scalar `s`, the two released images are `s^ω` and `s^ω s s^ω=s^ω` by aperiodicity. Invalid inputs stay invalid. This extension still requires the one-token origin and operations on **complete streams**. An independent comparison spanning many tokens, or an operation on arbitrary partial-token factors, is outside the invariant. The [bounded-generator theorem](sigma4-bounded-mixed-register-obstruction.md) gives a different obstruction to small-alphabet mixed substitutions.

## Exact unrestricted repetition with visible labels and independent payload choices

Let `I` be a finite set of literal token labels and `A` a disjoint data alphabet. Each role `r∈{w,u,v₁,v₂}` is given a regular skeleton language `S_r⊆I*` and, for each `i∈I`, a regular payload language `L_{r,i}⊆A*`. Its full stream domain consists of all words

```
i₁ x₁ i₂ x₂ … i_n x_n,      i₁…i_n∈S_r,    x_j∈L_{r,i_j}.
```

Payload occurrences in the domains may be chosen independently, even at equal labels. An empty skeleton yields the empty stream. The following is an equivalence for every finite `I,A`. It is an effective lower-level binder when both have size at most two.

**Theorem.** A mixed tuple in the four stream domains exists if and only if there is one subset `J⊆I` such that

1. The four skeleton languages restricted to *exact* support `J` admit a mixed tuple of skeleton points `p_r`.
2. For each `i∈J`, the four payload languages `L_{r,i}` admit a mixed tuple `x_{r,i}`.

No bound on the number of occurrences of any label is required. The same statement holds for a fixed finite number of upper arms.

**Necessity.** Erasing the payload letters is a morphism, and its inverse preserves both levels. It gives the four skeleton comparisons with common label support, because occurrence and absence of each label are tests at both levels. For each active label `i` select the payload after its first occurrence. On streams containing `i`, inverse images of tests `H` on the data alphabet have the form

```
(Γ∖{i})* i (H∩A*) ( {ε} ∪ I Γ* ),         Γ=I∪A.
```

Here view `H` on `Γ` by erasing other letters and intersecting with `A*`. The cut is unique and the final factor is empty or begins at the next label. This expression belongs to the original level for both `Σ₃` and `Σ₄`, by the alphabet guards, letter quotients and marked and unmarked concatenation. For any regular `H` its inverse is regular, so the deterministic selector extends continuously on the clopen occurrence domain. Its value on each port belongs to the correct payload closure by continuity. The two upper tests and the lower test all use the same selected payload of `u`. Inactive labels need no choices.

**Sufficiency.** Choose one joint tuple per active label and put `μ_r(i)=i x_{r,i}`. For an edge `p_r≤_j p_s` the same substitution on both sides first gives `μ_r(p_r)≤_jμ_r(p_s)`. Each literal-context comparison `i x_{r,i}≤_j i x_{s,i}` then gives `μ_r(p_s)≤_jμ_s(p_s)` by products and limits. This proves all comparisons simultaneously for the four points `μ_r(p_r)`; in particular there is only one `μ_u`. Membership in the role domains follows by approximation, or directly by substituting finite payload representatives in the finitely many recognizing morphisms, evaluating the resulting regular skeleton tests and passing to the limit. The use of one choice per label is justified by the domain's independent-payload condition, not by projecting an arbitrary regular coupling to single-token languages.

For `|I|,|A|≤2`, try all supports and solve the skeleton and payload mixed queries by the [binary cap, replay and lower-cover reduction](../sigma4-binary-arbitrary-monoid.md). This only calls lower-level regular covering after the [mixed token translation](sigma4-sandwich-mixed-covering.md). All four role words are chosen jointly in each query; a capped run with a group residue is decorated once in a shared role. For signed enriched covering one can use the [structural successor transfer](https://www.labri.fr/perso/tplace/Files/succjournal.pdf#page=15) and the [independent pure-order two-forest calculation](sigma3-nested-variant-profinite-proof.md). This is an exact recurrent schema with a binary skeleton and binary payload, without an unrestricted raw level-four oracle. It allows nontrivial skeleton comparisons, so its positive construction is more than synchronized multiplication of one-token tuples.

## The finite-state output and its scope

The same proof yields a finite register production. To evaluate four substitutions in a finite observer, retain the four images of each label tuple, and ask the skeleton binder for a joint tuple with the four required product images under the corresponding four coefficient morphisms. These are regular constraints on skeletons. The transition is sound with arbitrary extra scalar restrictions, since a single choice of every payload tuple and of the skeleton tuple suffices. Its completeness theorem is the four language domains in the statement. More general automaton dependencies between payload occurrences can make such uniform substitution insufficient. For example a single literal label and two successive tokens required to have respectively the distinct literal payloads `a,b` admit a reflexive comparison of that whole stream but no uniform choice for the two occurrences. Finite marked factorizations handle this last bounded example; it refutes only a direct application of the one-choice-per-visible-label proof to a coupled domain.

If all binder tuples used in a finite register proof can be replaced jointly by ω-term tuples satisfying the same required regular tests and comparison edges, then the product, ω-power, substitution and release constructors propagate ω terms. Products and powers act on the terms, and substitution replaces each term letter by its chosen term, with one replacement for each copied port. This gives a directed ω witness for the endpoint. A finite-state implementation may avoid enumerating those raw terms without thereby proving or bypassing the general directed ω-reducibility question. No richer recursive witness principle is assumed in these two results.
