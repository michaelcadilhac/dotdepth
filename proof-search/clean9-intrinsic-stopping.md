# Stopping the lower computation without finite refinements

Research note for [clean-9, revision E](../archive/clean-9/main.tex). The numbering is that of the [frozen manuscript](../archive/clean-9/records/current.sha256). This argument replaces the use of the upper bound in §§3–4 and 7. It uses the lower soundness proof, the deletion and generator lemmas, and the greatest-set theorem of §5. In particular, the finite approximations used **inside the proof** of Theorem 20 remain.

## What to look for in the computed tables

Fix the cutoff $N\ge1$ and run §3.2 unchanged. Write $O_n=O_n^{(N)}$ throughout this note, even in the proof. Call the following an unresolved insertion at depth $n$ on $(k,i)$, where $k<n$ and $i>1$.

* We have $t^2=t\in O_n$ and $m\in O_k$.
* Write $E=t_{k,i}$. Replacing that coordinate by $E\cup E\{m\}E$ gives $r\notin O_n$.

This is necessarily strict. No comparison between witnesses is assumed. Many such insertions may be impossible. The question is whether they can account for a failure all the way to the cutoff.

The reason for the two indices is the following. At the same profinite word at which we want the middle $m$ of depth $k$, we need a set containing the input $t$ of depth $n$ above it. So the next step returns to the coordinates used for $m$, and adds one set of elements of $M_n$. The input $t$ can be obtained without inserting from $E$ on the chosen coordinate. We record this exclusion in case we return to the coordinates of $t$.

## The test

A row lists allowed triples $(k,i,E)$, where $E$ is an idempotent subset of $M_k$. Write $I(k,i)$ for all such triples on $(k,i)$.

1. Save $S_0=\varnothing$. Start row 1 with $R_1=I(0,j)$.
2. In row $n$, choose any $(k,i,E)\in R_n$ with an unresolved insertion from $E$ on $(k,i)$ at depth $n$.
3. Save $S_n=R_n\setminus\{(k,i,E)\}$. If $n<N$, start the next row with
   $$ R_{n+1}=S_k\cup I(n,i-1). $$

The saved rows belong to the current sequence of choices. Explore all choices. Rows store only insertion inputs. There are no new occurrence tables, and every membership query uses the original calculation at cutoff $N$.

**Stop and return $L_N$ if no sequence makes its $N$th choice.** Otherwise increase $N$. Reaching row $N$ with no choice available is a successful stopping test. Reaching the $N$th choice is inconclusive.

## Why failure forces all $N$ choices

For this proof only, say a family $P$ of Definition 16 at depth $n$ is detected if $P(u)\subseteq O_n$ for every profinite word $u$. The saved row $S_k$ will have an associated detected family $F_k$ at depth $k$. Its enabled triples may be a subset of the displayed row. The middle graph for each enabled coordinate $(k,i)$ of a current family is precisely $F_k$. The proof never requires the algorithm to compute these families.

Take $F_0(u)=\{\hat\mu(u)\}$, which is detected, and extend it by the full coordinate $(0,j)$ supplied by $F_0$ as in Theorem 20. If this family is detected, Theorem 20 gives at each $u$ its image together with the set of all images above $u$. Taking subsets gives $\mathcal T\subseteq L_N$. The other inclusion is Lemma 15.

Suppose therefore that $L_N$ misses a pair. Row 1 has an undetected family. Inductively suppose row $n$ has such a family, with the saved families detected as above.

1. **Make each remaining input essential.** Keep the middle graphs fixed. Choose an inclusion-minimal subset of the enabled triples for which the resulting family $P$ is undetected. By Lemma 19 there is a strict insertion generator with output $r\notin O_n$. Indeed units and letter images are present, and products and limits of detected generators cannot give a missing value in the finite monoid. Write its premises as
   $$ t^2=t\in P(h),\qquad h^2=h,\qquad E=t_{k,i},\qquad m\in F_k(z),\qquad h\le_{\mathcal V_i}z. $$
