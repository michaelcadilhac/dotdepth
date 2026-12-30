# Paperman XII · Shorter proofs and monoid notation

[Frozen TeX](baseline/paperman-xii.tex) · [Frozen PDF](baseline/paperman-xii.pdf) · [Previous inventory](../x1-agreement/inventory.md) · [Previous scientific check](../x1-agreement/science.md#integrated-revision)

## Scope before editing

The baseline TeX has SHA-256
02f387d654cb6ac1f80b220fe0fa1ba3e1214f3e40cf55edf49f53fa22b8f7c1.
This expert-note revision keeps the [agreement hypothesis and power calculations](../x1-agreement/science.md#agreement-and-powers) and the [decisions and examples](../x1-agreement/science.md#decisions-and-examples). The three shorter arguments must preserve the following steps.

* [Equal ends and Corollary 5.1](../x1-agreement/science.md#forests-equal-ends-and-the-two-maps) use $\widehat{A^*}\times N$ for both contexts of a factor. The forest height is at most $3|M|$ for target $M$ of $\beta$. At fixed $j$ repeated end parts allow joining blocks, so splitting blocks of length two still leaves a bounded number. Extract all pieces together to factor $y$ with a block in $F$. Unless a singleton suffices, take the ends, interior and contexts together as $j$ grows.
* Fix $m$ with $Q_m(x)=Q(x)$ by excluding a recurring extraneous value along a sequence converging to $x$. Closedness of $F$ and product closure of its complement apply on the whole product. Induction for each $j\ge m$ concerns factors in $F\cap\overline{G^*}$. The two ends of a ternary decomposition place the whole node in $\overline{X^+}$. Equal ends gives a smaller-depth $p$ to which induction applies if $p\in F$. Otherwise $pzp\in F$ works with both pieces generated. At the common idempotent limit, eventual equality of the $Q_m$ values excludes both $R(p_j)$ and $Q(h)$ for a missing value. For $N=K_U$ and $K=K_S^n$, [attachment](../x1-agreement/science.md#generation-and-attachment) still needs $(p_j,s)\in\overline{G^*}$ to retain $s$ with the flanks.
* [Varying bases](../x1-agreement/science.md#finite-data-and-the-varying-base-search) allow a supplied $\eta$ satisfying $(*)$ with either oracle. With base separation and the exact class count, enumerate onto morphisms with that many target idempotents and test each fibre against its complement. Passing fibres imply constancy on classes. Powering preimages gives surjectivity on idempotents and the count gives injectivity. The distinguishing syntactic product onto its own image qualifies by Boolean and quotient closure and the same surjection. This supplies termination independently of the input morphism.

In Growth the substitution $F=XZY$ gives $PFBFQ=PX(Z\cup ZYBXZ)YQ$ under $PFQ\subseteq PFBFQ$. Equality of the union with $Z$ would force $FBF\subseteq F$. Thus the same strict enlargement justifies doubling. The multiplicity allowance $C=|K_S|2^{|K_S|}$ still includes premises and suffices for $n\le |K_S|$ since $Z\subseteq K_S$. In the algorithms $K_S$ uses the product image following reduction. The forest, factors, limits and generation witnesses remain proof objects.

The proposed edits preserve the argument. Checking the integrated source remains pending.

## Integrated check

I checked the [revised source](../../paperman-xii.tex) at SHA-256
8c938717a4a67b25e212b9412dc8ebdbb964326f9700e724757fb9ebe9d8125d
against the [brief](PROJECT-BRIEF.md) and baseline. The [diff](paperman-xii.diff) applies with zero fuzz and regenerates identically. All 84 references resolve among the same 50 labels in the same order. I checked the three passages on pages 2, 5 and 6 of the [PDF](../../paperman-xii.pdf) at SHA-256
b4d298dd1783ba21d072f6f00df4d3b50da4eb39ca066173f482390db445612f.
Excluding headings, TeXcount gives 116, 154 and 94 text words, down from 135, 188 and 153.

* **117–124.** Equal ends still requires an entry in $F$ in every nonempty factorization. The finite partition uses the word coordinates of 62 and the $N$-component. The minimal division and splitting of pairs give the bound at fixed $j$. Both simultaneous extractions remain, including both contexts in the second.
* **270–285, 299–332.** Defining all $Q_j$ together leaves the chosen $m$ fixed. Finiteness of $K$ supplies the recurring value at 281. Product closure of the complement in the ambient product gives the entry condition at 283. Theorem 2.5 supplies the depth decrease in both cases. Both pieces are in $\overline{G^*}$, and eventual equality at precision $m$ gives the required exclusion. At $N=K_U$ the graph equality at 299 still gives $s\in D_U(p_j)$ at 326.
* **348–360.** Either oracle works with the supplied coordinate. The exact-count search uses base separation. Each passing fibre test gives a base language, so the morphism is constant on agreement classes. Powering preimages gives the stated surjection and the count gives injectivity on classes of idempotents. The distinguishing product onto its own image has base fibres and separates those classes, proving termination.
* **Notation and consequences.** The graph and unit at 69–71 match. The finite component $N$ at 104–121 is distinct from the target $M$ used in $3|M|$. The subset contexts $P,Q$ at 289–294 give the growth identity above, applied at 332 to the four single-copy images in order. Mathematical $L$ denotes languages. At 153, 161, 253, 266, 305, 336 and 343 the explicit cardinalities preserve the reduction, premise, doubling and attachment bounds. Line 356 carries the product image into both algorithms. The [level-one argument](../x1-agreement/science.md#level-one-and-soundness-under-tree-maps), ordinary radius at 465 and general stopping rules at 549 require no additional inputs.

**Verdict.** The revised expert note passes this focused scientific check. No mathematical or algorithmic repair is outstanding.
