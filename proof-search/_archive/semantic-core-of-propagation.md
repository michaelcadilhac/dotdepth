# Moving a comparison through a product

The question for a positive class is whether **one** first word can have all the prescribed upper words. The operation that has to be computed is to put this question about a product in terms of questions about its factors. The obstruction is that new upper words can appear at a limit of longer and longer products. The main claim below identifies exactly how much has to be added to account for them, as far as all lower tests can see.

This is a proposed reorganization and strengthening of the compact argument, with proofs of the changes. It uses the usual compactness, cut transfer and finite factorization forest facts. No part uses address synthesis or strategy compression.

## What a pair forgets

Take the finite quotient on $a,b,x,y$ imposing $ab=ba$ and sending all words longer than three to zero. At the scattered-subword level, the image of $ab$ reaches the images of both $axb$ and $bya$ separately. The two target fibres are singletons. The only representatives of the source image are $ab,ba$, even among profinite words, and each works for just one target. Thus after forgetting the first word one cannot in general put even two comparisons together.

Here is the same difficulty inside the construction. Suppose $h$ supports several alternatives at level $j$. To insert a middle $z$ we will need, in pure order at $j\ge2$, the following diagram.

$$
 z\le_{j-1} h,\qquad h\le_j u_f\quad(f\in F).
$$

Start the lower question **at $z$**. Its requested upper word is the old $h$ with all its alternatives still attached. This accounts for the nested labels. Repeating this change of first word gives a tree. A vertex is one word, and all outgoing edges use it. Its children are chosen independently. Requiring two branches to meet again would ask a different question.

For a reader, the proof can now be told in three steps.

1. Cut and concatenate witnesses. These operations settle every fixed finite product.
2. At a limit, isolate just one possible source of new comparisons, a stretch of unbounded length between two repeatable pieces. Inserting a middle there is enough. The proof is a finite decomposition argument explained below.
3. To perform an insertion ask the preceding level for the diagram above. A strict gain shrinks the set of products in which the old label can occur. That makes the construction finite, even though words and lower theories can range over infinite spaces.

## The single identity to prove

Work in the free profinite monoid over a finite alphabet. Take $\mathcal C$ to be a quotienting lattice of regular languages as in the [propagation statement](pdf/positive-level-propagation.tex). Its hypotheses on the base comparison and set expressions enter the computation below. Write $P_1=\operatorname{Pol}(\mathcal C)$ and $P_j=\operatorname{Pol}(\operatorname{Bool}(P_{j-1}))$ for $j>1$. Write $V$ for the class inside this last polynomial closure, with $V=\mathcal C$ at the first step. A comparison $u\le_j v$ preserves all $P_j$ tests. Agreement on $V$ means agreeing on every test in $V$, including when $V$ is positive.

A family $B$ is a compact collection of words $x$ with finite labels $l$ and includes the unit pair. Labels lie in a finite ordered monoid, multiply with words and retain a prescribed finite observation of their word. More precisely, the designated observation is a monoid morphism of the label, constant on comparable labels. It includes $\gamma$ and recognizes $\{\varepsilon\}$ and each singleton letter. Write $B^*$ for finite products, $[B]$ for their closure. A family admits cuts if cutting a word lets us label both factors in the family with product at least the old label. Assume **$B^*$ admits cuts**. This is slightly weaker than requiring it of $B$.

Take a finite list of compact target submonoids $R_a$ admitting cuts. At a word $x$ let
$$
 D_a(x)=\downarrow\{r:(y,r)\in R_a,\ x\le_j y\}.
$$
Write $D(x)$ for the tuple. Attaching the questions to $B$, denoted $A(B)$, means keeping $(x,l)$ and adding any tuple of downsets $F\subseteq D(x)$. Call the new label $t=(l,F)$ and its finite monoid $N$. Multiply downsets by taking the downward closure of all pairwise products. The unit in each coordinate is the downset of the unit.