2. **Recover both premises.** Disable just $(k,i,E)$ in $P$ to obtain $F_n$. It is detected by minimality, and Lemma 18 gives $t\in F_n(h)$ at the very same $h$. Hence $t\in O_n$. Also $m\in O_k$ since $F_k$ was detected. If $i=1$ the saturation would already contain $r$. Thus $i>1$ and we have a legal choice. The enabled triples of $F_n$ are contained in $S_n$.
3. **Follow the missing comparison.** If $n=N$ we are done. Otherwise extend $F_k$ by $(n,i-1)$ with all inputs enabled and with middle graph $F_n$. The other added coordinates are inactive. Its enabled triples lie in $S_k\cup I(n,i-1)$. As $z\le_{\Sigma_{i-1}[<]}h$, Theorem 20 at $z$ gives a tuple $q$ of this extension satisfying
   $$ \pi_k(q)=m,\qquad t\in q_{n,i-1}. $$
   If the extension were detected, rule (11) would give $r\in O_n$. Thus the new family is undetected.

This proves the claim. In particular, the proof shrinks the lists further than the test may do. Keeping extra choices in the test is harmless. The crucial quantifier is that **one** tuple $q$ witnesses both requirements.

## Why the test eventually succeeds

Ignore the lower tables and permit any listed triple of level greater than one to be chosen. The resulting sequences depend only on the finite monoids and levels. They form a finitely branching tree independent of the cutoff. We show there is no infinite sequence. It follows by König's lemma that some length is impossible. Searching for the first such length even gives a computable advance cutoff, though the table test can stop earlier.

For the proof allow any finite number of inputs on a new coordinate, and remember for each coordinate the saved row it refers to. Earlier rows are immutable, so a row can be read with these references expanded. An entry consists of a level $i$, a finite positive count and a reference to a row $B$. Choosing it at level $i>1$ saves the current row with that count decreased by one, say $D$, discarding zero counts. Continue from $B$ with a new entry at level $i-1$ referring to $D$. All starting rows under consideration have only finitely many earlier references and no cycles.

Let $T_0$ consist of rows from which every continuation is finite. For $1\le a\le j$, let $B\in T_a$ mean that adjoining to $B$ one entry of level $a$ with any finite count referring to any $D\in T_{a-1}$ always gives a row in $T_0$. This is an induction on $a$.

**Claim.** A row belongs to $T_0$ if every level-$i$ entry refers to a row in $T_{i-1}$.

Otherwise take a counterexample minimizing its totals of remaining inputs at each level, lexicographically from $j$ down to 1. Follow the first choice of an infinite continuation, at level $i>1$. The saved remainder $D$ still satisfies the reference hypothesis and has smaller totals, so $D\in T_0$. In fact $D\in T_{i-2}$. For $i=2$ this was just proved. For $i>2$, append any level-$(i-2)$ entry referring to a member of $T_{i-3}$. This row still satisfies the reference hypothesis and is still smaller than the original row, since its decrease at level $i$ precedes the addition at $i-2$. Hence it belongs to $T_0$ by minimality. This proves the assertion about $D$.

The chosen reference $B$ belongs to $T_{i-1}$. Its extension by the new level-$(i-1)$ entry referring to $D$ therefore belongs to $T_0$. This contradicts the infinite continuation and proves the claim.

The empty row belongs to every $T_a$ by the claim applied to a single entry. The initial row therefore belongs to $T_0$. The smaller vector in this proof belongs to the **saved remainder**. The next current row can have larger totals. This is the same induction as in Lemma 21, applied to finite choices alone.

## Two useful refinements

