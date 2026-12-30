# Paperman XII · Attaching repeated labellings

[Brief](brief.md) · [Baseline](baseline/paperman-xii.tex) · [Previous verification](../space/science.md) · [Decisions](../science.md#direct-tests-and-the-shared-argument) · [Factorization](../cuts/science.md)

## Before editing

I checked the supplied proof at SHA-256 `6392ce35b868eaba08be005dd645fdb28982b7dcb5f74470cc8c5f759b5afc3f` against the six sections of `2343eeb6`. This replaces the grouped equations in §3 and their quadratic bound. The [splitting and merging arguments](../space/science.md#before-editing) and the factorization theorem with successive cuts remain applicable. No additional duplication lemma is needed.

Fix a type $S$ at level $i$, put $K=K_S$, $N=|K|$, and allow $C=N2^N$ copies per parent in generation and the tests, with each type using its own bound. For a tree $U$ without $S$ at the root write $D_n(v)=D_{U+nS}(v)$ and $R(v)=D_S(\uparrow_i v)$. Assume $n\ge1$ and

$$
 n2^{|Z|}\le C\quad\text{whenever } R(u)=XZY
$$

for nonempty subsets $X,Z,Y$ of $K$, with setwise products. Then $D_n(u)=D_U(u)\times R(u)^n$, with Cartesian power and repetitions allowed. Deletion and permission give inclusion from left to right. Diagonals give $R(u)\ne\varnothing$, so $\{1\}R(u)\{1\}$ gives $2n\le C$ before $D_{2n}$ is used. The hypothesis holds for $n\le N$. Taking $n=r,r+1$ gives single attachment at multiplicity $r<N$, with $r=0$ immediate from $D_0=D_U$.

Induct for all $U,u,n$ on $C-n$ plus the sum of unused multiplicities of types present at the root of $U$. Fix $\alpha=\eta_\ell$ at $u$ so $R(w)\subseteq R(u)$ and $D_n(w)\subseteq D_n(u)$ throughout its class. Otherwise one missing label survives at arbitrarily fine precision and hence at the limit $u$. Write $R_\alpha(v)$ for the union of $R$ over the class of $v$. Call $(v,s)$ in the graph of $D_U$ good if the following condition implies that for every tuple $t\in R(v)^n$ some profinite $w$ with $\alpha(w)=\alpha(v)$ satisfies $(s,t)\in D_n(w)$.

$$
 n2^{|Z|}\le C\quad\text{whenever }R(v)\subseteq XZY\subseteq R_\alpha(v).
$$

At $u$ the two conditions coincide. The choice of $\alpha$ transfers the entire resulting labelling to $u$.

Compare graph elements by equality of $(\alpha(v),s)$ and inclusion of $R(v),D_{2n}(v)$. Splitting at the empty mark gives compatibility. Finite labels give finite index and preservation of memberships under limits gives closed principal upper sets. These sets induce exactly this comparison by reflexivity and transitivity. By decomposition depth a downward closed submonoid containing the generators equals the graph if it contains $dhd$ whenever it contains $d$ and $d\le h=h^2$. Indeed the longer decomposition gives $x\le dhd$ with $d$ of smaller depth. The graph and generators meet the hypotheses by baseline lines 146–155 and the finite coordinates $(\eta_m(v),s)$.

Goodness passes downwards since the condition on intermediate products passes upwards and tuples requested below are also requested above. The condition passes from $vw$ to $v$ by appending $R(w)$ to $Y$, since $R_\alpha(v)R(w)\subseteq R_\alpha(vw)$, and likewise to $w$. Thus a tuple at $vcw$ splits into two tuples around $\operatorname{diag}_S(c)$ and the two witnesses multiply around $c$. At the unit merge $2n$ unit flanks around the requested labels, one pair at a time by the arbitrary-premise rule. Letters follow with two empty factors. For a merge into $U$ the premise has one additional copy of an existing type. The intermediate condition includes exact factorizations, so induction attaches the tuple at the very source of the premise. Repeating the merge keeps it intact.

Suppose $d$ is good and $d\le h=h^2$. Suppress the common idempotent old label. The words $d,h,dhd$ have the same $\alpha$-image. Assume the intermediate condition at $dhd$ and write $F=R(d)$, $B=R(h)$. If $FBF\subseteq F$, use goodness at $d$ by factor inheritance. Otherwise for every $F=XZY$,

$$
 R(dhd)=FBF\subseteq X(Z\cup ZYBXZ)Y=F\cup FBF\subseteq R_\alpha(dhd).
$$

The middle set strictly contains $Z$ since the product exceeds $F$. Thus $(2n)2^{|Z|}\le C$ for every such factorization. Choose two flanks in $F$ and a middle in $B$ for each requested label. Induction at $d$ attaches all $2n$ flanks with the old label, decreasing the measure by $n$. Comparison transfers this one labelling to $h$. Merge the pairs there, using the arbitrary-premise rule after each merge. The result witnesses goodness at $dhd$.

## Downstream uses

In §2 reduction still leaves at most $N$ copies. In §4 the moved branches have at most $N$ distinct labels per fresh type. In §6 a deleted level or singleton needs just one attachment. The comparison trees, their premises, the languages, all dependencies, candidate replacements and thresholds use the enlarged caps. Each duplication reduces the unused multiplicity and strictly lowers the affected cost. Bounded size still gives finitely many types of computably bounded multiplicity. Thus the ranks, finite searches and compression argument retain their proofs. The ordinary source of a map has unrestricted multiplicities. Neither the morphism $\alpha$ nor decomposition depth is an input to the decisions. The hypotheses, projection, both oracles, separation and covering are unchanged.

The supplied proof is justified at the expert-note stage. The following check covers the implementation.

## Verification of the written revision

Applying the [diff](paperman-xii.diff) to the baseline reproduced the [source](../../paperman-xii.tex) at SHA-256 `0d2b564d926a7e44e0589b30776f0cda5aa6a4fbce7a6bb4561efa724383872d`. I read all six sections. Only §§2–3 changed.

* Lines 94, 130 and 137–141 distinguish the two bounds. The proof uses the simultaneous equality twice on the same $U$, including $D_0=D_U$. At 163–173 the enlargement holds for every factorization and $R(u)$ contains $\operatorname{diag}_S(u)$, giving $2n\le C$ even when $N=1$.
* At 176–186 the choice of $\alpha$ uses successive finite tests at the prescribed $u$. It suffices for the original tuple length. At 189–195 a factor inherits (*) with the same $Z$. The two witnesses for the split tuples have the required images under $\alpha$, so their product around $c$ has image $\alpha(vcw)$. Repeating an old merge uses the exact induction hypothesis at $v$, with one fewer unused copy.
* Lines 199–222 preserve the factorization theorem and its proof. At 225–229 principal upper sets recover the comparison. Its two inclusions have different uses. The first lets goodness pass downwards. The second transfers every flank and the common old label $s$ at once. At 231–239 the shared image of $d,h,dhd$ gives $F\subseteq R_\alpha(dhd)$. Thus (*) bounds the enlarged product, and the strict enlargement permits the induction at $2n$. Each merge at $h$ restores the unused coordinates by line 160.
* At 242, 261 and 283–285 the larger finite caps apply to all premise languages and dependencies. At 287 the branches of $\tau_v$ lie above $j$, the new branches at $j$ and $j-1$ occur once each where applicable, and the lower types have at most $N$ distinct labels each. The source in 294 remains unrestricted. The cost at 309, thresholds at 319 and 392, finite search at 372 and bounded remainder at 403 use only finiteness at bounded size and strict decrease on target duplication. Attachments at 403 and 412 use vacant levels. Decisions at 345–347 and 418–420 still operate on reduced inputs.

No scientific objection remains in this expert-note check. The verification concerns the supplied change and its consequences. It carries forward the earlier checks of unchanged external dependencies.

## Final check

The first diff at `68bdaf56` reproduced `0d2b564d` from the baseline. The [diff at the same link](paperman-xii.diff) now reproduces the final source at SHA-256 `58db5ac0623c1a41240bcc06c13aee06e085e04d204da4df19b496911af7011b`.

Line 169 now follows the induction from $F\cup FBF$ back to $F$. For every $F=XZY$ the middle factor decreases from $Z\cup ZYBXZ$ to $Z$ by at least one element, giving the factor of two at line 234. Line 230 names $s$ as the common labelling of $d,h,dhd$, exactly the old coordinate transferred with all $2n$ flanks at line 238.

I checked all equation references in the source and rendered text. Equation (1) gives transfer, (2) bounds the intermediate products and (3) is the contextual identity in §4. The local page-break control at 224–226 leaves the induction principle intact. No other change affects the argument. The expert-note verdict stands.