For a fixed $r$, membership in $D_a$ is closed by compact projection. Moreover **$D(xy)=D(x)D(y)$**. Transfer the cut of the source to an upper witness, then cut its target label. The reverse inclusion concatenates the witnesses. Consequently $(A(B))^*$ admits cuts. For a cut, first use the cut property of $B^*$, then attach the full $D$ to every generator of the two products. Use the unit atom for an empty product, since $D(\varepsilon)$ can exceed the downset unit. Passing from a monoid admitting cuts to its closure preserves cuts by approximating the two pieces in shrinking recognizable neighbourhoods. Their product is clopen and its points have the required factorizations.

Define $S$ to be the **least closed submonoid containing $A(B)$ and allowing the following move**. At $(H,t)$ with $H^2=H$ and $t^2=t$, choose $(Z,r)\in R_a$ satisfying
$$
 H\le_{\mathcal C} Z \quad (j=1),\qquad
 Z\le_{j-1} H\text{ and }H\le_{\mathcal C} Z \quad (j>1).
$$
Add $(H,g)$ with the same label except for
$$
 F_a\longmapsto F_a\cup F_a(\downarrow r)F_a.                 \tag{1}
$$
For pure order the $\mathcal C$ test is vacuous. At a genuine idempotent the two higher-step comparisons permit $H\le_j HZH$ by the insertion argument below. Substituting independently chosen old alternatives at the two ends proves (1). Thus $S\subseteq A([B])$. In particular every new label records actual witnesses.

**Claim.** After recording the $V$ theory of the first word instead of the word, and allowing smaller attached sets, the two families coincide,
$$
 \boxed{\quad A([B])\ \equiv_V\ S.\quad}                    \tag{2}
$$
Precisely, for $(x,l)\in[B]$ there is $(H,(l,F))\in S$ with $H$ agreeing with $x$ on $V$ and $F\supseteq D(x)$. The old label $l$ is unchanged. Nothing asserts $H=x$. Every lower question still has the same answers because its defining tests belong to $V$. The retained base value $\pi$ also agrees, since its coordinate fibres belong to $\mathcal C$.

This is the entire semantic induction step. One can specify it before defining procedures or the recursive syntax of labels. It deals with any admissible targets. In the proof of (2) there is no induction on procedures, no ground approximation assumption and no test for membership in a compact family.

## Why the actual construction stops

For $t\in N$ put $I(t)=NtN$, the set of possible products containing $t$. Products can only shrink this set relative to either factor. A strict move $t\mapsto g$ shrinks it strictly. Indeed $tg=gt=g$ and $g>t$. If $t=agb$, then $tN\subseteq agN$ while $gN\subseteq tN$, so finiteness gives $gN=tN$. Left multiplication by $g$ is an onto map of $tN$ since $gt=g$. It only increases points since $g\ge t=t^2$. Such a permutation fixes every point, contradicting $gt=g>t$.

Set $d(t)=|N|-|I(t)|$ and $b=\max d(t)$. Start at $Q_0=[A(B)]$. From $Q_n$ form $Q_{n+1}$ by adjoining all one-step insertions and taking the closed product hull. Then
$$
 (x,t)\in Q_n\quad\Longrightarrow\quad (x,t)\in Q_{d(t)}.
$$
Induct on $n$. Approximate a point of $Q_{n+1}$ by finite products with constant output label $t$. Every factor has depth at most $d(t)$. Old factors are covered by induction. For a strict new factor $g$ its premise $u$ already occurs at round $d(u)<d(g)$, so that factor occurs by round $d(g)$. Unchanged factors are old. Take products and limits in $Q_{d(t)}$. Hence $Q_b=S$, including **actual words**, without projecting. This conclusion is about the semantic families. It does not equate programs at different rounds on arbitrary inputs.

Each $Q_n$ admits cuts. For the induction it suffices that the finite products of old and new pairs admit cuts. In a new pair split $H=HH$ and locate the prescribed cut in one copy by common refinement. Give the intact copy $g$ and cut the other with the old $t$. The products dominate $g$ by $tg=gt=g$. This explains why there is no need for padded generators $Q_n\cdot\mathrm{Fresh}\cdot Q_n$ under the weakened hypothesis on $B^*$.

