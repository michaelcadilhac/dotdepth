# Removing branching rank induction one recurrent token at a time

[Rank certificates](sigma4-ranked-token-matching.md) · [Finite implementation](sigma4-rank-limit-implementation.md) · [Flat connector obstruction](sigma4-rank-limit-seam-test.md) · [Branching gate](sigma4-cyclic-rank-lift.md)

Here is a cut-preserving positive theorem for a family with unboundedly many cross-rank seams. A recurrent token X is expanded into several copies separated by words on lower strata. The contents between successive copies may grow without bound under further expansion. For this family one can replace the rank limit by one actual product-and-ω substitution preserving **all four levels of the displayed proof**, not just the action of a selected pair. The obstruction to a single layer of connectors in the gate example therefore does not establish a need for non-ω witnesses.

## Finite hypotheses and conclusion

Use a finite zero-offset rank proof with nonerasing h and stable token values m, so m h=m. Thus the intended finite action of any expression P is m(P). Take the identical-token version of the occurrence rule. The proof allows ordinary contextual products, identity and exact-string transitivity. The optional full-support level-one rule may use an invariant growing alphabet D. Write A →ⱼ B for a derivation from the finite level-j generators and these rules. We will preserve the full-support rule as well. Permanent edges confined to the base may also be used if their expansions are pointwise permanent, and each such edge at j>1 has a derivable lower reverse. They may not match a peeled token with a different one.

For one step write I=B∪{X} with h(B)⊆B* and

    h(X) = X g₁ X ⋯ g_s X,       s≥1,       g_i ∈ B*.

Empty gaps are allowed. Require the following.

1. The value e=m(X) is idempotent and e m(g_i) e=e for every i. In an aperiodic observer the latter follows from stability: the factors e m(g_i) e multiply to the identity of the finite local monoid eMe, so all are units and hence identities. The explicit test works for arbitrary finite observers.
2. Every generating comparison at levels 2,3,4 has X on both sides or neither. The level-one growth rule does not use X. Every lower letter occurring in a level-one or level-two generator involving X occurs in some iterate of X. These tests concern the displayed generators, not every possible framing of them.
3. The restricted system on B has a simultaneous substitution θ by ω-terms with the actions m on B, preserving the displayed comparisons at all levels and the optional growth rule. One may instead use expressions over previous common seeds, obtaining the corresponding relative conclusion.

**Conclusion.** There is a substitution ρ on I, with values formed by products and ω-powers of the previously available words and finite representatives, such that αρ=m and A→ⱼ B implies ρ(A)≤ⱼρ(B) for j=1,2,3,4. It gives a single assignment to all token expressions, so products, shared ports and all three edges of a mixed tuple are retained simultaneously. The theorem iterates along any finite hierarchy satisfying the hypotheses. In the relative form the existence of an ω-term assignment requires earlier seeds to have such an assignment.

## Syntactic facts about the finite proof

Every contextual derivation A→ⱼB gives h(A)→ⱼh(B). For one ordinary generator with nonempty left side choose any occurrence in its expansion, use its three matched pieces and multiply. At level one an empty left side needs ε→i for each token i, which can always be added as a vacuous generator and is automatically preserved by every substitution. At higher levels an empty left side forces an empty right side by the lower reverse and nonerasing h: nonemptiness on the left implies nonemptiness on the right for every step at every level. The growth rule is invariant. Products and transitivity give expansion compatibility in general. Similarly every derivation at j>1 has its reverse at j−1, by reversing the order of the elementary steps, using the supplied lower reverses and multiplying by their contexts.

Every occurrence of X in h(A) for a derivation A→ⱼB at j≥2 has a match X in h(B) with derivable left and right exterior comparisons at j. Indeed the generating steps have this property. If the selected occurrence is in an unchanged context, use expansion compatibility on the rewritten part. In a transitive sequence follow the selected occurrence through each step and compose the two exterior derivations separately. The allowed permanent steps in the base supply pointwise matches in the same way.

