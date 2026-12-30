# What must be remembered at a word?

[Manuscript](../main.pdf) · [Source](../main.tex) · [Revision history](revisions.md) · [Mathematical checks](science.md#f10-greatest-sets-marked-cuts-and-unchanged-insertions)

This pass starts from [F](f.sha256). A reader comparing the versions can begin with Theorem 5 on page 6, Lemma 13 on page 13 and the application to reversal on page 23.

## One greatest set, two uses

For each word $u$, Theorem 5 identifies the greatest set in $P(u)$. In the recursion, a word can have several values $l$ in $R(u)$. Fix **both** $u$ and $l$. The first coordinates of $C(u)$ must be exactly $R(u)$, and for each $l\in R(u)$ the greatest member under inclusion of
$$
\{F\mid (l,F)\in C(u)\}
$$
must be $D^S_{\mathcal W}(u)=\bigcup_{u\leq_{\mathcal W}v} S(v)$. If $l$ is absent, the family is empty. If $l$ occurs and the union is empty, the family consists of the empty set.

The student compared the old pair of inclusions, the greatest-member statement by itself and the statement followed by (8). We chose the third. For every $J\subseteq H$, some available $F$ contains $J$ exactly when $l\in R(u)$ and $J\subseteq D^S_{\mathcal W}(u)$. The singleton $J=\{t\}$ answers the reversed insertion question, including the version with a group constraint. An arbitrary $J$ gives the final output. Taking $J$ itself as an available set would assert more than we know. Nor can we fix only the image of $u$. Example 2 gives two witnesses of image zero whose sets cannot be combined.

## Decisions on vocabulary

| Suggestion | Decision and reason |
| --- | --- |
| Convergent sequences or a general topology | [The original article](../../../src/main-flawed.tex) presents a profinite word as an equivalence class of sequences. [Clean-4](../../clean-4/main.tex) uses tuples and clopen sets. Keep the tuples as the eventual images of a sequence. They avoid a quotient construction and make simultaneous agreement under finitely many morphisms explicit. |
| Clopen sets, neighborhoods and extensions | F had already replaced these with recognizable sets, finite images and closures of regular languages. The revision explains why the restriction to finite words determines a continuous morphism. The closed singleton $\{a^\omega\}$ is not recognizable, since the sequence $a^{n!}$ converges to its member without entering the singleton. |
| Closed graph, closed preorder, projections | Write the implication for convergent sequences. The existence of a witness is preserved by taking a converging subsequence of witnesses. This is the use of compactness that a bare projection would conceal. The inequality is preserved at the limit. Calling the comparison continuous could suggest that its truth value must eventually agree with the limit. |
| Compactness and the least closed submonoid | Keep both. The finite-subcover argument gives a uniform finite choice of languages. The notation $[B]$ includes the unit and is used repeatedly. Its construction is given explicitly by finite products followed by limits. |
| Full support and a word carrying a value | Use $D(u)$, the images above $u$, or the values of $S$ above $u$. Write $F\in P_n(h)$ or $t\in Q(h)$ where the type matters. |
| Sound coordinate | Use the inclusion (11). It is a hypothesis before each round. It provides the two witnesses in Lemma 26. It alone says nothing about attainment. Theorem 16 first produces a superset, then uses the inclusion to conclude equality. |
| Strict update | Allow all insertions. An unchanged value is already present. A new triple still requires a strict enlargement in the rank argument. This removes the separate condition without changing a round or its bound. |
| Reserved coordinate | Use the image under $\delta$. It must remain outside the sets and must be read from the value. The regular representatives in Theorem 36 need only preserve group images. |
| Factorization property | Keep the name for $S(uv)\subseteq S(u)S(v)$. Splitting every value at each prescribed cut is the content of Lemma 20. The other inclusion follows from multiplication. The unit requirement remains explicit. |
| “Collects” | Replace the definition with the greatest-member equivalence above. In a reversed comparison say which relation supplies the value at the first word and which supplies the values above it. |
| Rounds and safety in the termination proof | Keep them. A round uses the preceding relation for all its insertions. Safety concerns termination even under specified additions of lower index. Ordinary termination of the original list would not give the induction step. |

## Other proof changes

* **One cut with or without a letter.** Lemma 8 now treats $u_1 c u_2$ with $c\in A\cup\{\varepsilon\}$. The same subsequence supplies both factors. With $c=a$ and both outer words empty we obtain the formula in Lemma 22, without constructing an auxiliary separating language. Insertion at $\varepsilon$ needs only $\mathcal V\subseteq\mathcal W$.
* **One fixed word.** Lemma 18 uses one subsequence. Each closed set met infinitely often contains its limit, and the list is finite. Lemma 19 retains the intersection statement. A finite morphism can exclude all values missing at a prescribed $u$ at once, so the enlargement agrees exactly there. It can add values elsewhere. No algorithm for constructing these refinements is assumed. The forest proof still needs a single bound throughout a product of preimages.
* **Several factorizations of one limit.** Lemma 20 chooses one subsequence on which the factors in finitely many decompositions converge as prescribed. The same observation handles the final cut of a limit of products.
* **One factor inside an idempotent power.** Only Lemma 26 needed $h^{\omega-1}$. We removed that operation from the preliminaries. For $u=h^\omega$, take a convergent subsequence of $h^{n!-1}$ with $n\geq2$ and call its limit $v$. Then $vh=u$, hence $u=vhu$. Every positive power has the prescribed idempotent value $t$, so both $v$ and $u$ still have it. This gives the two outside words needed for insertion. Uniqueness of $v$ is immaterial.
* **Separation over a group base.** A language in the base meets $K_r$ exactly when its closure meets $\{u\mid r\in R(u)\}$. Apply compact separation once to the latter set and the empty word. Identifying every equivalence class met by the two sets was unnecessary.

See the [comparative student reading](../reviews/alternatives.md), [elementary arguments](elementary.md), [James review](../reviews/james-terms.md) and [Blondin–Pérez review](../reviews/blondin-perez-terms.md). The [finite checks](check-examples.py) include every family of subsets of a three-element set, every proposed greatest set, and both possibilities for membership of $l$ in $R(u)$. These 4,096 instances exercise the equivalence in Lemma 13, including empty families.

## Reader checks

The [revision record](revisions.md) links each reading to the changes that followed it. The [independent referee](../reviews/referee-terms.md) checked the proof and graded the changes against F. James assessed the articulation at 8/10 in F and 10/10 in O. Blondin–Pérez assessed it at 8.5/10 and 9.7/10 respectively. These are comparative judgments about exposition. The different scores reflect different readings. Both readers and the referee agreed that each retained change preserved or improved the manuscript. The [layout check](../reviews/knuth-terms.md) covers both editions.

### How much of the forest argument belongs in the overview?

The [partial reading of N](../reviews/student-n.md) asked why the blocks outside a replacement cannot leave arbitrarily many factors. The question is real. Two short blocks alone do not bound the remaining length. In Section 4.3 the first lies within a bounded prefix. Taking the rightmost disjoint repetition when possible eliminates that product from the short intervals in the suffix. The number of choices is finite at each node.

James favored previewing the selection. In a trial on pages 6–7, the comparative student and Blondin–Pérez preferred the existing division of work. The trial required a new length parameter before the forest argument supplied it, and saying that an idempotent is used only once obscured the distinction between its occurrences and its selection for a step at one node. We kept the reason for the uniform bound in the overview and the selection argument with its proof on page 18.

The [fresh student review of O](../reviews/student-o.md) accepted the full manuscript. The [layout report](../reviews/knuth-terms.md) and [revision record](revisions.md) give the page checks and optional wording suggestions.