## From actual witnesses to one finite relation

Here is a useful way to separate compactness from the forest. Fix any finite observation $\rho$ by lower tests. At $j>1$ use a finite morphism with $V$ fibres. At $j=1$ take a finite ordered quotient recording tests of $\mathcal C$ in all two-sided contexts. Principal upsets then pull back to $\mathcal C$. At higher levels give the quotient discrete order. Finite products allow any desired finite list of tests. Write $p\preceq q$ for the resulting order.

**Finite approximation lemma.** There is a refinement $\eta$ of $\rho$ and a finite submonoid $E\subseteq\operatorname{im}(\eta)\times N$ with these properties.

* It contains $(\eta H,t)$ for every $(H,t)\in S$.
* Each $(p,t)\in E$ has an actual $(H,t)\in S$ at the projection of $p$ to $\rho$.
* If $(p,t)\in E$ is idempotent and $(Y,r)\in R_a$ with $p\preceq\eta Y$, then $(p,g)\in E$ for the move (1).

To see this, choose one quotient for each value of $d$, starting at the greatest depth and refining as the depth decreases. All refine $\rho$. A label $t$ is allowed at a point if its cell at the quotient for $d(t)$ meets $S_t=\{H:(H,t)\in S\}$. On the finest common quotient $\eta$ this defines $E$. Products work automatically. The quotient used to check a product is no finer than those checking each factor, and $S$ is multiplicatively closed.

At the turn of $t$, only strict moves need attention. The allowed cells for each outcome $g$ are already fixed. In any cell of the quotient for $g$ disallowed for $g$, consider all idempotent $H$ in $S_t$ in that cell and all $Y$ with $(Y,r)\in R_a$. No pair satisfies the actual insertion conditions, or $S$ would already allow $g$ there. These two compact domains have compact product. At level one each pair fails a test true at $H$ and false at $Y$. At higher levels each pair differs on some $V$ test, in one direction or the other. Finitely many such clopen rectangles cover the product. Refine by all these tests over all failed cells and moves at this depth.

Now if $p,t$ are idempotent and $t$ is allowed at $p$, power a representative from its chosen cell. Its label stays $t$ and its cell stays fixed. If $p\preceq\eta Y$, the selected tests rule out every failed cell for $g$. This proves the third property. The first two are immediate. The construction is for existence only. It never asks the algorithm to find these quotients.

## What the forest contributes

Fix this one $E$. For products with finite image $(l,p)$ under the old label and $\eta$, we show that every limit $x$ has an allowed $(p,(l,F))\in E$ with $D(x)\subseteq F$. This will prove (2), by projecting to $\rho$ and using compactness of $S$ over arbitrary finite lists of lower tests.

Apply the ordinary finite factorization forest theorem to the sequence of images of the atoms. Induct on the bounded height, taking the closure of the products of each image at each height. Leaves follow by compactness of $B$ and the first property of $E$. At binary nodes pass to a subsequence with fixed child images and convergent factors, then multiply. The empty product uses the unit atom.

Only nodes with arbitrarily many children remain. Their children have the same idempotent image $(l,p)$. Colour every possible child by an allowed label $t=(l,F)$ bounding its $D$. The colour must remain valid at a limit. This is easy because $D(x)\subseteq F$ is **open** by closed membership of each excluded label. On the compact domain of child limits take a finite clopen partition subordinate to these open sets, using induction for their availability. Thus a convergent sequence of children of one colour retains the bound. No continuity of $D$ is assumed.

A finite semigroup observation now does all the work. Any list of colours is a bounded list of retained letters and gaps, each gap between its own two short retained blocks of the same idempotent product $t$. Indeed some fixed length $m$ forces a nonempty idempotent interval by Ramsey on products between boundaries. Find such a block in the first $m$ letters. Keep the preceding letters and this block. If there is a later disjoint block of length at most $m$ with that product, keep one ending last and leave the intervening gap. Continue on the suffix, which has lost that possible short idempotent product. There are at most $|N|$ rounds and a bounded final suffix.

