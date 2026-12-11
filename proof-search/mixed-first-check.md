# Finite check for the mixed first step

Run `python3 proof-search/check_mixed_first_step.py` from the repository root.
Write a transformation by its three values on the chain $0<1<2$ and
compose in word reading order. The checker uses the pointwise order.

For $a=022$ and $b=001$, the generated monoid has six elements
$012,022,001,011,002,000$. Five are idempotent, and all six satisfy
$x^2=x^3$. With $e=(a^\omega b)^\omega$ and $t=b^\omega$, the checker
verifies $a^\omega=a\ge 012$, $e=ab=011$, and $ete=000<e$. The principal
upset of $e$ is $\{011,012,022\}$ and separates $e$ from $ete$.

The checker verifies closure, identity, associativity, the partial order
axioms, and monotonicity in both multiplication arguments. The eight upsets
form a lattice and are closed under the inverse image of every context
$x\mapsto uxv$. Thus their word preimages form a quotienting lattice
of regular languages. The same separator remains available after adjoining
any group base. In that lattice, $\varepsilon\le_C a^\omega$ because
$012\le a^\omega$ and idempotents evaluate to the identity in every finite
group. The terms $H=(a^\omega b)^\omega$, $z=b^\omega$ and $HzH$ are all
group-neutral. For a particular finite group of exponent $d$, any
multiple $r\ge 2$ of $d$ also gives finite representatives
$(a^r b)^r$, $b^r$, and $(a^r b)^r b^r (a^r b)^r$ with identity group
value and the same three ordered images $e,t,ete$.

The original saturated increment $a=122$ with $b=001$ generates eight
elements, six idempotents and ten upsets. For $H=(ab)^\omega$ it has the
same images $e=011$, $t=000$, and $ete=000$. Inserting the inner
$a^\omega$ in this version gives $\delta((a^\omega b)^\omega)=111$,
and its sandwich by $000$ still has image $111$.

The search exhausts ordered pairs $(a,b)$ of monotone self-maps on each
chain, including all pairs from every generated submonoid with the
inherited pointwise order. A pair is eligible when $1\le a^\omega$.
The failure condition is $e\not\le ete$ for the same $e,t$ as above.

| Chain size | All pairs | Eligible pairs | Failures |
| ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 0 |
| 2 | 9 | 6 | 0 |
| 3 | 100 | 50 | 1 |

The sole failure in this scope is $(022,001)$ on the three-state chain.
These counts concern the stated pattern on chains with the inherited
pointwise order.
