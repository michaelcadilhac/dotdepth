# An eight-letter comparison using an inner two-level witness

M1419 has eight generators and acts by partial transformations on 32 states. The three nested polynomial-closure comparisons below give the true pair (570,75). The action forbids the old letter a at all outer states, and a live path from outer state 4 to outer state 3 must use an entire gate interval with a nontrivial inner effect. The [literal generator and finite checker](../../experiments/sigma3_nested_gate211.py) produce the [input](research-cache/211-nested-gate/input.pkl) and [design report](research-cache/211-nested-gate/design-verification.json).

## Action

The outer states are the twelve old M211 states. On these, b,c,d,e,f have their old actions and a is undefined. For each of the three outer states 3,4,5 introduce an inner copy of the M187 action from [the six-letter controls](sigma3-trace-controls211-design.md). The copy for 4 has all twelve old states. Those for 3 and 5 retain only the old state set {2,5,8,11}. The six letters a through f preserve copies and act by the corresponding M187 letter on an inner state.

The entry i takes each of the outer states 3,4,5 to inner state 5 of its own copy. The exit o takes state 5 of each copy back to its corresponding outer state. From state 4 in the copy for outer 4, o instead takes the second exit to outer state 3. All other gate transitions are undefined.

For a gate-free word w, the action of i w o is either the partial identity on outer {3,4,5}, the singleton arrow 4→3, or empty. The verifier checks all three possibilities exhaustively. Without gates, the only outer states reachable from 4 are 1,4,7,10. The identity macro preserves these states wherever it is defined. Hence an outer run from 4 to 3 must contain a complete gate interval producing the singleton arrow. Its inner word sends 5 to 4. Every input element stabilizes under powering, as checked on the actual 1,419-element multiplication table.

## Original-alphabet proof

Use the six-letter terms X₀,Y₀ from the control construction. They satisfy X₀ ≤Σ₃ Y₀ and act on an inner M187 copy as the partial identity at 5 and the arrow 5→4. Thus K=iX₀o ≤Σ₃ K'=iY₀o, with K the outer partial identity on {3,4,5} and K' the arrow 4→3. Set

    H=cKe                  H'=cK'e
    P=(dHbf)^ω              P'=P dH'bf P
    Q=(ebcdf)^ω             U=P Q b Q
    C=d b H f              C'=d b H' f
    T=Q d Q b Q c Q         V=P C² P T
    G=P' (C')² P T          X=V^ω,    Y=X U G^ω.

Alphabetic insertion gives U ≤Σ₂ V. Congruence and the one-period replacement H ≤Σ₃ H' give V ≤Σ₃ G. As in the preceding construction X ≤Σ₃ X U X ≤Σ₃ Y. The scalar term values are K=43, K'=137, X=570, Y=75, U=75 and G^ω=679. The inner and outer terms use the same six letters, so the alphabet has eight letters in total.

At the outer level, the scalar 4→3 can only arise through a nontrivial gate macro. Constructing the inner pair does not by itself establish the existence of one actual first-expansion gate rating carrying both K and K'. Even if that joint rating first appears in E₂, the first-expansion common-internal-witness theorem at E₁ leaves the next outer ordinary transfer open. The construction also allows alternative ordinary derivations and changed middles.

## What to screen

There are 2,013,561 entries in the input table and 9,233 reachable scalar/content pairs. Check whether 570→75 is in the first graph and, separately, whether any source-43 rating contains 137. At each subsequent stage check actual full-idempotent eligibility and projected Π₂ premises. An individual inner pair (43,137) could be present at a different stage from the exact source rating one would use in the outer term. The design verification establishes neither a stopped omission nor a first-stage omission.