Omit gaps of zero children, multiplying their flanks directly. Along a subsequence fix this bounded pattern and retained colours, and take limits of the retained children and of each nonempty gap. Their product is $x$. Each gap limit $w$ has $\eta w=p$. Every actual upper $(Y,r)$ of $w$ at level $j$ satisfies $p\preceq\eta Y$ by the choice of quotient. The two flanks have bounds $F$ and the same allowed idempotent $(p,t)$. By finite insertion we may add each required $F_a(\downarrow r)F_a$. Multiply these separate enlarged labels at $p$ to get one allowed label dominating all of them, since every factor dominates $t$ and is absorbed on both sides by $t$. If there are no additions keep $t$. This bounds $D$ across the entire stretch by multiplicativity. Multiply the finitely many stretches and remaining letters. This proves the induction.

The forest therefore reduces the only potentially discontinuous operation, a limit of products of unbounded length, to a gap between equal repeatable boundaries. It needs neither a hierarchy of compact families nor the depth of a label in its own induction. It also avoids constructing auxiliary positive-language covers or their ratings.

## Reading (2) as a program

A table answers one question. Given finitely many additional outgoing requirements, which base values can the common root have? At an intermediate computation it must include the answers for its required family and may include only answers realized in a specified larger closed family. The larger family is a submonoid closed under weakening labels. It records the witnesses permitted for soundness. At the final query both families are all words with their action, so there is no slack. For pure-order ground proofs one can instead require a ground proof for every returned entry and use finite monoid closure at the bottom.

The only induction on level needed for computation is that an algorithm for these questions on $B$ yields one on $[B]$ when $B^*$ admits cuts. A question of level $i$ supplies a target algorithm taking further questions through $i-1$, whose required family is a compact submonoid admitting cuts. The current algorithm accepts arbitrary finite lists through its level. These quantifiers express the ability to ask for an upper word *with its own obligations*. They do not require enumeration of programs. Decoration just appends questions. Union and product act entrywise by union and all compatible label products, taking downward closure. The product rule uses the cut property of the required targets. On the permitted side only the forward product construction is needed. A decorated permitted family is closed under limits, products and weakening. The permitted targets need not admit cuts.

Use the hypothesis on $B^*$ from order zero onwards. A black box promised only for hereditary generators still requires the padded generators in the older proof. To evaluate a hull, set aside all top questions as $A$ and call the remaining list $C$. With no top question drop a level. Otherwise build $Q_0$ and the $b$ successive hulls above by the lower-level algorithm. At each round take the union of the old entries and the new entries before forming the next hull. New entries alone need not contain the unit. Their required families after each hull are the actual $Q_n$ and the common allowed family is the old allowed source family decorated using the allowed targets for $A$. At the end ask $Q_b$ for $C$. Equation (2) proves coverage since all answers in $C$ and the base value depend only on the lower theory. Soundness uses actual permitted witnesses throughout. This single argument can replace a separate ampleness induction for the decision theorem. If one wants the stronger theorem for arbitrary ample families without supplied programs, interpret the same steps as existential choices instead.

For a concrete implementation a finite expression tree suffices. Its leaves are literals or supplied algorithms. Its nodes take a union, attach a list of questions, form a hull at a specified order, or add the moves (1). To evaluate an attachment, append the incoming questions to the stored list and evaluate its child. For a hull, expand the bounded sequence just described, referencing only expressions already built and creating hull nodes at strictly smaller order. A move invokes the target with an attachment to the **previous** expression as parameter. The proof of termination is by induction on hull order for arbitrary total supplied children. In each bounded round the old expression is total, so the newly attached argument is total, the target call terminates and the lower hull constructor applies. This gives a finite syntax for a particular calculation. Replacing each child by its already evaluated empty-list table would lose the ability to ask a new question about the same witness later.

