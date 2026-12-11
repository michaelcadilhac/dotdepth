# One operation to pass to the next level

The existing statement passes a list of classes, an order, a constructor for literal tables and a constructor for product tables. The following replacement passes **the ability to form closed products while preserving questions about the same word**. The questions grow by one rule at each step. The first part is draft prose for the note. The second part spells out why it works.

## Proposed statement

For a quotienting lattice $V$, write $u\le_V v$ if every language of $V$ containing $u$ in its limits also contains $v$ in its limits. Put $W=\operatorname{Pol}(V)$. The obstruction to covering a regular language $K$ against $L_1,\ldots,L_m$ is one profinite word $u$ in the limits of $K$ such that
$$
 \text{for every }a\text{ there is }v_a\in\operatorname{Lim}(L_a)
 \text{ with }u\le_W v_a.
$$
We shall keep the possibility of asking further questions about **that same $u$**. Answering the questions separately can lose the obstruction.

### What to assume at the start

Start with a quotienting lattice $\mathcal C$. Retain a tuple $\pi(u)$ of finite morphism values whose fibres belong to $\mathcal C$. Write $Q$ for the possible tuples, with products and limits taken coordinatewise. In particular $u\le_{\mathcal C}v$ implies $\pi(u)=\pi(v)$. The two assumptions concern the same idempotent value.

* **Which middles are allowed?** Supply a finite morphism $\gamma$ and a relation $J$ on its values. For $H^2=H$ and $\pi(H)=\pi(z)$ require
$$
 H\le_{\mathcal C}HzH \quad\Longleftrightarrow\quad
 J(\widehat\gamma(H),\widehat\gamma(z)).
$$
Equivalently, on that fibre one need decide $H\le_{\mathcal C}Y$ only for $H^2=H$ and $Y=HYH$. Indeed take $Y=HzH$ in one direction and $z=Y$ in the other. The finite tests translate by multiplication.

* **Which values can be shared?** Starting with $\emptyset$ and the singleton values of finite words, use union, product, limits of finite products (including the empty product), and
$$
 E(X,Y)=\{e\in X\cap Y:e^2=e\}.
$$
Decide emptiness of any such expression. The calculation uses expressions throughout. It never has to enumerate $Q$.

### Describing a word under further conditions

Fix a finite observation $\mu:A^*\to M$ including $\gamma$ and recognizing $\{\varepsilon\}$ and each singleton letter. A word may have several labels recording further conditions. Labels form a finite ordered monoid $L$ with a morphism $d:L\to M$ constant on comparable labels. A family consists of pairs $(u,l)$ with $\widehat\mu(u)=d(l)$, contains the unit pair and is closed under limits. It admits cuts if $u=vw$ permits labels on $v,w$ in the family whose product dominates $l$. Write $[B]$ for limits of finite products from $B$.

Initially there are no questions. Each available question $q$ about one word has a required reading $q^-$ and a permitted reading $q^+$, with $q^-\Rightarrow q^+$. A description of $B$ within $U$ is a program. Given a label $l$ and any finite conjunction $q$ of available questions, it returns an expression $X$ satisfying
$$
 \{\pi(u):(u,l)\in B,\ q^-(u)\}
 \ \subseteq X\subseteq \{\pi(u):(u,l)\in U,\ q^+(u)\}.
$$
Read a conjunction in the same sense throughout. The empty conjunction is true. We require $B\subseteq U$ and $U$ closed under products and decreasing labels. The families specify the guarantee. The program receives only finite data and programs, and must terminate on all admissible inputs.

**The operation to carry forward** takes a description of $B$ within $U$, where $B$ admits cuts, and returns a description of $[B]$ within $U$. It works for every such observation and label monoid. At the start the ordinary path calculation in the finite label monoid supplies this operation.

### One step

Start at $V=\mathcal C$ with the empty collection of questions. At any stage put $W=\operatorname{Pol}(V)$. Keep the current questions and add
$$
 \text{“Does }u\le_W v\text{ for some }v\text{ carrying at least label }r\text{?”}