**One integer per coordinate.** Use $c(E)=|E2^{M_k}|$ from Lemma 17. In the saved row one can discard every input $F$ on the chosen coordinate with $c(F)\le c(E)$. Lemma 18 still holds since each newly forbidden strict output has count strictly below $c(E)$. Enlarge the restricted family at every profinite word by all tuples below this count on that coordinate and apply minimality as before. Thus the only information needed on that coordinate is a lower threshold, initially zero, subsequently raised to $c(E)$. The termination argument allows decreasing a positive count by more than one.

**Small levels.** At level one the first row has no choice. At level two the second row has none. At level three the only possible levels of successive choices are $3,2,3,2,\ldots$. Each return to level three restores the previous level-three row with its chosen input excluded. Thus $1+2h$ suffices where $h$ is the number of distinct counts $c(E)$ of idempotent subsets of $M$ admitting a strict insertion. This is a sufficient bound, not a claim of optimality.

## Group bases

Use the bottom morphism $\theta$ and the automata of §7 at the same cutoff. Require $t\in Z_n^{(N)}$, $m\in Z_k^{(N)}$, and $\delta_t\preceq\delta_m$. Require a strict insertion $r\ne t$. In place of a missing output, require that the insertion transitions $s\xrightarrow{\varepsilon}sr$ are not all present. These transitions are checked in the actual saturated automaton.

In the proof use the property that every genuine strict generator of a family has all its insertion transitions. This implies detection in $O_n^{(N)}$ at every profinite word and in $Z_n^{(N)}$ at every neutral one. Indeed Lemma 19 gives approximating products, each labeling a path after replacing insertion generators by empty labels. Such a generator lies at an idempotent profinite word, hence agrees with the empty word on the group languages. At a neutral limit each group language containing the empty word therefore meets the path language, exactly as in Lemma 36. The depth-zero family has the property vacuously.

Minimize the enabled triples for failure of this property. Both witnesses of the missing generator are neutral, and their base images pass the comparison by (18). Deletion and minimality give the required $Z$ memberships. Level one would add the transitions immediately. At a higher level the extension gives $q$ at the neutral $z$, so if the extension had the property we would have $q\in Z_{n+1}^{(N)}$, again forcing the transitions. This proves the same sequence criterion. Read the answer from unrestricted reachability and project both components as in §7. The oracle for separation of the empty word remains necessary for the path test used here.

## Why equality of consecutive outputs fails, even at depths 3 and 4 for level three

Take $j=3$. We first show $L_3=L_4$ for every input morphism. We then give a binary instance where $L_4$ misses a pair. These claims concern the unmodified lower computation of §3.2.

### Which coordinates can matter

Here is a useful observation about a fixed cutoff. Every member of every set coordinate of an obtained tuple has itself been obtained at its own depth. Also, one can select any increasing subsequence of the steps forming a tuple, dropping the other steps. At each retained step apply the same selection of earlier steps to every set member. The resulting tuple has been obtained at the reduced depth.

To see both facts simultaneously, start with products of the letters and unit, then allow one layer of insertions at a time, closing under products after each layer. The assertions hold within each layer. The selections preserve multiplication. At an insertion above level one the previous tuple $t$ is a member of a set in the earlier $q$, and $m$ is a prefix projection of $q$, so both are already available by induction. New set members are products of earlier members with $m$. A selection omitting the changed step, or making the insertion non-strict, just gives the selection of $t$. If the changed step survives strictly, apply the selection to $q$ with its last step also retained. This gives exactly the required comparison, since the last set now contains the selection of $t$ and the middle is selected by the preceding steps. At level one select directly in both premises. The assertions pass to products, completing the induction.

At cutoff 4 the level-two set added at step 4 always remains the singleton of the unmodified letter-morphism value at depth 3. Indeed only level-one insertions apply at depth 4. Here all $\beta_d$ factor through $\mu$, by iterated singleton formation. Consequently one cannot strictly insert into $(0,3)$ in $M_3$. The comparison would give a diagonal input of scalar $s$ and middle $s$, with $s^2=s$. Thus the $(0,3)$ set in $M_3$ is always the singleton of the scalar.