### One lower question performs a move

At $j>1$ attach **all of $C$** to the old $Q_n$. Call this family $W$ and use its algorithm restricted to questions through $j-2$. Ask the chosen middle target $R_a$ just one question, for an upper in $W$ at $j-1$. Select an answer $(r,X)$ and an element $(t,L_C)\in X$. Require $(t,L_C)$ idempotent. The actual answer gives one $z$ of label $r$ with $z\le_{j-1}h$ and that same $h$ carrying the whole label $(t,L_C)$. If the upper realizes a stronger label, weaken it first. Return $(g,L_C)$ after the base guard below.

For coverage use the actual $Z,H$ of the move and attach the full lower answers at $H$. These are idempotent by $H^2=H$ and multiplicativity. For soundness the program only knows finite idempotence, so it uses $h^\omega$ as the new source. The selected idempotent label $(t,L_C)$ persists by closed products. For ground proofs with the [original recursively generated labels and ground hypotheses](../all-level-compact-feedback-proof.md) use the usual pumping of a repeated prefix product on each arm to realize its powered label with a finite expression. The new arms use the insertion at this powered source. Keeping the whole list at $h$ removes the split and transfer of some requests by reversal. It may place several requests at one level in future calls, forfeiting the one-slot size argument.

### Why the base guard belongs to the joint answer

Assume the propagation hypotheses. The algorithm can form expressions from empty sets and literal base values by finite union, product, closed star and $\Phi$ below, and test emptiness of the result. Each $\pi$ coordinate has fibres in $\mathcal C$, and on any common idempotent $\pi$ value comparison in $\mathcal C$ is given by the finite relation on $\gamma$ images carried in the labels. Write $\Phi(X,Y)=\{q^\omega:q\in X\}\cap Y$.

* At level one let $X,Y$ be the separate traces for $t,r$ and require $t^2=t$. Use $\Phi(X,Y)$ provided $\gamma(t)\preceq\gamma(r)$ in the base comparison. This chooses $h^\omega$ and $z$ with the same idempotent base value and $h^\omega\le_{\mathcal C}z$. Replacing a whole unmarked copy of $h^\omega$ inside a marked product gives the insertion.
* At higher levels let $Y$ be the trace of the **joint** answer $(r,X)$ above. Use $\Phi(Y,Y)$, exactly its idempotent values, with the same finite comparison guard. Since $z\le_{j-1}h$, both have that same $\pi$ value. Thus $h\le_{\mathcal C}z$ and also $h^2\equiv_{\mathcal C}h$ by finite idempotence of $t$. An unrelated witness for $r$ at an idempotent value would not suffice.

For completeness of the insertion argument, $h^2\equiv_{\mathcal C}h$ gives stabilization of powers of $h$ in every base syntactic morphism by quotient closure. Stabilization propagates through Boolean operations and marked products. In a sufficiently long power, finitely many marks leave a long run of unmarked copies in a gap, where one copy can be added or deleted without changing the gap test. The same argument works inside contexts. Now $h$ and $z$ agree on the gap class of $P_{j-1}$, by the two comparisons at $j=2$ and by lower Boolean agreement for $j>2$. In a long power replace an unmarked interior copy of $h$ by $z$, leaving both flanks beyond stabilization for the test. This gives $h^\omega\le_{j-1} h^\omega z h^\omega$. The converse uses $z\le_{j-1}h$ and stabilization. These two words therefore agree on $V$. Replace one unmarked copy of $h^\omega$ by the latter word in a $P_j$ test to obtain $h^\omega\le_j h^\omega z h^\omega$. This argument never assumes stabilization in the arbitrary action monoid.

All guards apply to the full entries being returned. The actual moves pass them because $H$ is already idempotent. At level one $\pi(H)=\pi(Z)$ follows from preservation of the coordinate fibres. In pure order the base value is unique and the finite guard trivial. The alternative pure-order evaluator that starts at level two uses the content test there and the joint question from level three onwards.