$$
The finite data of the question are $r$ and a **previously available description** of $R$ within $S$ for the same observation, with $R$ admitting cuts and closed under products. Its required reading uses $(v,r')\in R$ for some $r'\ge r$, its permitted reading uses $S$. Add all these questions at once. Their target descriptions use only the old questions.

**Theorem.** The class $W$ is a quotienting lattice. Given the closed product operation for the current questions, one can construct it for the enlarged collection and compute, for each $s\in M$ and $F\subseteq M$, an expression whose value is exactly
$$
 \{\pi(u):\widehat\mu(u)=s,\quad
       \forall r\in F\ \exists v\ 
       (u\le_W v,\ \widehat\mu(v)=r)\}.
$$
Thus one decides $W$-covering and separation. Continue with $V=\operatorname{Bool}(W)$ and the enlarged collection. The base data stay fixed. No decision procedure for this Boolean class is needed.

Indeed the closed products of the letters and $\varepsilon$ with their images give all profinite words with their images. Use the old operation for this full target and the new one for the full source. Both bounds then coincide. Every question in the conjunction can have its own upper word. Only the source is shared.

## Justification and scope

**Same interface in fewer indices.** Tag each question by the round in which it was introduced. This grammar gives exactly the previous finite lists of requests. One request for a downset $F$ becomes a conjunction of the individual questions for $r\in F$. Conversely each question uses the principal downset of $r$. One program enumerates the finitely many labels and downsets when the whole table is wanted. The translations wrap the supplied target programs in the reverse direction, a recursion on earlier rounds. The empty list and repeated targets cause no difficulty. Required labels are tested by domination, since $R$ need not be downward closed. The two bounds cannot simply be replaced by a promise of exact answers for every auxiliary family. The construction only guarantees coverage of its required words and soundness in the permitted family. The collection is the one accumulated from the chosen base, not an arbitrary set of tests on $V$. Its history survives in the scope of the target programs.

**Domain of the operation.** Keep the original hypothesis that $B$ itself admits cuts. Accordingly, in the [compact construction](semantic-core-of-propagation.md) with old family $Q_n$ and fresh pairs $F_n$, call the supplied operation on $Q_n\cup Q_n F_n Q_n$. The units give the same closed products as $Q_n\cup F_n$. A cut of the middle idempotent $H=HH$ leaves one fresh copy intact and splits the old copy in $Q_n$. Cuts in the outside factors stay in the displayed family by products in $Q_n$. The variant using only $Q_n\cup F_n$ requires the stronger operation for generators whose finite products admit cuts.

**Literals require no additional input.** For each target read $X_r$ on the empty conjunction. Let $L_w$ be the downward closure of the labels with $d(r)=\mu(w)$ and $X_r\ne\emptyset$. Use the round in which **each individual question was introduced**, even in a later conjunction. For a question introduced after the first round, literal words are isolated by its positive tests, so use $L_w$. For a question introduced in the first round let $D$ be the downward closure of those $r$ with $1_Q\in X_r$ and $J(\gamma(\varepsilon),\gamma(r))$, where $\gamma(r)$ denotes the designated coordinate. Use $D$ at $\varepsilon$ and $D L_a D$ at $a$, with downward closure. Indeed $\varepsilon\le_{\mathcal C}z$ is precisely the base test at $\varepsilon$ on that fibre. Transferring all marked neighbourhoods gives the two exterior factors of an upper of $a$. Use cuts for coverage, products for soundness. Test identity membership by $E(\{1_Q\},X_r)$. For each literal satisfying every chosen test, return its singleton value in its labelled entry, taking unions. This reconstructs the old literal constructor uniformly.

**Changed base hypotheses.** The old finite comparison supplies $J(s,t)$ by testing $s\preceq sts$. The old operation $\Phi(X,Y)=\{q^\omega:q\in X\}\cap Y$ supplies $E(X,Y)=\Phi(\Phi(X,X),Y)$. With the old expression language one recovers the original theorem and input programs. With the smaller expression language use it throughout, including input descriptions. No converse translation of arbitrary $\Phi$ expressions is claimed. For $\mathcal C=\Sigma_1[<]$, the full class of scattered-subword upward languages, $J$ is constantly true. Every permitted projection is trivial since the fibre containing $\varepsilon$ contains all words. Yet no finite morphism determines even $a^\omega\le_{\mathcal C}z$ for all $z$, since every such morphism identifies $a^\omega$ with a finite factorial power. Thus the finite guard is strictly weaker.

**Why the weaker guards suffice.** Write $P_j$ for the positive class introduced at round $j$. In the [compact argument](semantic-core-of-propagation.md) keep the original actual moves, including $H\le_{\mathcal C}Z$. They all pass the new guard and already have a shared idempotent value. At the bottom use $E(X_t,Y_r)$ for the old label and the middle. Each selected value gives words $h,z$ with $x=h^\omega$ of that same value, and $t^2=t$ retains the old label. The guard gives $x\le_{\mathcal C}xzx$, so replacing an unmarked copy of $x$ gives $x\le_{P_1}xzx$.

At round $j\ge2$ use $E(Y,Y)$ on the **joint** answer for $z\le_{P_{j-1}}h$ with all old requirements on $h$. Let $p=h^{\omega-1}=\lim h^{n!-1}$, $x=h^\omega$, $y=pzx$. Then $xyx=y$ and $y\le_{P_{j-1}}x$ since $ph=x$. At $j=2$ the guard gives $x\le_{\mathcal C}xzx$. The two words $xzx,y$ have identical $\pi,\gamma$ values by idempotence of the selected value and label. Apply the guard at $x$ to these two middles to obtain $x\le_{\mathcal C}xyx=y$. At $j>2$, $h,z$ agree on the gap class of $P_{j-1}$, so $x=phx$ is below $y$ there. Replacing an unmarked copy gives $x\le_{P_{j-1}}y$. Agreement on its Boolean closure permits the same replacement once more, giving $x\le_{P_j}y$. Both $p$ and $x$ retain the selected idempotent label by limits of positive powers. Hence the old flank witnesses remain available. This concerns profinite witnesses, without a claim about ordinary ground $\omega$-terms.

**Optional fixed observation.** For the decision and exact common-source conclusions alone one can fix $\alpha$ to record just $\gamma$ and the literal tests. Given an input morphism $\beta$, take the discrete label monoid of $\mu=(\alpha,\beta)$ with designated map to $\alpha$. Use the same literal construction on these labels, with $\mu(w)$ at $w$. Products give the full family for $\mu$, and the questions recover its exact answers. This avoids varying the observation in the propagated operation. For equivalence with the stated operation on *arbitrary supplied programs* it is simpler to keep $\mu$ fixed but arbitrary throughout the step. An input program for $\mu$ only promises to answer questions with that same observation. An arbitrary target program for $\alpha$ need not be able to split its answers by $\beta$.

**What this removes.** The table of all tuples is a batch format. The literal constructor is derivable. The operation on closed products, the two readings and the ability to ask about an already constrained upper word still do mathematical work. A mere separation algorithm on $V$ supplies none of these guarantees by definition. The theorem makes no claim that they are necessary for every approach.