Keep the following projections at depths 1, 2 and 3. In each case keep the scalar and project members of retained sets recursively.
$$
 A'=M\times 2^M\quad ((0,3)),\qquad
 B'=M\times 2^{A'}\quad ((1,2)),\qquad
 C'=A'\times 2^{B'}\quad ((0,3),(2,1)).
$$
The projected derivations use the following rules, besides the unit, letters and multiplication.

* In $A'$ an insertion is justified by a pair in $B'$ whose scalar is the middle and whose set contains the input.
* In $B'$ an insertion is justified by a pair in $C'$ whose first component is the middle and whose set contains the input.
* In $C'$ one can insert into the last set by the level-one rule with a middle from $B'$.

The usual idempotence condition applies. For an erased insertion we can use its previous tuple, by the observation above. Thus induction on the layers gives the projections by these three rules. Conversely every such derivation lifts to cutoff 3. Pad omitted sets at step $k+1$ by the singleton of the iterated letter-morphism value of the scalar in $M_k$. In retained sets lift members by the same prescription at their own depth. These sections preserve multiplication, hence idempotence. The first-depth projection of a lifted $C'$ value is the lift of its $A'$ component. Thus both comparisons lift with the exact required input and middle. This proves $L_4\subseteq L_3$, and the opposite inclusion is monotonicity.

### A missed pair

Over $\{a,b\}$ let $X$ require an even number of occurrences of $b$ and an even number of $a$'s between each two consecutive occurrences of $b$. Let $Y$ impose odd parity for both requirements. Take the joint transition morphism of automata for $X,Y$ and for the presence of $b$, restricted to its image.

Consider
$$
 u=(a^\omega b)^\omega,\qquad v=(a^{\omega+1}b)^{\omega+1}.
$$
Factorial approximants show that $u$ belongs to the profinite closure of $X$ and $v$ to that of $Y$. They agree at every logical level. Indeed for any profinite $x$ put $e=x^\omega$, $f=x^{\omega+1}$, $g=x^{\omega-1}$, using the limit of $x^{d!-1}$ for the last power. If $e,f$ agree at the preceding level then multiplication by $g$ gives agreement of $g,e$ as well. Polynomial insertion at $e$ gives $e\le_i f$ and $e\le_i g$ at the next level. Multiplication of the latter by $f$ gives $f\le_i e$. Induct from the trivial base. Apply this first to $a$, then use products and limits and apply it to $a^{\omega+1}b$. Thus $(\hat\mu(u),\{\hat\mu(v)\})\in\mathcal T$.

In contrast, every member of a $B'$ set has singleton second coordinate equal to the singleton of its scalar. This holds initially and by products, and a middle inserted into that set comes from the diagonal $A'$ component in $C'$. Hence each pair of scalar and individual second image read from $A'$ is a product of diagonal pairs and pairs
$$
 (e,eme),\qquad e^2=e,
$$
where $e$ and $m$ agree on presence of $b$. The last fact follows by lower soundness of the joint comparison at level two, where both presence and absence of $b$ are expressible.

If a changed factor has $e$ containing $b$, choose a representative $w$ of $e$. Since $e=e^2$, use $ww$ for the first $e$ on both sides. The gap from the last $b$ in the first copy to the first $b$ in the second has the same parity on both sides. This rules out a product with first image in $\mu(X)$ and second image in $\mu(Y)$. Otherwise all changed factors lack $b$ on both sides. Taking identical representatives at diagonal factors preserves the parity of the total number of $b$'s, again impossible. Thus the displayed pair is missing at both cutoffs.

## Scope

The test is sufficient, with eventual success. It need not recognize the earliest exact cutoff. The finite rows describe which previous comparisons could still matter. No new profinite objects enter the algorithm. The unrestricted length bound can be very large, and the test can branch over many histories. Removing the upper computation does not by itself show an improvement in running time.
