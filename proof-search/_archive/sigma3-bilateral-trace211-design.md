# A positive pair with two forced outside stabilizers

The 431-element input given in [the literal generator checker](../../experiments/sigma3_bilateral_trace211.py) has a true Σ₃ comparison from 313 to 64. In any factorization of this target with genuinely comparable idempotent stabilizers at that source, the left stabilizer must be 222 and the right one must be 212. The source 313 serves on neither side. All three are singleton partial identities at different points. This is a new nine-letter input, distinct from the M431 previously obtained by mutating M347.

**Outcome.** The listed targets of M431, M527 and M816 all occur in ordinary round two. A [finite verification](research-cache/211-bilateral-trace/ordinary-repairs.json) binds the actual first-expansion ratings. The [strong-to-ordinary proof](sigma3-first-strong-ordinary.md) explains how M816 repairs even though every one-b middle is excluded. The whole terminal graphs are a separate question.

## Positive comparison on the original alphabet

Use letters a,b,c,d,e,f,z,k,j. Let † reverse words and exchange a with z, c with d, e with f, and k with j. It fixes b. The transformation generators in the checker realize this anti-involution by transposing and swapping the two spatial coordinates. Both reversal and this letter permutation preserve every quantifier-alternation preorder considered here.

Define the following profinite words. Exponent ω denotes the profinite power.

    A = (e c f)^ω          B = (e d f)^ω
    L = d A a B c          R = d A c A a B d B c
    H = c R^ω e            H' = c R^ω L R^ω e
    D = d H k f            C = d k H f       C' = d k H' f
    P = (D D†)^ω           P' = P d H' k f D† P
    B₀ = e b c d f         Q = (B₀ B₀†)^ω
    U = P Q b Q P          T = Q d Q b Q c Q
    V = P C² P T P (C†)² P
    G = P' (C')² P T P (C†)² P
    X = V^ω                Y = (G†)^ω U G^ω

Alphabetic insertion at A and B proves L ≤Σ₂ R. The polynomial-closure inequality for Σ₃ = Pol(Π₂) gives R^ω ≤Σ₃ R^ω L R^ω, hence H ≤Σ₃ H'. Aperiodicity in Σ₃ gives P =Σ₃ P D D† P. Replacing the occurrence of H in the displayed D yields P ≤Σ₃ P'.

The same alphabetic insertion at the first and last P and at both occurrences of Q gives U ≤Σ₂ V. Indeed C and C† use letters in P, and d,c belong to Q. Consequently V^ω ≤Σ₃ V^ω U V^ω. Replacing P and both left C factors gives V ≤Σ₃ G. As V=V†, it also gives V ≤Σ₃ G†. Raise these comparisons to ω and apply them to the two outside factors of V^ω U V^ω. This proves X ≤Σ₃ Y. The ingredients are preorder congruence, continuity, aperiodicity of Σ₃ and the two polynomial-closure insertion inequalities. No full upper or saturation-completeness theorem is used.

The checker evaluates X as 313, U and Y as 64, (G†)^ω as 222 and G^ω as 212. Their respective actions on the paired M211 state names are the partial identity at (5,5), the arrow (5,4)→(4,5), the partial identity at (5,4), and the partial identity at (4,5). In particular XX=X and XY≠Y≠YX. V already evaluates to 313. Thus the original-alphabet Π₂ premise from 313 to 64 holds as well.

## Why these are the only possible stabilizers

Track each nine-letter word simultaneously in this input and in M211 × M211ᵒᵖ. In the generator order a,b,c,d,e,f,z,k,j its latter letter images are

    (1,24), (2,2), (3,4), (4,3), (5,6), (6,5), (24,1), (2,18), (18,2).

Old element 24 is ef and old element 18 is cd. The synchronized generated relation has 2,559 triples. For any true comparison from 313 to s, its finite simultaneous evaluation has old coordinates (a,b) over 313 and (c,d) over s such that (a,c) and (b,d) are among the 731 certified Σ₃ pairs on M211. For the opposite factor reverse the original witnesses and then apply the letter substitution. Do not combine preimages from different words within either endpoint.

