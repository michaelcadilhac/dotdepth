# Lower observations alone can leave a false simultaneous support forever

**Claim.** Fix $j\ge 2$, $V=\Pi_{j-1}[<]$, $W=\Sigma_j[<]$. There is a finite input $\mu:A^*\twoheadrightarrow M$ satisfying $x^2=x^3$ for which no refinement by finitely many Boolean combinations of lower tests admits sound simultaneous supports satisfying the scalar triangle and product inclusions. This includes the joint lower separators of all nonpairs in the current refinement, repeated any finite number of times. This concerns the observations retained in the output. It does not rule out computing a richer output with a lower separation oracle.

## A general obstruction

Suppose $h_1,h_2$ have the same image $s$ and agree on every lower test. Suppose $h_i\le_W k_i$ with images $r_i$ of $k_i$, but no word of image $s$ has both upper images. Every refinement by lower tests gives the same state to $h_1,h_2$. Indeed, even the syntactic observations agree since left and right quotients of lower tests are lower tests. The forest lemma forces both $r_i$ into the support of this state. That support cannot be sound.

Start at $M$ and repeat the following refinement. Compute the least supports by products and the scalar triangle on the actual finite monoid. Add the syntactic morphisms of the support fibres and arbitrary finitely many lower tests, including a joint observer for all lower nonpairs if desired. Support fibres are already recognized by the current monoid, so their syntactic morphisms do not split any state. Tests on the canonical monoid alphabet pull back to lower tests by sending each input letter to its current value. Thus the obstruction persists at every stage. By monotonicity under refinement the projected readouts eventually become constant, as they are subsets of the finite set $M\times 2^M$. In particular even arbitrarily long plateaux can be false. See [the scalar forest and monotonicity lemmas](../future/continuations/raffinement-expansions-stables.tex).

## A uniform example

Use the words and languages from [the mixed-corner proposition](../src/main-fix.tex) (label `prop:mixedcorners`). Start at $A_1=\{a\}$, $D_1=\{\varepsilon\}$, $u_1=\varepsilon$, $v_1=a$. Adjoin a fresh $c_i$ at each step. With $p=v_i c_i$, $q=u_i c_i$, set
$$
u_{i+1}=p^{\omega+1},\qquad v_{i+1}=p^\omega q p^\omega,\qquad
D_{i+1}=A_{i+1}^*\setminus A_{i+1}^*c_iD_i c_iA_{i+1}^*.
$$
Then $K=A_j^*\setminus D_j$ is in $W$, $u_j$ fails $K$, and $v_j$ passes it. Indeed a gap between consecutive delimiters changes from $v_i$ to $u_i$ at the inserted copy. By induction $q\le_{\Sigma_i}p$, so polynomial insertion gives $u_{i+1}\le_{\Sigma_{i+1}}v_{i+1}$ and multiplication gives the reverse comparison at $\Sigma_i$. Thus $u_j,v_j$ agree on all lower tests. The automaton for $D_{i+1}$ waits for the first delimiter, then runs the $D_i$ automaton on successive gaps, rejecting permanently on closing an accepting gap. All other states accept. A word containing a delimiter sends every surviving run to the same suffix state, so its square and cube act identically. For other words use induction, starting with the two-state empty-word test.

Take three disjoint copies of $A_j$ and two fresh brackets. On data words record the product of the three automaton actions, ignoring letters from the other copies. Record a left bracket only at the beginning and a right bracket only at the end. Any malformed word has value zero. Formally the valid shapes are data, left bracket then data, data then right bracket, and fully bracketed data. Store shape and data action, with the empty word distinguished so that illegal concatenations are detected. In a fully bracketed word retain only its three acceptance bits for $K$ and identify patterns $100$ and $010$ into one class $s$. This is a congruence since every nonempty exterior context kills a fully bracketed word. Take the reachable image. Bracketed elements square to zero, and the data part satisfies $x^2=x^3$ by the automaton argument.

For a bit string $b$, let $w_b$ be the fully bracketed concatenation of the three copies of $u_j$ or $v_j$ according as the bit is zero or one. Take
$$
h_1=w_{100},\qquad h_2=w_{010},\qquad
k_1=w_{101},\qquad k_2=w_{011}.
$$
The two sources agree on all lower tests and have image $s$. Both comparisons follow by changing the third coordinate. Each bit being one is a $W$ test by inverse morphism under erasure. A common source would have to have zero in the first coordinate because of $k_2$'s image and zero in the second because of $k_1$'s image. Neither pattern in $s$ allows this. The argument applies to profinite fibres since all these tests and pattern classes are regular and have clopen extensions.

This proves the obstruction for simultaneous supports. Each of the two individual directed pairs is genuine. No failure of a scalar pair readout alone follows from this example.

[Initial design checkpoint](direct-obstructions.md)
