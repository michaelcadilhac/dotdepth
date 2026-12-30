# Finite checks for clean-9

Run `python3 -B clean-9/records/check-examples.py` from the repository root with Python 3.9 or later. The script uses only the standard library and requires assertions. All checks passed.

The lower computation keeps tuples intact until it reads the base image and slot $(0,j)$ of a depth-one tuple. The upper computation closes each generating inequality under every two-sided context and then takes the reflexive transitive closure. It checks compatibility and transitivity explicitly. For each element of the refinement it projects its entire upper cone before taking subsets.

## Two reversals in the cyclic group of order four

Take $a\mapsto g$ and $j=3$. Write $x,y,d$ for the successive lifts of $g$, and $e,f,1_{M_3}$ for their fourth powers, the units at depths one through three. The script stores only the tuples used in the derivation. Each tuple includes all its slots, and each insertion tests idempotence of the whole tuple. Write $I_{k,i}(t,m)$ for insertion of $m$ in slot $(k,i)$ of $t$.

1. Form $r=d^3 I_{2,1}(1_{M_3},y)$. Its projection to $M_1$ is $x^3$, and its slot $(2,1)$ is $\{y^3,f\}$.
2. These two facts about the same $r$ justify forming $q=y I_{1,2}(f,x^3)$. Its projection to $M_0$ is $g$, and its slot $(1,2)$ is $\{x,e\}$.
3. Thus $I_{0,3}(e,g)$ gives $\{1,g\}$ over $1$. Cubing gives the full group. Multiplication by powers of $x$ gives this set over every image.

For $j=2$ the script starts with $y I_{1,1}(f,x^3)$ and finishes with $I_{0,2}(e,g)$. For both values of $j$ the upper preorder on the group stays universal. Taking subsets gives all 64 pairs on both sides. This verifies sufficiency of the displayed branches without enumerating the higher monoids.

For comparison, at $j=3$ with depth limited to two, every $q$ at depth two has slot $(1,2)$ equal to the singleton lift of its base image. This holds for the unit and letters, survives products and cannot change by insertion since that slot would require a premise at depth three. Thus inserting $m$ at $(0,3)$ would require $t$ to be the singleton lift of $m$. Idempotence forces $m=1$, leaving the slot unchanged. Only singleton sets occur in that slot before taking subsets. This last observation follows from the rules directly.

## Factors of $aba$ and $bab$

At $j=1$ and depth one, full lower closure gives 119 tuples and 430 pairs after taking subsets. An independent enumeration takes each word of length at most four and records which of the seven nonzero factors have it as a scattered subword. Zero is always available by appending $aa$. All words of length at least four contribute only zero over zero before taking subsets. The enumeration gives exactly the 430 pairs.

On the original eight-element monoid the upper computation gives 440 pairs. The cone at zero includes both $aba$ and $bab$ since $aa$ and $bb$ have the same image. Transitivity carries the ambiguity to $aba$ and $bab$ themselves. There are two extra pairs at zero and four at each of those two words.

Refine by retaining all scattered subwords of either $aba$ or $bab$ and collapsing the remaining words to a sink. This is a monoid quotient since the discarded words form an ideal. It adds just $aa$ and $bb$ to the seven nonzero factors. The script checks the projection homomorphism and equality of the 430 projected pairs with the lower output. The projected cones over zero are $\{0,aba\}$, $\{0,bab\}$ and $\{0\}$.

Ten elements are necessary for equality here. Any such refinement must distinguish $aa$, $bb$ and $aabb$, all over zero. Identifying $aa$ with $bb$ already puts both targets in one cone. Identifying $aa$ with $aabb$ puts $aba$ above $bb$ by the chain $bb\le aabb=aa\le aba$ of images, while $bab$ is also above $bb$. Identifying $bb$ with $aabb$ gives the symmetric obstruction. These comparisons use only letter insertions in contexts and transitivity.

## Six monotone maps

For the example with a finite lattice take the group part trivial. With $a=022$ and $b=001$, multiplication from left to right gives $h=ab=011$ and $z=bb=000$, both idempotent. The pointwise test at level one yields $z\,R_1\,h$. Using just reversal at level two gives $h\,R_2\,hzh=z$. Requiring the forward pointwise comparison excludes this pair, and the script verifies that the whole resulting preorder respects the pointwise order.

These checks concern finite derivations and projections. They establish no general bound on depth or refinement size.