Enumerating synchronized preimages and checking the old graph leaves just 15, 212, 216, 222, 227 and 313 as possible idempotent partners. Of these only 222 left-fixes 64 and only 212 right-fixes it. The source relations to 222 and 212 also hold by the explicit V comparisons above. This uniqueness uses verification of the known M211 graph, but no oracle for the new input.

## Screening

The [input pickle](research-cache/211-bilateral-trace/input.pkl) has 185,761 multiplication table entries, 20 action states, 92 live edges, nine generators and 14,437 reachable element/content pairs. The [design verification](research-cache/211-bilateral-trace/design-verification.json) binds it to the old graph and lists the twelve simultaneous old preimages of 313. The base-oracle complexity still depends on the number of pointed ratings.

1. Check 313→64, 313→222 and 313→212 separately in the first graph. At source 313 enumerate the full idempotent ratings having both outside idempotents. For each such rating test whether 64 belongs to its projected Π₂ row. A positive answer repairs the main pair immediately.
2. Enumerate other sandwiches and product repairs as well. Forced stabilizers for this fixed typed middle do not require every product derivation of the same graph pair to display the two stabilizers in one step. If the pair survives, bound the actual stopped downset with the all-element replacement rule.
3. Separately test the less expensive six-letter witness-trimmed M187 and, if needed, M395/M779. The latter is the disjoint union of M411 and M187. These inputs expose a one-sided support condition, whereas the nine-letter construction forces two distinct outside idempotents. The generator and report for the six-letter controls are recorded separately.

There is no established omission from a stopped graph for the bilateral input.

## Two refinements of the bilateral input

For M527 increment a cap-two counter on the b self-loop at point (2,2), position 4 in the 20-state array. Preserve the counter on all other edges. The finite run of V accumulates exactly one unit on its surviving input (5,5). Its power X has two units. In contrast Y from (5,4) to (4,5) has zero. The known source V is a genuinely nonidempotent scalar, even though its power and both outside stabilizers remain evaluable by the original-letter proof. The synchronized check leaves unique left and right stabilizers 241 and 230 for the true pair (359,65). Both differ from 359.

For M816 additionally delete the ten upper-shelf b self-loops and track the global count of b modulo saturation at two. Replace B₀ by e c d f in Q. Its alphabet still includes c and d. The same Σ₂ insertions and Σ₃ comparison prove X ≤Σ₃ Y. The words U and V now each contain precisely one occurrence of b. All P and Q factors, C and C† avoid b. Hence X, Y and both outside stabilizers have global tag two, whereas U has tag one. The local surviving path of Y still has zero increments. The true pair is (248,421), its unique possible genuinely comparable left/right stabilizers are 615 and 607, and the original lower comparison has U=66 and V=255.

**The original middle is impossible at every expansion rating over 248.** The global count is a monoid morphism to {0,1,2} with capped addition. Over any expansion alphabet assign each letter its scalar's tag. Total tag two means some tag-two letter occurs or two distinct tag-one positions occur. Thus all three tag fibers lie in BΣ₁. If a Π₂ pair over an arbitrary expansion has first endpoint over 248, its partner also has tag two. This excludes 66 and every alternative one-b middle for every such rating, including all choices of common outside ratings. The check does not exclude other middles such as the target 421, with global tag two.

The [counter verifier](../../experiments/sigma3_bilateral_counter211.py) evaluates daggered terms using the opposite simultaneous letter evaluation and checks the synchronized necessary upper. The [M527 report](research-cache/211-bilateral-trace/counter-527/design-verification.json) has 2,751 synchronized states and the [M816 report](research-cache/211-bilateral-trace/counter-816/design-verification.json) has 6,089. Their input tables have respectively 277,729 and 665,856 entries. Each report's directory contains the standard input pickle. Run M431 first to learn whether the pair or its common rating fails at stage one. M527 tests saturation on a source-only branch. M816 also excludes the entire one-b middle class at every stage.
