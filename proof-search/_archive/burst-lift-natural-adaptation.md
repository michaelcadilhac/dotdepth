# Burst and Lift with a common intermediate word

## Verdict

There is a version that keeps the original $\omega+1$ burst, its simultaneous left witness, its proof by substitution on the two flanks, and a finite-word lift of product derivations. For pure order it gives **effective finite $\omega$-term witnesses** for the full construction from literals, including all the upper words in (1). A change in the order of choices is essential. The algorithm first lifts a **request** through the earlier expansion, with the lower comparison and all its obligations present. Only then can it fix a word for the corresponding letter. The finite alphabet of successful derivations depends on the question.

This does not validate the draft's fixed sequence of maximal generators, its generic separation transfer, or its complexity bound. The finite stopping and completeness arguments need substantial replacements. Below I give those reductions to [the checked proof](../positive-level-propagation-complete.md), abbreviated CP. References to the [draft](../../src/main-flawed.tex) give source lines. The [French reply](https://chatgpt.com/s/t_6b12815b8bdc8191ad77fd934b2f2f6d), especially §§1–5, motivates the question. Its observation about the common left witness is correct. Its suggestion about trees needs the precise direction, power and order constraints below.

## 1. What has to be lifted

In “The difficulty” (948–1013), the proposed graph has three independent left words. In “Burst and Lift” and the correctness lemma (1216–1441, appendix 2315–2397) the draft solves a real part of this problem. For one letter it produces a **single** $\tau_i(x)$ that works for every right request. The finite-product and profinite-limit argument extending this to words is valid whenever the letter assertions and the product law have been established. An end block of the burst can have empty prefix or suffix. In the monoid convention one only needs the products of the prefix with the left power and of the right power with the suffix to have image $x$. Alternatively pad by an old copy on each side.

Use CP's notation $P_1=P$, $V_j=\operatorname{Bool}(P_{j-1})$ for $j>1$, $P_j=\operatorname{Pol}(V_j)$. First take pure order, so $P$ tests subsequences and $Q=S=1$. The draft's $(m,E)$ becomes
$$
 t=(l,F),\qquad F=(F_a)_a,\qquad
 F_a\subseteq\{r:\exists y\in (R_a)_{\ge r},\ h\le_j y\}.
$$
Here $h$ has old record $l$, the $F_a$ are downsets, and $(R_a)_{\ge r}$ is the union of rows at records dominating $r$. Each $R_a$ can itself carry decorations. The old left projection is $d(l)=\widehat\mu(h)$. On the permitted side use the permitted rows throughout. The lower and upper bounds on answers are those of CP, “Rows of witnesses and the operation passed forward” and “Exact records inside the proof”. A **realizer** of an answer consists of the permitted first word and one permitted upper word for each demand, with the witnesses for the decorations of these words available recursively. The target of each incoming comparison is an entire row.

The equality $D_a(uv)=D_a(u)D_a(v)$ for the full supported downsets follows by transferring the cut to the particular upper word and cutting its target record, and conversely by concatenation. This is CP, “Attaching the ordinary comparisons”. It gives the product operation of the draft with enough information for cuts. Subsets of supported demands suffice for soundness. A product of *listed* records is kept exact inside a round, even though the public requests can be weakened.

## 2. A pure-order rule with a weaker premise

Fix the upper targets at level $j$. Use the draft's single-middle enlargement at an idempotent $t$,
$$
 g=t[a,r],\qquad g_a=F_a\cup F_a(\downarrow r)F_a,
$$
keeping $l$ and the other components. Then $tg=gt=g$, although $g$ need not be idempotent. There are two distinct contracts.

* **Required move.** At an actual $H^2=H$ in the old exact row $t$, take $Z\in(R_a)_r$. At $j=1$ impose no comparison. At $j\ge2$ require only $Z\le_{j-1}H$. Add this same $H$ at $g$.
* **Permitted move.** At $j\ge2$ an incoming ordinary list through $j-1$ is attached to the old program. Guess an idempotent tuple $D_0$ containing its demands and write $\lambda=(t,D_0)$. The lift must give **together**
$$
 z\in(R_a^+)_r,\qquad z\le_{j-1}h,\qquad
 h\in(W_0^+)_{\lambda}. \tag{L}
$$
Here $W_0$ is the old system with the list attached, and $+$ denotes its permitted counterpart. At $j=1$ there is no further list and the two permitted words may be chosen independently. In either case the burst must deliver a word at $g$ retaining $D_0$ when present. It need not retain the incoming edge $z\le_{j-1}h$ at the new word.

