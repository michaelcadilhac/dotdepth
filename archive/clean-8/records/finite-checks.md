# Finite checks for clean-8

Run `python3 -B clean-8/records/check-examples.py` from the repository root with Python 3.9 or later. The script uses only the standard library. All checks passed.

## Reversal in the cyclic group of order four

The script follows a successful branch at levels two and three. At the second reversal it checks the old pair $x^3$ and membership of $f$ in the new set in the **same** tuple. Both copies of $X^-$ retain the bound $16$. A singleton unit has every subset as a right product, so the script checks the three successive bounds $16,2^{64},2^{4\cdot 2^{64}}$ by their exponents. Cubing the outer result gives the full group.

For $H=\{1,g^2\}$ the four right products give a different inner bound. The reversed problem with bound $4$ yields $(1,\{e,(1,H)\})$. At $16$ only the four powers of $x$ occur inside. Identifying these with the cyclic group lets the script enumerate the outer level-one output and verify that this tuple is absent.

## Two level-one coordinates supplied by the same monoid

The recursion and simultaneous closure agree for every pair of integer bounds from $0$ through $2^{|M|}$. The methods share multiplication and insertion arithmetic. A pattern records which strict insertion sources remain available on each coordinate.

| Monoid and letters | Bound pairs | Patterns | All subsets of strict sources |
| --- | ---: | ---: | ---: |
| 14 labelled tables of orders 1–3, identity fixed, all elements as letters | 950 | 163 | 941 |
| Cyclic group of order four, one generator | 289 | 9 | 16 |
| Total | 1,239 | 172 | 957 |

Only the simultaneous closure test takes arbitrary subsets of sources. In all 957 cases the script recovers the same closure by testing each source $F$ against the closure with counts $\le c(F)$ excluded on its coordinate. Every lost tuple has count strictly below $c(F)$ there. For each strict insertion tested, the whole tuple also loses right products compared with its idempotent power before insertion.

## Other examples

In the factor monoid of $aba,bab$, level one gives 119 pairs. Taking subsets gives 430 pairs, exactly those obtained by scattered subwords. The maximal sets at zero are $\{0,aba\}$ and $\{0,bab\}$. The right-product inequalities pass on all subsets of this monoid and the six monotone maps. The three-state calculation exhibits nonzero values with opposite $c$ bits under the separate tests. The unary quotient and cyclic group of order three also pass their arithmetic checks.

These tests concern finite outputs and individual branches. They do not compute full higher-level outputs or establish preservation at each profinite word, the logical comparisons or termination.
