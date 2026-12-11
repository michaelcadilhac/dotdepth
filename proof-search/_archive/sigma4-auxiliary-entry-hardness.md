# One exact auxiliary-table query already contains Σ₄ separation

**Theorem.** From any finite morphism α:A*→M and two distinct scalars s,t, one can effectively construct a finite content-compatible morphism θ and three idempotent scalars e,f,r of θ with the following properties. Put W=Σ₄[<], C=Σ₃[<], and B=BΣ₂[<].

1. The upper item (e,F) for F={e,f} is genuinely W-sound, with an explicit pair of FO-equivalent idempotent ω-term witnesses. Also F²=F.
2. There is a z of scalar r and a C-upper w of z realizing (e,F) if and only if (s,t) is a genuine W-pair for α. Equivalently, the exact semantic U entry with anchor r and family ↓{(e,F)} holds exactly in this case.
3. Already the weaker condition that some source for (e,F) has a common B type with a point of the r-fiber is equivalent to the original pair. It is also equivalent to asking for a source for (e,F) in one specified Σ₂ region. In positive cases all the words in the certificate may be chosen idempotent with exactly the same alphabet content.

Thus an algorithm that decided this individual auxiliary query on previously certified upper items would decide unrestricted Σ₄ separation. The reduction concerns the semantic query. A positive calculus may bypass particular U items or establish their consequences by a different rule.

## A parser with a shared pair of terminal scalars

Extend A to Γ by adding distinct symbols ℓ, b, p, | and $. The first two are start markers. In formulas below juxtaposition is word concatenation and | is a literal gate marker. A first-branch frame is ℓ pⁿ | u $ with u∈A*. A second-branch frame is b pⁿ $. All start markers reset the machine from every state. At the end of a well-formed last frame, let the terminal outcome be one of the symbols E,F₀,R₀ according to the following rules.

- A first-branch frame with odd n gives R₀. With even n it gives E if αu=s, F₀ if αu=t, and a dead outcome otherwise.
- A second-branch frame gives E or F₀ according as n is even or odd.

For specificity, use two parity states before the first-branch gate, two parity states for the second branch, states (i,m) for the first-branch data with gate parity i and current scalar m, the three terminal states and one dead state. A start resets to the corresponding even parity state. In parity states p toggles parity, the gate takes first-branch state i to (i,1), and $ finalizes the second branch. In the data states a∈A right-multiplies m by α(a), and $ finalizes the first branch. Every unspecified nonstart transition goes to the dead state. From a terminal or dead state all nonstart transitions go dead. Thus a word without a start fixes the dead state, and cannot act as a constant map to any of the three terminals. A word with a start acts as the indicated terminal constant exactly when its suffix from its last start is a well-formed frame with that outcome.

Take θ to be the transition morphism synchronized with content in Γ, with reachable image. Choose a fixed finite prefix d containing all Γ letters. Denote by e,f,r the constant maps to E,F₀,R₀, respectively, each with full content Γ. They all occur by prefixing appropriate well-formed frames by d. Among these three scalars xy=y since the terminal map applied last determines the result. Hence e,f,r are idempotent and F={e,f} is an idempotent subset. The downset of the inner item (e,F) is itself an idempotent family under the table product: every product lies below (e,F) and the top item is its own square.

The two explicit profinite words

    (d b p^ω $)^ω,       (d b p^(ω+1) $)^ω

have θ-images e and f respectively. Every finite FO recognizer is aperiodic, so the two words are FO-equivalent. Both are idempotent of full content. This supplies a common W source for F before the auxiliary question is asked.

## Positive and negative cases

If (s,t) is a W-pair, choose profinite u≤_W v over A of the indicated scalars. Form three first-branch words

    w  = (d ℓ p^ω     | u $)^ω,
    v′ = (d ℓ p^ω     | v $)^ω,
    z  = (d ℓ p^(ω+1) | u $)^ω.

Their θ-images are respectively e,f,r. Closure of the comparisons under multiplication and idempotent power gives w≤_W v′. The first and third words are FO-equivalent, so z≤_C w and they have the same B type. Together with w≤_W w this gives the full U entry and the weaker base-coincidence condition. Each word is an idempotent of full content.

For the converse, consider the language of valid final first-branch suffixes

    R = Γ* ℓ {p}* | A* $.

Each gap is alphabet-testable, including the empty end gap, so R belongs to Pol(AT)=Σ₂[<]. Every finite word of scalar r belongs to R. A profinite point with a B type shared by some point of the r-fiber therefore lies in cl(R), and the same is true of any C-upper point of the r-fiber. All W-upper points of a source in cl(R) stay in cl(R). [Place, Theorem 3.8](https://lmcs.episciences.org/4978/pdf#page=11)

If the original pair is false, choose a W separator K of α⁻¹(s) from α⁻¹(t). Regard K as a Γ-language by requiring that only letters of A occur, which preserves W. Then

    Γ* ℓ {p}* | K $

belongs to W by marked products. Among finite words in R, it includes the entire θ-fiber e intersected with R and avoids the entire θ-fiber f intersected with R. Indeed any such last first-branch suffix is uniquely determined: its data part contains only A and its unary gate part only p. The two terminal constants on this branch require even gate parity and original data scalar s or t, respectively. Passing to clopen closures proves that no e-source in cl(R) can have a W-upper f. This excludes the full U condition, the base-coincidence condition and even existence of an upper-item source in this single prescribed region. In positive cases the displayed w lies in cl(R), completing all the equivalences.

The gate region also has a finite-base formulation. In a DFA for R, ℓ resets all states to the state expecting the unary gate, after which an accepted complete first-branch suffix brings every state to the same accepting state. Every accepted word contains such a reset. Therefore the syntactic morphism of R sends all words in R to one constant accepting transformation, an idempotent, and its fiber is exactly R. Its fibers are in B because they are Boolean combinations of quotients of R. The base used to specify the localization can consequently be a single finite B quotient and one of its idempotent cells. Full content had already been synchronized in θ before specifying this cell.

**Variant with a proper sandwich conclusion.** In the preceding parser F{r}F=F. If one also wants the U-to-S rule at the displayed entry to have a strictly larger algebraic conclusion, add a bit to the parser state. A valid odd first-branch completion sets the bit permanently to 1. All other transitions, including both starts, leave it unchanged. Choose d to start with a second-branch reset and to contain every Γ letter without ever completing an odd first branch; for instance b p | $ followed by all A letters, then ℓ b. The same words and proofs work, with e and f now sending every parser head to E and F₀ respectively while preserving the incoming bit. The transformation r sends every head to R₀ while setting the bit to 1. These three transformations are idempotent, F²=F, and ere sends all heads to E with bit 1, so ere∉F. Every word of scalar r must still end in a valid first branch, and the original lifted separator still separates the e and f fibers in R. The output F∪F{r}F from the queried U entry is now algebraically larger than F. This does not claim that the resulting larger S item could only be obtained through this particular U entry.