### Starting and finishing

At order zero a graph on labels has edges $p\to pt$ carrying the trace for $t$. Compute projected limits of paths from the unit by union, product and closed star, including the empty path. The usual state elimination works because closed products of compact sets commute with passage to limits by subsequence extraction. The two bounds follow by multiplying required entries on one side and taking limits of permitted witnesses on the other.

For a literal source $w$ use its exact base value. For each requested target read its traces $X_r$ on the empty list, and write $d(r)$ for the designated observation. Put
$$
 L_w=\{r:d(r)=\mu(w),\ X_r\ne\emptyset\},\qquad
 E_0=\{r:\pi(\varepsilon)\in X_r,\ \gamma(\varepsilon)\preceq\gamma(r)\}.
$$
Test the latter membership by nonemptiness of $\Phi(\{\pi(\varepsilon)\},X_r)$. At levels at least two $w$ is isolated by positive tests, so use $L_w$. The literal action forces the representative to be $w$. At level one the uppers of $\varepsilon$ are precisely the $z$ with $\varepsilon\le_{\mathcal C}z$, giving $E_0$. The uppers of a letter $a$ are exactly $uav$ with both outside factors above $\varepsilon$ in this sense, by transferring all marked neighbourhoods and compactness. Use $E_0 L_a E_0$ by target cuts and products. Take downward closure and allow all weaker requests. All witnesses for the different obligations share the literal. The hull of the literals carries every word with its observed action.

Each round uses already constructed procedures and hulls at smaller order. The numerical bound is on semantic coverage, so no equality test on procedures or on compact sets is needed. Query the full hull with the full target at the requested level. Failure of covering is exactly a source in the closure of the input with one upper in the closure of each obstacle. In one direction every positive neighbourhood meets each obstacle. In the other, for each source missing an upper, compactness gives a positive neighbourhood avoiding that obstacle, then a finite subcover. Separation is the one-obstacle case.

## What remains essential

The finite labels describe which obligations a word already bears. The compact families say *which words* can bear them. The algorithm need retain only base values, but must continue to answer joint questions about the word before projecting. A bit can replace the base trace in pure order. Independent pair tables cannot replace the joint question. A finite idempotent label cannot replace an actual idempotent word without the powering and base argument. The finite relation in the forest is for proving completeness only. None of the auxiliary lower quotients needs to be computed.

Two tempting shortcuts explain the remaining distinctions.

* The full set of possible upper labels need not survive taking approximants. In pure order every finite word is isolated at level two. Take $x=(ab)^\omega$, $z=a$, at level two. Then $z\le_1 ab$ and $x\le_2 xax$. The target containing a factor $aa$ is available at $x$ and absent from every finite approximant $(ab)^{n!}$. Record this factor in the action. This is why a proof limited to concatenating the alternatives of the approximating words misses an answer.
* One might let the finite forest use just the actual projection of $S$ to an arbitrary lower quotient. At equality of two finite cells there need be no true comparison between their representatives. For an actual failure take pure order at level two, the literal generators, the full action target, and an observation recording content. In $S$ the source $a^\omega$ supports the idempotent label $(s,\{s\})$ for $s=\mu(a^\omega)$ by powering the literal pair. In the trivial lower quotient the middle $b$ is in the same idempotent cell. The finite rule would require the additional alternative $s\mu(b)s$, yet no word of action $s$ has a level-two upper containing $b$. The test for absence of $b$ forbids it. Thus the actual projection alone fails the finite insertion rule. The approximation lemma instead permits different precisions for different labels and requires an actual witness only at the prescribed initial precision. Precision cannot simply be discarded when the old questions are to remain true.

The suggested mathematical changes are the exact saturation statement with stabilization, the weaker cut hypothesis, the finite approximation lemma and direct limit proof, and the single lower query with all obligations attached. Trees and the order in which to introduce the objects are expository choices. The proof does not establish a minimality theorem for all possible algorithms.
