# Testing the literal two-table lift to Σ₄

Put B=BΣ₂[<], C=Σ₃[<]=Pol(B), and W=Σ₄[<]=Pol(co-C)=PBPol(B). The content-only lift of the audited Σ₃ tables terminates and can report a false W edge on 33 states. Requiring simultaneous B-pointlikeness of all raw scalars at the feedback node still fails the proposed U invariant. The second counterexample concerns that invariant; it does not on its own establish a wrong returned pair for the strengthened guard.

## A false returned edge from diagonal seeds

Over {a,b,c}, let K consist of the words over {a,b} avoiding the contiguous factor aa. Let L consist of words having no factor c K c. We have K∈BΣ₂: occurrence of a contiguous aa is Σ₂, and restricting the alphabet is alphabet-testable. Hence Γ*cKcΓ*∈Σ₃ and L∈Π₃⊆W.

Use the common transition morphism of the following two deterministic automata, synchronized with alphabet content. A column lists the images of every state in increasing order. The initial state is 0 for each automaton.

| Automaton | a | b | c | Accepting |
|---|---|---|---|---|
| L | 0,2,3,3,4 | 0,1,1,3,4 | 1,4,4,1,4 | 0,1,2,3 |
| K | 1,2,2 | 0,0,2 | 2,2,2 | 0,1 |

For L, state 0 precedes the first c. Between successive c's, state 1 means no aa and no pending a, state 2 means no aa and a pending a, and state 3 records that aa has occurred. State 4 is the rejecting sink. Closing a gap in state 1 or 2 is rejecting. The K automaton records a pending a and rejects a double a or any c. Breadth-first closure under the three generators gives 33 reachable combined monoid elements.

Write diag(s) for the item (s,{s}), with downward closure understood when used as a family. Let z=ab, v=aab, u=zvz, r=α(z), q=α(u), d=α(c). Here r²=r. The content-only feedback from U(r,↓diag(r)) can insert the diagonal S item of v, giving U(r,↓diag(q)) by downward closure. This is the first invalid inference under the lifted semantics. All words of the r-fiber lie in K and the q-fiber avoids K. Since K∈C, no r-source can have a C-upper point of scalar q.

The error reaches the returned pair graph. Multiply by U(d,↓diag(d)) and square. This gives U(h,↓diag(e)) where h=(rd)² and e=(qd)² are idempotent. Return feedback puts (e,{e,ehe}) in S. The source word (uc)² lies in L, while (uc)²(zc)²(uc)² does not: it contains an aa-free gap z between two c's. The two whole scalar fibers are therefore W-separable. The calculation uses no optional seeds. Adding sound initial Π₃ information cannot remove the false edge.

For direct verification, the following are the transformation pairs with the content mask, using bits 1,2,4 for a,b,c.

| Scalar | L transformation | K transformation | Mask |
|---|---|---|---:|
| r | 0,1,3,3,4 | 0,2,2 | 3 |
| q | 0,3,3,3,4 | 2,2,2 | 3 |
| e | 1,1,1,1,4 | 2,2,2 | 7 |
| h=ehe | 4,4,4,4,4 | 2,2,2 | 7 |

## A simultaneous scalar-cover guard fails the U invariant

Consider this precise attempted repair. From an idempotent U(r,X), choose a family Z of current S items. Permit U(r,XZX) when **all** raw scalars in r, X and Z, including all upper targets, constitute one B-pointlike set. This is decidable by ordinary lower covering. Keep the unaltered rule returning from U to S. We give an input on which the rule derives an invalid U(r,↓{(e,{e,f})}) from diagonals. The construction uses a standard strictness witness K₀∈Σ₃[<] outside BΣ₂ on a data alphabet D. The projections of cl(K₀) and cl(D*∖K₀) to complete B types meet, since otherwise clopen separation would put K₀ in B. Choose x₁∈cl(K₀), x₀∈cl(D*∖K₀) with that common type. The finite parser below can be constructed from K₀ alone; it never has to compute x₀,x₁. [Place and Zeitoun, logical correspondence and strictness](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=22)

Use reserved symbols #, I, J, p, |, $ disjoint from D, and fix a word d listing D. In the following token grammar | is a literal separator. The two token forms are

    # I J p d | x | y $       (good token, x,y∈D*),
    # J I p d | pⁿ | $        (bad token, n≥0).

Every token has the same full alphabet content. The value of a good token is r when x∉K₀, e when x∈K₀ and y∈K₀, and f when x∈K₀ and y∉K₀. A bad token has value e for even n and f for odd n. Multiply token values in the three-element monoid with identity r and right-zero subsemigroup {e,f}: a nonneutral token replaces the old value.

Realize these products in a finite original-word transition monoid. The parser head has a boundary state, internal states for the two token forms (including the syntactic recognizer of K₀ and a parity bit) and a dead state. Only the boundary accepts # as a start; from internal states it goes dead. A valid final $ returns to the boundary and right-multiplies the stored three-element value by the token value. Invalid continuations go permanently dead. A nonempty well-formed token concatenation acts on boundary states by right multiplication by its value and kills every internal head. Thus its transformation depends exactly on its value. Conversely any word with one of these three transformations must be a nonempty concatenation of tokens, by starting at the boundary. The empty word acts as the global identity, distinct from the transformation r. Use the transition morphism α synchronized with content and identify the three token values with their three full-content scalar transformations.

The raw tuple {r,e,f} is jointly B-pointlike. In a good token take respectively (x,y)=(x₀,x₁),(x₁,x₁),(x₁,x₀). The three resulting profinite words have the same B type by congruence and have the indicated scalar values.

The upper item (e,{e,f}) is genuinely sound and is derivable with the proposed guard. In the bad token let i=α(p)^ω, j=α(p)^(ω+1). The only persisting nontrivial p-cycle of the parser is the bad-token parity toggle, so i²=i, ij=ji=j, j²=i. Indeed outside that toggle sufficiently many p's take every other head to dead. The pair {i,j} is FO-pointlike by these very powers. Starting with U(i,↓diag(i)), insert the scalar j by its diagonal S item. The pointlike guard passes and yields U(i,↓diag(j)). Multiplication by U(j,↓diag(j)) gives U(j,↓diag(i)). Return feedback yields S(i,{i,j}). Multiplying on the left and right by the bad token's fixed prefix and suffix supplies S(e,{e,f}).

Now apply guarded feedback to U(r,↓diag(r)) and Z=↓{(e,{e,f})}. The raw tuple passes the simultaneous pointlike test. Since r acts as identity on e and f, the output contains exactly the claimed U obligation. To see it is false, every r-word is a nonempty concatenation of neutral good tokens. The C-language avoiding the contiguous factor #J contains that entire fiber. Every C-upper and W-upper witness of such a source must avoid #J; every token in any such e- or f-fiber word is therefore good.

Write P for the fixed good prefix through the first |. The language Occ of words containing an occurrence of P x | y $ with x∈K₀ and y∈D* belongs to Σ₃, by marked concatenation. On valid good-token concatenations it detects an active token. The W language

    Γ* P K₀ | K₀ $ (Γ*∖Occ)

accepts all the good-only e-fiber and rejects all the good-only f-fiber: it tests whether the last active token has y∈K₀. The suffix factor is Π₃, and all factors are BΣ₃, so the expression belongs to Pol(BΣ₃)=W. The fixed token punctuation makes the parse unique. Passing to clopen closures shows that no C-upper point of an r-source can realize the item (e,{e,f}). This refutes the lifted U invariant even when one lower-cover test synchronizes every raw scalar and both premises were derived from the diagonal states.
