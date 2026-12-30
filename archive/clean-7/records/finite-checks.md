# Finite checks for clean-7

Run `python3 clean-7/records/check-examples.py` from the repository root with Python 3.9 or later. The script uses only the standard library. All checks passed.

- In the cyclic group of order four, the script follows one successful branch at each of levels two and three. At the second reversal it checks both coordinates at the same tuple, including membership of $f$ in the new set. It checks the three exclusions on the innermost source, including the inherited exclusion in both copies of $X^-$. The unit and letter products survive. Cubing the outer result gives the full group.
- For two distinct level-one edges to leaves, deletion and simultaneous saturation give identical tuple sets. This covers all 14 labelled monoid tables of orders one through three with identity fixed and every element available as a letter (941 permission choices), plus the cyclic group of order four with one generating letter (16 choices). The enumeration omits permissions incapable of a strict insertion. For every single deletion, each lost tuple has strictly fewer right products on the affected coordinate than the deleted source set. The two methods share multiplication and insertion arithmetic.
- In the factor monoid of $aba,bab$, level-one saturation gives 119 pairs. Its 430 pairs after taking subsets agree with independent enumeration by scattered subwords. The maximal sets at zero are $\{0,aba\}$ and $\{0,bab\}$. The right-product inequalities also pass on all subsets of this monoid and the six monotone maps.
- The three-state calculation confirms that the proposed separate tests would mix nonzero values with opposite $c$ bits. The unary quotient, cyclic group of order three and monotone-map examples pass their finite arithmetic checks.

These tests do not enumerate the full higher-level outputs, evaluate profinite words, or establish the claims about limits, logical comparisons, pointwise deletion or termination. Those require the mathematical argument.
