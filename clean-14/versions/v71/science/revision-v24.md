# Covering and the root entry of a neighborhood · proposal v24

**Decision before implementation.** The covering consequence and the stronger form of Lemma 3.5 hold under either separation hypothesis of Theorem 1.1. With the stronger lemma the direct substitution is valid for arbitrary independent recursive answers satisfying its conclusions. The proposed changes in §§1, 3 and 4 preserve the proof of separation and its applications. I found no open mathematical step in these changes. The following uses the v23 numbering. A numbered remark may change the number of the lemma recording idempotents.

| Input | SHA-256 |
| --- | --- |
| [Author's notes](../../.codex-attachments/c637d32d-177d-4943-b267-43d9612496ca/edd834dd-ae31-4fa9-aca3-b5c25c75d521/complete-writing-notes.md) | 6e4fa4cab7115565487e3f39aca881e4931d755af869e8a99405c275350a2ef8 |
| [Frozen source](../versions/v23/complete.tex) | 50b3c8f9b20d6c9216f88cc43b14e08f8ada363342336f4def558578d49044fb |
| [Frozen PDF](../versions/v23/complete.pdf) | abe36dff63e02d40f12c72ac3804b95399f7bdea719b2263e28d035330eed137 |

This continues the [scientific record for v23](complete-v23.md). The assignment concerns the mathematics of the proposed complete-proof revision. The coordinator is checking the references and historical attributions separately. Verification of the eventual implementation remains separate as well.

## Covering

Retain the [setting of Theorem 1.1 and Lemma 1.2](../versions/v23/complete.tex#L43-L131). Fix a finite alphabet $A$, a quotienting Boolean algebra $\mathcal V$ of regular languages of finite idempotent index, and a separation procedure on regular inputs for either $\mathcal V$ or $\mathcal W_1$. Let $H=\widehat{A^*}$ and $j\ge1$. The lattice $\mathcal W_j$ contains $\varnothing,A^*$, is closed under finite intersections and consists of regular languages. Their closures are clopen and closure preserves finite Boolean operations.

For regular $X,Y_1,\ldots,Y_n$, require a finite family of members of $\mathcal W_j$ whose union contains $X$, each missing at least one $Y_i$. A finite family may be empty. Failure is equivalent to
$$
\exists u\in\overline X\quad
\forall i\in\{1,\ldots,n\}\quad
\exists v_i\in\overline{Y_i}\quad u\le_j v_i .
$$
Indeed, given these witnesses, some member $B$ of a putative cover has $u\in\overline B$ because the family is finite. Then $v_i\in\overline B\cap\overline{Y_i}=\overline{B\cap Y_i}$ for every $i$, contradicting the required omission. Conversely, in the absence of witnesses, each $u\in\overline X$ has some index $i$ with no point above $u$ in $\overline{Y_i}$. For each point there, choose a language in $\mathcal W_j$ whose closure contains $u$ and excludes that point. The complements of these closures have a finite subcover of $\overline{Y_i}$. The intersection of the chosen finite list of languages misses $Y_i$ and has $u$ in its closure. The resulting clopens cover $\overline X$. A finite subcover gives the required family by taking word traces. Different members may omit different $Y_i$.

The empty cover works when $X=\varnothing$. An empty $Y_i$ allows $A^*$ by empty intersection. With no $Y_i$ the only possible family is empty, so success means $X=\varnothing$, in agreement with the vacuous universal quantifier. An empty alphabet causes no exception.

Take the product of recognizers for all inputs onto its finite image, with morphism $\nu$. Compute the realization images of an input tree with one root and $n$ **separate** edges $(j,1)$ to leaves by [Theorem 1.4](../versions/v23/complete.tex#L140-L190). Failure means that this set meets
$$
\nu(X)\times\prod_{i=1}^n \nu(Y_i).
$$
The equivalence follows because each closure is the full preimage of the corresponding accepting set. All comparisons share one profinite root. Coincidence of finite root images in separate pair tests would not establish this. No multiplicity bound limits the number of separate edges. For $n=0$ the tree is a single vertex. The test is uniform in the finite list and $j$. It decides existence, with no request to produce a cover. The one-edge separation proof and the separation statements stay in place. Covering here uses common witnesses as a consequence, without invoking a covering oracle.

## Powers and location of the comparison

Keep the [finite recording lemma and augmentation](../versions/v23/complete.tex#L236-L286) in place. For $s,t\in H$, equal augmented $\mu$-images imply equal $\delta$-images of the two idempotent powers, hence $\pi(s^\omega)=\pi(t^\omega)$. Write $F(s)=\pi(s)^{\omega+1}$ in this record. All powers here are taken in profinite monoids and commute with continuous morphisms.

In a profinite group the factorial powers have image $1$ eventually in every finite group coordinate. Hence $s^\omega=1$ and $s^{\omega+1}=s$. In a profinite monoid with aperiodic finite quotients, each finite coordinate's powers eventually stabilize, giving $s^{\omega+1}=s^\omega$. One can also use the absence of nontrivial subgroups. In any profinite monoid $s^{\omega+1}$ and $s^{\omega-1}$ are fixed by multiplication by $s^\omega$ on either side and their product in either order is $s^\omega$, by eventual periodicity in every finite coordinate. Thus $s^{\omega+1}$ is a unit in the local monoid at $s^\omega$ and equals that idempotent if all subgroups are trivial. These observations do not assume a dichotomy for $P$.

In §3.1 the [appending lemma](../versions/v23/complete.tex#L455-L478) already explains the power. An actual merge at $h$ from the same premise $p$ generated at $v$ gives its output at $vh$, with $\pi(vh)=F(v)$. For [the level-one test](../versions/v23/complete.tex#L661-L716) the closures of the two traces cover generating roots of the premise and middle. An actual $h\le_1 z$ witnesses inseparability by either class. Conversely either test's success gives two points agreeing on $\mathcal V$, by Lemma 1.2, Booleanity and $\mathcal V\subseteq\mathcal W_1$. Applying (2) separately to each neighborhood and its own exact fiber yields actual generating roots $v,z$ with $F(v)=F(z)$. The chosen $p$ stays fixed. The middle may change. In particular, for $h=v^\omega,r=v^{\omega-1}$, the equality gives $\pi(h)=\pi(rzh)$ by the calculation in Lemma 3.7. The [interior-copy argument and ensuing merge](../versions/v23/complete.tex#L718-L751) give $h\le_1 rzh$ and $emf\in R_\rho(h)$, so the proposed output is obtained from this same $p$ around $emf$ for its flanks $e,f$. At higher levels the test still uses $(m,p)$ in the attached tree at level $k-1$ and [attainment](../versions/v23/complete.tex#L492-L520). Equality of the output sets holds for fixed edge, position and premise. No identification of successful middles is required.

## Strengthened Lemma 3.5

Use the [augmented morphism and bounded trees](../versions/v23/complete.tex#L278-L322). For every such $T$ and every $t\in K_T$ with root entry $t_0$, construct a recognizable set $C$ given by a finite monoid, letter images and accepting subset, with
$$
D_T^{-1}(t)\subseteq C\subseteq\mu^{-1}(\{t_0\}),\qquad
F(C)=F(D_T^{-1}(t)).
$$
The second inclusion is an additional requirement on every answer. It is consistent with the first by [deletion](../versions/v23/complete.tex#L345-L350). The equality concerns sets of powers. It implies that every extra point has some generating root with the same power and that an empty exact fiber forces $C=\varnothing$.

**Induction.** Use the [same joint induction on calls](../versions/v23/complete.tex#L578-L669). The image task still uses finite right multiplication from the unit by diagonal letters and all successful outputs. The proof of the comparison just given uses coverage and power equality. The added inclusion enters substitution. The calls for $p$ on $T^+$ are still required at every successful level, including $k>1$. The moves and branching are unchanged, so the minimal bad tree proof of Lemma 3.6 still applies.

**Construction and upper inclusion.** Retain the [sequence language and regular substitution](../versions/v23/complete.tex#L759-L792), with the following change. For each success with output $g$ take the regular trace of the recursive neighborhood $U$ for the premise $p$ directly. By the strengthened induction hypothesis every word in the trace has image $p_0$. The merge preserves the root entry, so $p_0=g_0$, and $p^2=p$ gives $p_0^2=p_0$. A letter contributing to $g$ also has image $g_0$, without any idempotence requirement on a letter. These assertions apply separately to every contribution, including when several yield the same symbol. Keep every contribution and fix the choices before substitution. Empty unions give the empty language.

For every factorization $w=w_1\cdots w_d$ in the resulting language $L$ through a sequence $g_1\cdots g_d=t$, coordinatewise multiplication gives
$$
\mu(w)=\mu(w_1)\cdots\mu(w_d)=(g_1)_0\cdots(g_d)_0=t_0 .
$$
This includes $d=0$, which gives $w=\varepsilon$ and $t=1$. A merge may contribute an empty factor only if $p_0=1_M$. Since $\mu^{-1}(\{t_0\})$ is clopen, $C=\overline L$ lies in that class. The target root entry itself need not be idempotent. Regular substitution and the passage back to a finite recognizer are effective. This proof removes the explicit intersection and the associated product of recognizers. It makes no complexity claim.

**Coverage.** For an actual rooted merge $(h,g)$ the comparison with its actual premise and middle succeeds. Every admissible answer for that premise contains $h$ and equals the closure of its trace. Letters are covered by their singletons. Approximate each generator root in a finite product by words of its own contribution and multiply in order. If the tuple product is $t$, the resulting words lie in $L$. The unit product is covered as above. In any sequence of products converging to $(u,t)$, the tuple is eventually $t$. Thus closed generation gives $D_T^{-1}(t)\subseteq C$.

**Reverse control of powers.** For each occurrence choose one contribution containing $w_j$. Letters give $v_j=w_j$. For a merge use $F(U)=F(D_{T^+}^{-1}(p))$ to obtain $v'_j$ generating $p$ with $F(v'_j)=F(w_j)$. Lemma 3.7 gives an actual rooted output $(h_j,g_j)$ with this same premise, possibly a different middle. Lemma 2.5 supplies $v_j=v'_jh_j$ with $g_j\in D_T(v_j)$ and $\pi(v_j)=F(w_j)$. Then $\mu(v_j)=(g_j)_0=\mu(w_j)$ by deletion and the new induction hypothesis. The statement about $\pi(v_j)$ here concerns merges only.

Now $v=v_1\cdots v_d$ generates $t$ and $\mu(v)=\mu(w)$, so $F(v)=\pi(w^\omega v)$. The [direct product argument](product-v19.md#comparing-the-two-products) applies unchanged. At a merge put $x=w_1\cdots w_{j-1}$, $a=w_j$, $y=w_{j+1}\cdots w_d$, $f=a^\omega$. Then $\pi(v_j)=\pi(af)$ and $\mu(af)=\mu(a)$ by idempotence of the finite image. Thus $E=\pi((yxa)^\omega)=\pi((yxaf)^\omega)$ absorbs $\pi(f)$ on the right. The factorial limit of $(xay)^n xa=xa(yxa)^n$ gives
$$
\pi(w^\omega xv_j)=\pi(xa)E\pi(f)=\pi(xa)E=\pi(w^\omega xa).
$$
The rotation uses the original suffix $y$. Multiply on the right by the image of the unreplaced suffix $v_{j+1}\cdots v_d$. These left-to-right steps give $F(v)=\pi(w^\omega w)=F(w)$. Empty products and factors satisfy the same equations with the unit. The [compactness step](../versions/v23/complete.tex#L865-L872) extends containment from $F(L)$ to $F(C)$ since the image of the closed exact fiber under $F$ is compact in Hausdorff $P$. Coverage gives the reverse inclusion. An empty alphabet has only the unit, with all tuple monoids trivial and no available multiplicity increase.

## Examples and scope of the simplification

- [Example 3.3](../versions/v23/complete.tex#L522-L536) remains valid. On the doubled nonemptiness edge the tuple $(0,1,1)$ has empty generated fiber and hence empty neighborhood. Two separate edges allow the two unit-based merges and the product at $\varepsilon$.
- [Example 3.8](../versions/v23/complete.tex#L874-L908) remains strict for the constructed neighborhood. With the finite/cofinite base, the doubled diagonal $p$ occurs at $h=a^\omega$ and at $a$. The merge at $h$ around $\mu(hbh)$ is allowed as before. Coverage alone places the word $a$ in the trace for $p$, hence the one-symbol sequence for $t$ contributes it to $L$. The root entry is $\{a\}$ as required. Yet the singleton test forces $a\le_1 z$ to imply $z=a$, excluding the requested second entry $\{a,b\}$. Appending gives $t$ at $ah$ with $F(ah)=F(a)=\infty$.
- The [matrix-unit example](powers-v17.md#omitting-the-intersection) retains its exact scope. For $p=(0,0,0)$ the extra class of $e_{12}$ in $\mu^{-1}(\{0,e_{12}\})$ was compatible with coverage and equality of powers since $e_{12}^2=0$. It introduced $ab$ of power $e_{11}$ for a target with only power $0$. That answer violates the new inclusion in $\mu^{-1}(\{0\})$. For any answer satisfying the new statement, intersecting with the prescribed class would leave it unchanged. Conversely a weaker answer can be trimmed by the old operation, retaining coverage by deletion and the powers by inclusion. The new proof establishes the property inductively and permits independent choices within the stronger specification.

## Attainment and downstream consequences

Keep the [first split, shortcut definition and bound](../versions/v23/complete.tex#L976-L1046) in order. The decision to split when $y\notin xF$ yields $y_2\notin x_1F$ for the two new equations. An individually solvable list with no forward shortcut has distinct targets, so the expanded length is at most $|K|$.

The proposed motivation for [Definition 4.5](../versions/v23/complete.tex#L1048-L1091) is correct for the **induced factor lists**. In [Lemma 4.6](../versions/v23/complete.tex#L1093-L1144) write $a=\operatorname{diag}_S(b)$ and choose $z_i\in x_iR(v)$ with $y_i\in z_i aR(w)$. A left shortcut $z_j\in x_iR(x)$ with $i<j$, $\alpha(x)=\alpha(v)$ gives $y_j\in x_iR(x)aR(w)=x_iR(xbw)$. A right shortcut at $y$ in the class of $w$ similarly gives $y_j\in x_iR(vby)$. The resulting roots belong to the class of $vbw$ and need not be $vbw$. At a general product there is no inclusion (3) centered at that product guaranteed for its whole class. Thus exclusions throughout the class justify this induction step. At the prescribed $u$, (3) supplies the required inclusions and transfers the solution back.

In [Lemma 4.8](../versions/v23/complete.tex#L1205-L1230), $r=n$ keeps the original list and the class-wide exclusions, so goodness at $v$ gives a solution in the class. When $r>n$, the increased multiplicity lowers the induction sum. Exact induction uses only the exclusions at $v$, giving a joint tuple there. Inclusion $D_r(v)\subseteq D_r(h)$ transfers it to $h$ for the merges. These are distinct uses of the hypotheses. No change to the forest argument is required.

The [original projection](../versions/v23/complete.tex#L910-L917), both separation procedures as alternative inputs, [uniformity and exact-count hypotheses](../versions/v23/complete.tex#L1317-L1380) and the applications are preserved. The positive half-level covering remark cannot replace the group-base covering inputs in §5. The algorithm needs neither the power images as computed subsets of $P$ nor the proof quotients of §4. The existing external proof dependencies remain as in the [v23 record](complete-v23.md).

For the future historical discussion, the compactness bridge has the following precise hypothesis. Fix a finite shape, its labels and the prescribed finite images at every vertex. Suppose the regular-language tests at increasing ranks are nested and exhaust each edge's language class. Simultaneous finite-word assignments at every rank have a convergent subsequence in the finite product of copies of $H$. Each finite-image condition is clopen. For every fixed test the implication along an edge is closed and holds eventually, so the limiting assignment realizes all edge comparisons together. The converse follows when the tests at each rank have finitely many distinct languages, by matching them and the images in a clopen neighborhood of the assignment and using density. Identifying the historical rank tests with the corresponding language classes and attributing their algorithms are separate source checks. This bridge is unnecessary for the complete proof.