At levels at least two, having an X is invariant under a derivation by hypothesis 2. At level one it cannot be lost: occurrence matching and invariance of B imply that a source with X has a target with X, and D excludes X. Thus every derivation with both endpoints in B* uses only the restricted system. In particular all its comparisons hold under θ. These statements allow arbitrary ε gaps and do not identify distinct equal-action expressions.

## A finite decomposition lemma

For j≥2 let

    A = a₀ V₁ a₁ ⋯ V_q a_q  →ⱼ  C

where every a_i is in B* and every displayed V_i starts and ends with X. The V_i may be single occurrences. At some finite r there is a factorization

    h^r(C) = b₀ D₁ b₁ ⋯ D_q b_q

with b_i in B*, D_i starting and ending with X, and separate derivations h^r(a_i)→ⱼ b_i and h^r(V_i)→ⱼ D_i. The same holds after any additional simultaneous expansion of the parts.

It suffices to isolate one displayed V in A=A₀ V A₁. Write h(V)=X L X, possible because h(X) has at least two copies. Mark the first displayed X, obtaining

    h(C) = A' X J',      h(A₀)→ⱼ A',       L X h(A₁)→ⱼ J'.

In the last comparison expand once more and mark the last X of h(L X)=R X. This gives h(J')=R' X B' with R→ⱼR' and h²(A₁)→ⱼB'. Consequently

    h²(C) = h(A') · [ h(X) R' X ] · B',
    h²(V) =             h(X) R  X .

The required left, middle and right comparisons now follow by expansion and multiplication. Iterate on the remaining suffix, regarding an expanded original V_i as one whole displayed block. Increase previously selected pieces by the same number of expansions. At the end all pieces matched to B* are in B* by X-presence invariance. For q=0 this follows directly with no marks. The lemma uses at most two expansion rounds per displayed block.

## Two passes and one common depth

Apply the lemma to each generating comparison A→ⱼC at j≥2 involving X, initially displaying every X of A separately. Each source block is then h^r(X). The lower-only intervals between the target blocks have actual matched forward comparisons from the corresponding h^r(a_i).

For j≥3 use the reverse D_i→ⱼ₋₁h^r(X) on each matched block. Apply the lemma again, now displaying every X of D_i separately. At this new level every gap between consecutive X's of D_i is matched, after further expansion, to a B-word strictly between consecutive X's of a further iterate of X. Indeed both neighboring blocks on the right start and end with X and the matched gap contains none. Empty gaps are permitted. These lower-only comparisons are oriented from a **target gap to an internal source gap**. No comparison needs to travel through a projected action.

Increase all depths to one common t by expansion compatibility. In each final target block, any newly born gap that was not one of the expanded old gaps is internal to an iterate of a single X. All such gaps satisfy the action condition e m(g) e=e: each is an iterate of one of the original g_i and m h=m. This also applies to the source gaps found by the reverse pass. Choose t large enough that h^t(X) contains every lower letter reachable from X. Such a depth exists because h(X) starts with X, so the support of its iterates is increasing. For j=2 there is no reverse pass, and every lower letter in the expanded target block is reachable from X by hypothesis 2.

## The common absorbing word

List all the B-gaps between consecutive X's in h^t(X), using their actual θ images w. Include also any of the internal iterate gaps just used that are needed at the final depth. Every such w satisfies e α(w) e=e. Choose a finite representative d of e, for example a finite word in its input fiber. If the raw support of d adds letters this does not harm the argument. Form E₁ as the ω-power of a listing of d and all d w d. This idempotent has action e and has the universal scattered language on its support. In particular E₁ w E₁ and E₁ agree on BΣ₁ for all listed w.

For l=2,3,4 put F=E_(l−1) and take E_l to be the ω-power of a listing of F and all F w F. Its action remains e. All displayed blocks have one BΣ_(l−1) type by induction. The [neutral padding lemma](sigma4-pointlike-substitution.md#padding-a-verified-library-to-raise-its-common-type-by-one-level) applies with neutral F; its extra flanks disappear by idempotence. On the macro alphabet the powered listing has the same scattered language with or without one extra listed block between two copies. Hence E_l w E_l ≡_{BΣ_l} E_l. All E_l have the same support, containing the support of θ(b) for every reachable lower token b because these tokens occur in the gaps of h^t(X).

Let E=E₄. Evaluate a token string by the temporary substitution ψ with ψ(X)=E and ψ(b)=θ(b) for b∈B. The final substitution is

    ρ(i) = ψ(h^t(i)).

It has action m on each token. Every ψ(h^t(X)) agrees with E through BΣ₄: absorb its listed internal gaps one at a time, keeping the outer E. No assertion of equality in the full profinite monoid is needed.

## Verifying the comparisons

For any generating comparison at j≥2 with X, use its final factorization above. The matched lower-only intervals already compare under θ. In every target block starting and ending in X it suffices to show

    E ≤ⱼ E θ(v) E

for each intervening B-gap v. Multiplication of the inequalities and literal idempotence of E give the complete block. Internal iterate gaps are absorbed by construction. For any other gap at j≥3 the reverse pass gives θ(v)≤ⱼ₋₁θ(g) with g an internal source gap. Hence E θ(v) E ≤ⱼ₋₁ E θ(g) E ≡_{BΣ_(j−1)} E. The polynomial inequality at the idempotent E, with middle E θ(v) E, yields precisely the required comparison. At j=2 the same conclusion uses E θ(v) E ≤₁ E by the support property. Combine these block comparisons with the matched interval comparisons to prove ρ(A)≤ⱼρ(C).

For a level-one generator involving X the right side contains X. Its image realizes all scattered words over the support of E, and by reachability the left side uses no other letters. This proves the comparison. Generators avoiding X, including the growth rule, remain valid under θ after expansion by compatibility. Products and transitivity finish the proof. The proof gives an effective finite construction from the restricted-system substitution and the supplied finite contextual derivations.

## The branching gate passes the hierarchical check

Use the [actual rank proof](../../experiments/test_sigma4_rank_limits.py) with X and Y as in the [rank lift](sigma4-cyclic-rank-lift.md). First peel Y, then X. Each expansion begins and ends with its own token and includes at least two copies. In the checked stable aperiodic observation the token actions are idempotent at these two levels. The only added generators are the two-way comparisons of the new token with its double and with a sandwich by the high body, and the directed sandwich by the low body at the new level. All preserve presence. Every level-one or level-two body involving the peeled token uses only its descendants. The full-support base uses U,V.

For the restricted base choose θ(U)=(ab)^ω and θ(V)=θ(U) a θ(U), leaving c,d literal. The actions are those of the finite seeds. The required U↔UU and V↔UVU hold by actual idempotence. The strict U≤₂V follows from a≤₁ab and the polynomial inequality. All nonempty products on U,V have the same universal scattered language, as required by the growth rule. This proves an ω replacement of the entire gate comparison diagram, including its product ports and all four levels. The flat test fails on its unbounded UV seam of ranks 6 and 5. The hierarchical result uses no gate-specific inference.

The theorem does not cover every endomorphism. For instance it does not supply the decomposition for a stratum of mutually expanding, differently named top tokens with no protected first and last occurrence of the same marker. Neither the theorem nor the failed flat test decides unrestricted ω reducibility.

## Executable hypothesis check

The [hierarchy checker](../../experiments/sigma4_hierarchical_rank.py) replays the full normalized rank certificate, checks the finite hypotheses in the given order and verifies every restricted base edge on ground ports. One common powered listing witnesses the base growth rule. The checker accepts the gate in order Y,X with eight internal gaps and seventeen incident generating comparisons at each step. It rejects the opposite order and a base variable with an incorrect action. It checks the hypotheses of the construction, without materializing the much larger common unfolding.

```sh
(cd experiments && PYTHONDONTWRITEBYTECODE=1 python -m unittest -q test_sigma4_hierarchical_rank test_sigma4_rank_seams test_sigma4_rank_limits test_sigma4_equation_registers test_sigma4_joint_zones)
```