For the lift, use the middle program at $r$ with **one** request to the attached old program at $\lambda$, restricted to order $j-2$ for new inputs. This is CP (4), with the old word on the **upper** side of that request. A required move with any further list is included by choosing $h=H,z=Z$ and taking the full further tuple at $H$. That tuple is idempotent by the product equality. The target may return a stronger record, which suffices by permitted weakening. In pure order the answer is a bit. The bit asserts joint existence, even when no set of projections is stored.

### The original burst block

Write $X=h^\omega$ and $C=h^{\omega+1}$. For pure order $X\equiv_i C$ at every level $i$. At the first level both have the same subsequences, since finite subsequences of either appear in sufficiently many copies of words approximating $h$ (equivalently both support every finite string over the letters of $h$). More explicitly, $X=X^n$ contains every length-$n$ string over its content, and $C=Xh$ has the same content. Given agreement at level $i-1$, $X\equiv_{V_i}C$ and $XCX=C$. Insertion gives $X\le_i C$. Multiplication gives $Xh\le_i Xh^2\le_i\cdots$, whose factorial subsequence tends to $X$. Closedness gives the reverse comparison.

Now, with (L),
$$
                   C\ \le_j\ XzX . \tag{B}
$$
At $j=1$ insertion over the trivial base suffices. At $j\ge2$ we have $XzX\le_{j-1}XhX=C\equiv_{j-1}X$. For the reverse inequality at $j-1$, use subsequences when $j=2$. When $j\ge3$, $z,h$ agree on $V_{j-1}$, so $XzX\equiv_{V_{j-1}}XhX\equiv_{V_{j-1}}X$. Insert at level $j-1$. Thus $XzX\equiv_{V_j}X$ and insertion at level $j$ proves (B). This also proves soundness of the required move by taking $h=H$.

