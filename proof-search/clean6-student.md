# First reading of the deletion proposal

Local review of `clean6-structure.md` (f5faaa77) and `clean6-deletion.md` (58bf9f6f), after the abstract, introduction, contents and §§3–6 of `clean-6/main.tex` (5db133db). These are file hash prefixes. This is a review of the mathematical plan. I have no rendered proposal on which to judge column distances or a complete proof to assess.

## What I understood before reading CHARLES.md

Given $j$ and $\mu$, I want $\mathcal T_j$. One profinite word of image $s$ must work below witnesses for **every** member of $F$. I remembered why from $aa,bb$ versus $aba,bab$ in §1.1. The algorithm computes the exact tuples occurring somewhere. Only after the top call may I shrink their sets. An inner membership test needs the entire tuple, including the exact set on which I propose to insert.

A tree specifies a finite monoid and which idempotent sets can still be used on each edge. A child's tuple is one possible member of the parent's corresponding set. Deleting a permission keeps that set coordinate. In the proof $X(u)$ is a family of tuples at one word and $O(X)$ should be its union over all words. The finite algorithm takes no word as input.

* In §3 I expect the recursive procedure, its termination proof even when trees grow, and the top call.
* In §4 I expect deletion at **each** word, then correctness assuming the theorem about adding an unrestricted edge. That theorem must preserve every old tuple at $u$ and pair each with the full set of child values above $u$. I want to see both uses together. A test for one tuple in this set justifies reversal. Taking the whole set with a single edge between two leaves gives the greatest-set claim of the introduction.
* In §5 I expect the proof of that theorem, including cuts, old insertions and limits. §6 can then test singleton pairs and recover a separator.

## First points of hesitation

1. “Why we can forbid insertion into the set we seek” (structure, line 18). If I seek the enlarged $G$, I still need the insertion from $F$ to $G$. When testing its premise, **why can I obtain the old $F$ at this very $h$ without using a strict insertion from $F$ anywhere on this edge?** Give the reason with the first test. Strict insertion loses right products, and multiplication cannot restore their number. Include what powers on other edges and limits do to this argument. The motivating test also needs $F^2=F$ (deletion, line 16).
2. “a pair $(s,F)$ at another” (structure, line 42). I read this as the same pair sought in $K$ on line 40. A new insertion into a set $K_0$ in the recursive call can instead have any eligible middle pair $p'$ from the restricted tree. Show the second call asking for $(p',J)$ with $(m',K_0)\in J$. Distinguish that local test from the eventual goal $(s,F)\in K$. I would like to follow one successful test back up, including which permissions are still absent.
3. “All recursive arguments are finite” (deletion, line 38). Why can the new edge to a copy of the old tree never perpetuate the recursion? I cannot infer termination from the decrease in the new level, since the copy contains old levels.

My quick test of lines 31–36 used $\mu(a)=0$ in $\{1,0\}$ with $0$ absorbing. Take $t=(1,\{1\})$, $m=0$. At level one I get $t$ at $\varepsilon$ even after deletion and $0$ at $a$, so I add $(1,\{1,0\})$. At level two the same test should fail. Only $\varepsilon$ has image $1$, and no word of image $0$ is below $\varepsilon$ for scattered subwords. The difference tells me exactly why the two independent tests must become one.

## Comparison with the current proof

I prefer this order. The current §3.1 example shows why I need the set with the image. It takes until §6.1 to see the actual finite recursive call. Here I can see that call and understand why the tuple grows before learning about finite approximation. The strongest potential saving is replacing the copying and repeated rounds of §5.4 with one theorem about adding an edge. The old insertion still has to lift to the full new set, and limits still need justification. I would keep the cyclic example of $D(a^4)^\omega\subsetneq D(a^\omega)$ precisely there. Whether the proof itself is shorter depends on the deletion, lifting and termination arguments.

## Follow-up after CHARLES.md

I read the worked example (9fbfdd43), revised structure (11650e3b) and the termination and lifting arguments in `clean6-finite-search.md` (5c5a0282). **I recommend this route.** The change simplifies what I must remember. One deletion supplies the recursive premise, the smaller relation in which to split an old value, and the induction hypothesis that pairs it with the full new set. I can drop the schedule of copied rounds from §5.4. The absorption calculation, finite approximation and forests remain substantial. The result also has a narrower scope than the old §6 theorem on arbitrary instructions. This is a local comparison of the plans, without manuscript approval or an independent correctness audit.

* Revised structure lines 18 and 40 resolve the question about the premise. Use the same count in the proof and in finite approximation. With $E=2^{H_{Y_e}}$, take $J=\{U\in E:|UE|<|FE|\}$ in finite-search lines 144–160. The baseline §4.1 shows that $J$ absorbs multiplication on either side and contains every strict output from $F$. Adding all pairs with this coordinate in $J$ to the restricted relation handles limits too. This avoids a second argument about units in $FEF$.
* The two reversals in example lines 39–46 resolved the main ambiguity. I can check $x^3\ne e$, see the first exclusion still in force, and follow $f\in\{y^3,f\}$ back to $e\in\{x,e\}$. In line 33 still use $(m',K')$ for the local premise, as in revised structure line 44. In the actual calculation $f=(1,\{e\})$ differs from the desired $(g,\{x,e\})$. In line 48 explain the upper word. Replacing one $a^4$ by $a^3$ in $(a^4)^{n!}$ leaves $a^{4n!-1}$. Prefixing $a$ restores $a^{4n!}$, whose limit is $a^\omega$. Equality of group images alone would not give equality of profinite words.
* Termination is now convincing (finite-search lines 105–123). The crucial stronger statement is that $X^-$ terminates even after any good root edges below level $i$ are added. That makes the new edge good. Counting only permissions at the root suffices because goodness of the original edge already covers the call on the enlarged child. Retain this distinction in the overview.

I checked the revised example (2d9dfc97). Lines 33 and 48 now distinguish the local premise and calculate the limit explicitly. Those changes resolve both objections. The proposed use of the right-product count throughout would address my remaining recommendation on proof organization.