Since $\lambda^2=\lambda$, $X$ and $C$ both keep $\lambda$ by products and limits. For $f,f'\in F_a$ take the old upper words $u_f,u_{f'}$ at **$X$**. Then
$$
           C\le_j XzX\le_j u_f z u_{f'} .
$$
The target product realizes at least $frf'$. All old and further requests still hold at $C$. This is the draft's new-entry case of Lemma 22, with the middle provided by (L). The old-entry case uses the power of the old record directly. Either $X$ or $C$ works on the permitted side. We can therefore keep the draft's literal $\omega+1$.

### A burst covering several middles

For finitely many successful lifts at the **same** $\lambda$, choose their pairs independently, writing $C_i=h_i^{\omega+1}$ and $g_i=t[a_i,r_i]$. Use
$$
             \operatorname{burst}=\prod_i h_i^{\omega+1}.
$$
Its exact certified product is $\prod_i g_i$ with further tuple $D_0$ for a nonempty list. It dominates each $g_i$ because replacing every other factor by $t$ leaves $g_i$ unchanged. In the direct witness proof write the burst as $P C_i S$. Apply (B) there. Both $P h_i^\omega$ and $h_i^\omega S$ still bear the old $\lambda$, so the two old upper witnesses can be substituted exactly as in the draft. No equality of the $h_i$ is needed. With no new requests keep an old witness. When computing a given requested enlargement, one may include every other successful middle at this same $\lambda$ and weaken the permitted answer back to the request.

This is a genuine way of manufacturing simultaneity. It is also how the finite-observation part of completeness can accumulate all middle records across one gap. It does **not** justify replacing all exact generators by one maximal record in the next required system. Different further lists, or even different idempotent completions of a list, can change the usable old rows.

## 3. Why these moves suffice and stop

Start at $Q_0=[A(B)]_{\rm ex}$ as in CP. At each round form the old rows and the newly enlarged generators padded on either side by old rows, then close under exact products and limits. Use the **required** move above for these semantic rows. This is a slight strengthening of CP's pure-order saturation. For instance at $j=2$, $H=a^\omega,Z=\varepsilon$ passes the new test and fails $H\equiv_P Z$.

Here is a reduction proving the operative saturation theorem for these rows.

1. They contain CP's corresponding rounds by induction, since every mandatory comparison there passes the new test. At level one we have dropped a test entirely. The old containment in $A([B]_{\rm ex})$ still holds by (B), products and closure. Thus CP's coverage conclusion, including preservation of all lower tests by a replacement word, holds at its same bound.
2. The new premise is closed. The projection giving a new generator row is compact. The old cut argument works because **the same idempotent word** $H$ remains at $t$ and is added at $g$. Refine a cut against $H=HH$, keeping the uncut copy at $g$ and cutting the other at $t$. Use $tg=gt=g$ and the outside padding. Pass to products and limits as in CP, “Soundness and cuts”.
3. In the finite record monoid $N$ set $\delta(t)=|N|-|NtN|$. A product has rank at least that of each factor. A strict enlargement increases rank by the finite ordered permutation argument in CP, “Stabilization on actual words”. If $(H,t)$ is already present at round $\delta(t)$, the same middle can be used then. Induction on rounds, retaining exact products and taking limits, gives every pair of record $u$ by round $\delta(u)$. Thus $b=\max\delta$ suffices, with no test of equality between programs.
4. For the algorithm, use (L) and (B) for each single addition, the finite product rule for the padded generators, and the supplied order-$(j-1)$ closed-product operation per round. At $j=1$ use the order-zero graph and independent nonemptiness. At the last round take the union over decorated records covering the top demands and ask the remaining lower list. The completeness word from step 1 agrees on $V_j$ with the original, so those **same** lower upper words work. Permitted soundness uses (B) and products. This proves the two answer bounds by induction, with termination as in CP, “Completing the induction and termination”.

The draft's forest proof (854–945) still explains the binary cut and the two outside blocks in the idempotent case. Its premise of stability at every finite record is unavailable. CP, “Approximating the saturated rows by finite observations” and “Bounded factorizations and limits of products”, supplies precisely the missing implication. At rank-dependent test precisions a finite relation admits all required enlargements. Bounded retained blocks around each gap have the same idempotent assigned record. Their middle upper records can be burst together by the absorption calculation above. Compactness then removes the test precision. This is an existence proof for coverage. The finite relation need never be computed.

There is a concrete error in the draft's proposed stopping proof (1127–1187). From fixed letters one cannot infer that the letter $x=\triangleright_i(x_1\cdots x_n)$ is fixed by applying the word morphism to the **word** of generator images. The product as a letter and the concatenation are different inputs. For example on letters of $\{1,a,0\}$ with $a^2=0$ and absorbing zero, send $1,a$ to themselves and the letter $0$ to $1$, extending multiplicatively on words. The generators are fixed, yet the letter $0$ and the word $aa$ have different outputs. This example isolates the inference, without claiming this particular map is an expansion update. Also the prose definition generates from $K_i$ while Algorithm 1 (1442–1523) updates all of $Exp$. The rank proof uses neither inference nor an identification of the two algorithms.

## 4. An effective word lift for pure order

**Witness theorem.** For the pure-order construction iterated from CP's literal programs, a successful ordinary query on exact full image rows with full image targets yields finite $\omega$-terms for the first word and all requested upper words. More generally one can instrument the ordinary constructors on inputs supplying realizers of their permitted answers, provided terminal row membership is taken as given for their supplied words and is closed under the stated permitted operations. For finite $\omega$-term output the supplied words must themselves have that form. An arbitrary black-box program returning a bit has no such output obligation.

Here a term uses letters, $\varepsilon$, finite concatenation and $u\mapsto u^\omega$. In the full construction the proof is a recursion on the algorithm's successful calls. Store witnesses for every listed demand in a decorated row, with their own target certificates. The dependencies of these records are well founded. Attaching a decoration refers to already given targets, including already constructed earlier-round programs, even when their stored comparisons have large indices. Construction order of the finite records, rather than the index on each stored edge, controls the following auxiliary recursion.

**Product lift.** Choose a successful summand of a finite union. For a product use the successful split of the records. A letter for that product is lifted to the finite word of the chosen child occurrences, in order. Multiply their first words, and for each demand use the indicated product of child upper words. A downset entry can be realized by any dominating product and then weakened. Products of the nested certificates work by induction on decoration depth. At order zero, delete empty edges and choose a finite accepting path, possibly empty. Use the same lift on its edge occurrences. No limit-only positive bit exists in the one-point space. This also handles newly attached comparisons by retaining the subcall's answers to all appended requests.

**Power lift.** Let $h$ carry an idempotent decorated record. Its undecorated row is preserved at $h^\omega$ by closed products. For each $f\in F_a=F_a^n$ choose a long list in $F_a$ whose product dominates $f$. In its interior find a nonempty interval of idempotent product $e$, using CP's bounded-list lemma on $L_a$ with an extra position at either end. The prefix and suffix products $a,b$ also belong to $F_a$ since $F_a^2=F_a$. Thus $aeb\ge f$. Use the stored witnesses to form
$$
                   u_a\,u_e^\omega\,u_b .
$$
This has a permitted target record at least $f$. The middle certificate is powered recursively at idempotent target record $e$, strictly inside the decoration. The comparison follows from
$$
 h^\omega\equiv_i h^{\omega+2}=h\,h^\omega h
      \le_i u_a\,u_e^\omega\,u_b
$$
at the index $i$ of this decoration, by the power equivalence and limits. This detail matters because an individual $f$ need not be idempotent. Obtain the $h^{\omega+1}$ certificate by one further product. Apply this procedure separately to all attached components, including $D_0$. For the old underlying record of an attachment use the same power procedure recursively. At an undecorated terminal row only closed products are needed.

**Joint lift and burst.** At (L) take the successful middle program's returned first word $z$ and its particular upper $h$ with the stored obligations. At order one take the two successful independent outputs. Use the power lift and the flank substitutions of (B), keeping old entries or choosing a dominating new product for each listed entry. This builds the entire enlarged certificate. The remaining literal cases are CP, “Literal programs”. From $\varepsilon$ use the target answer, from a letter concatenate the two outside answers around that letter, and at higher indices the upper is the literal itself. The image tests isolating literals force the returned representatives. At the final union retain the desired upper words and erase unused decorations. These cases exhaust the ordinary construction. Limits in the proof of *coverage* require no extraction by the algorithm. For the full iteration all leaves are literals, proving the theorem.

**What is letterwise.** For one finite successful proof, take separate letters for chosen occurrences or share identical subderivations. Layer this finite acyclic diagram by height, copying a lower letter through extra layers when needed. At a product gate $\operatorname{lift}(c)=c_1\cdots c_m$ is a genuine finite-word substitution, with the empty product allowed. At a power gate the burst substitutes $d^\omega$, or $d^{\omega+1}$ for an insertion source, and the multiblock version uses the displayed product of such powers. An unused operation at a layer is the identity on that letter. Thus source terms can literally be evaluated in the order
$$
       \tau_i=\tau_{i-1}\circ\operatorname{lift}_{i-1}
                         \circ\operatorname{burst}_i
$$
by inserting intermediate letters for the bases of powers. Upper terms are evaluated by the same operations on their chosen child occurrences. These maps extend continuously to free profinite monoids. On each homogeneous product of certificates the certified record is the product before any permitted weakening, and the finite left image is its prescribed image. In particular the draft's one-letter-to-words argument applies to any finite set of certified letters in the same permitted system. One must keep different record types separate. There is no assertion of a single evaluation morphism into one record monoid for all gates of the recursion.

This compilation gives finite-word substitutions **after** the joint choices. It does not turn an arbitrary finite preimage of the old record into a solution of (L). Even in a variety where substitutions preserve every inequality, the inequality would first have to exist over the chosen alphabet with those preimages.

### Two tests of the boundary

* Fix the unary observation $\mu(a^m)=\min(m,2)$ with capped addition. The old discrete full row $2$ contains all $a^n$ for $n\ge2$. For each incoming source use the discrete record monoid with addition capped at $n+1$, mapping down to this **same** $\mu$, and its exact full row $n$. It is the singleton $a^n$. These systems admit cuts and products and have programs by the literal construction using their refined records. At index two, $a^n\le_2 h$ forces $h=a^n$ by the Boolean singleton test. Every one of these calls succeeds, but no finite preselection of representatives of the old row serves all calls. This applies already to the old row without extra decorations, at the index used in (L) for $j=3$. It rules out a fixed finite menu of actual outputs per coarse record. It leaves open finite generator alphabets with request-dependent words, and does not refute the original lemma about words over its own fixed alphabet.
* Powering before answering new requests can erase the needed dependence in the other direction too. For $h=a^2$ the upper $a^2$ works at index two for $h$ and fails for $h^\omega$. Conversely $h^\omega$ works as its own upper and fails for $h$. The first claim follows by a test for three occurrences and the second by the singleton test. Thus allowing arbitrary $h$ in (L) and putting **every** resulting $h^\omega$ directly in the required system would leave a gap in coverage of future lists on $h^\omega$. The required idempotent $H$ in §2 avoids it. A stronger uniform lift would need coverage for each incoming comparison and its attached targets at the chosen representative, or a separate way to pull back all those obligations through the power.

## 5. Profiles and the optional fixed partitions

The following distinctions apply to the basic theorem with general matching and to CP's extension. Return to CP's original mandatory rounds for all these cases. No enlarged mandatory rule is needed.

**Recovering the block.** Suppose $\gamma(h)=s=s^2$, $X=h^\omega$ and $\pi(Xh)=\pi(X)$. Then $X\equiv_i Xh$ for every $i$. Indeed $Xh=X(Xh)X$ has the same two observations as $X$. Transfer at a single value (CP, “Recovering an already chosen pair”) from the reflexive pair $X,X$ gives $X\le_P Xh$. The factorial argument of §2 gives the reverse, and insertion propagates agreement. Also $p=h^{\omega-1}\equiv_i X$, by multiplying $X\equiv_i Xh$ by $p$. This argument uses no assumption of aperiodicity of the ambient free profinite monoid.

At order one the matching answer gives an idempotent value for $h$ and a partner safe for this particular $X$. Thus $C=Xh\le_1 XzX$. At a higher ordinary addition CP (4)–(5) gives $X\le_j pzX$. Under the basic hypotheses $\pi(h)=\pi(z)$ is filtered to an idempotent, hence $\pi(Xh)=\pi(X)$. Consequently $C\le_j XzX$ by the preceding equivalences. At step two the filter is $J_{s,scs}$ on the **joint** answer, not an independent test at $s,c$. At later steps the idempotent filter suffices. For a multiblock burst preserving a returned value one must use the same idempotent first value in all blocks, as well as the same $\lambda$. One successful block suffices, so the algorithm needs no extra intersection operation on described sets.

For group coordinates the common idempotent value is the identity. The comparison in (L) carries the group value, and CP's group matching also handles the independent first step, with the stated finite tests for enrichments. For finite bases with trivial $Q$ the same instrumented term proof works for CP's mandatory rounds with its explicit finite matching tests. All powered idempotent records have idempotent $\gamma$-image, as needed in the power lift. For infinite group profiles the one-point graph argument no longer applies. A regular path description can include a value reached only as a limit. For example take all finite cyclic unary coordinates and paths spelling $a^+$, realized by one or more traversals reading $a$. The identity is approached by $a^{n!}$ and realized by no positive finite length. This refutes extraction by merely selecting a finite accepting path for that value. It does not refute other witness algorithms. With the exact public decisions one can also refine finite morphisms successively, choosing compatible successful image tuples for a finite star, to obtain convergent approximations. This latter construction does not yield the finite-word path certificate above.

**Boolean fibres and patterned uppers.** At the delicate second step $\pi(h)$ need not equal $\pi(z)$. CP's two computations with a subset of letters, selection after recombination, shifted-middle argument and (6) are still necessary for the reduction used here. For its retained constrained pair CP proves $\pi(p)=\pi(X)=e$. Because $ph=X$, this implies $\pi(Xh)=e$ too. Thus the same $\omega+1$ block is available **after** this calculation, using its original $z$. The auxiliary partner in (6) cannot be substituted for the constrained middle.

A patterned upper is not a repeatable ordinary decoration. Even the pattern requiring exactly one $a$ is destroyed by squaring over the unary alphabet (two zero-budget ends with unit cost for $a$). For first-step special insertion use the fixed partition of each shape, the universal block guarantee for the chosen target representatives and zero-cost outside uppers, precisely CP, “A single interval and a middle in blocks” and “The special insertion”. The bounds and $2d+1$ piece proof remain those of CP. At a higher addition use $H^{d+3}$ and transfer the cuts to the same patterned upper. Put the old record on the outside pieces and the new one at the inner interval, using $tgt=g$. Only the ordinary middle construction and the interval test apply there. This is CP, “One external condition at a higher addition”. The outside permitted words can differ. These reductions retain the ordinary burst inside the extension without claiming a fixed letter substitution that preserves all budgets or a witness-producing interface for the family algorithms.

## Conclusion

The reusable part of Lemma 22 is substantial. Once the joint lift has supplied its pair, the original block and the original substitution of the two flanks work, and several independent blocks can still share one left word. In pure order the recursive calculation even constructs finite terms. What passes to the next level is the ability to answer a new list at a row, including a lower comparison whose target already carries upper comparisons. The draft's projection identities alone give no such operation. Exact ranks stop the expansions and the finite-observation forest argument proves coverage. Neither follows from structural recursion on the displayed comparison tree alone.
