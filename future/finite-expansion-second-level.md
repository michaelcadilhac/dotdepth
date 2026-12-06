# A finite expansion for the second positive level

## Result and scope

The finite saturation proposed in the preceding search is exact for
\[
P_2=\operatorname{Pol}(\operatorname{co}P_1),
\qquad
P_1=\operatorname{Pol}(\{\varnothing,A^*\}).
\]
Here \(\operatorname{co}P_1=\{A^*\setminus L:L\in P_1\}\). Thus
\[
u\le_{\operatorname{co}P_1}v
\quad\Longleftrightarrow\quad
v\le_{P_1}u.
\tag{1}
\]
The class \(P_1\) consists of finite unions of scattered-subword patterns. Its comparison says that every finite scattered subword of the first word is also one of the second.

The usual definition \(P_2=\operatorname{Pol}(\operatorname{Bool}(P_1))\) gives the same class. Indeed, \(\operatorname{Pol}(\operatorname{co}P_1)\) contains \(P_1\), since it contains the trivial base and is polynomially closed. It also contains \(\operatorname{co}P_1\), hence their Boolean closure by closure under unions and intersections. The reverse inclusion is immediate.

**The result below proves the finite computation step using the structural completion theorem already established in the proof proposal.** It uses that theorem and its cut preservation; it does not use the uniform additional-comparison procedure. General completeness of the proposed finite saturation remains unresolved.

Its completeness argument depends on the scattered-subword description of \(P_1\). It does not test the nested lower comparisons present at \(\Sigma_4\), and should be treated as a separate special-case result when assessing simplification of the general proof.

## 1. The finite construction

Fix a surjective morphism \(\mu:A^*\to M\), extended to \(K=\widehat{A^*}\). Records are
\[
(s,F)\in M\times2^M,
\]
with multiplication and order
\[
(s,F)(t,G)=(st,FG),
\qquad
(s,F)\le(t,G)\ \Longleftrightarrow\
s=t,\ F\subseteq G.
\]
Write \(\delta_s=(s,\{s\})\). A record is **true** if one source \(h\) realizes all its requirements:
\[
\mu(h)=s,\qquad
\forall f\in F\ \exists v_f:
\quad h\le_{P_2}v_f,\quad\mu(v_f)=f.
\tag{2}
\]

Start with the diagonal records and all their weakenings. Each stage \(N\) is a finite submonoid containing the ambient unit \(\delta_1\).

Compute the following submonoid of \(N\times N\):
\[
R_N=
\left\langle(q,q),(q,1_N):q\in N\right\rangle.
\tag{3}
\]
For every idempotent \(t=(e,F)\in N\) and every \(r=(s,G)\in N\) with \((t,r)\in R_N\), add
\[
\bigl(e,\ F\cup F\{s\}F\bigr).
\tag{4}
\]
Retain all old records, then close under products and weakening. Repeat until no record is added. Denote the final table by \(S\).

The construction terminates inside the fixed finite set \(M\times2^M\). Its only operations are finite products, subsets, and idempotence tests.

**Theorem.** The final table \(S\) consists exactly of the true simultaneous \(P_2\)-records:
\[
S=
\left\{
(\mu(h),F):
h\in K,\ 
F\subseteq\{\mu(v):h\le_{P_2}v\}
\right\}.
\tag{5}
\]

In particular, projecting to records containing a prescribed target image gives the \(P_2\)-pairs. The simultaneous version also supplies covering.

## 2. Why (3) computes the lower pairs

For a finite word over the alphabet \(N\), either keep a letter in both coordinates or delete it from the second. Consequently,
\[
(s,t)\in R_N
\quad\Longleftrightarrow\quad
\exists u,v\in N^*:
\ v\text{ is a scattered subword of }u,\ 
\Gamma(u)=s,\ \Gamma(v)=t,
\tag{6}
\]
where \(\Gamma:N^*\to N\) is evaluation.

These finite witnesses show that every pair in \(R_N\) is an \(\operatorname{co}P_1\)-pair. To prove the converse, we need one elementary automata observation.

**Observation.** A regular language \(L\) closed downward under scattered subwords belongs to \(\operatorname{co}P_1\).

Take a complete DFA with \(n\) states recognizing \(L\). A word minimal outside \(L\) under scattered-subword deletion cannot repeat a state along its run. Deleting the nonempty loop would give a proper scattered subword still outside \(L\). Thus every minimal excluded word has length less than \(n\).

There are only finitely many such words. Since every rejected word contains a minimal rejected scattered subword, \(L\) is the intersection of the complements of their pattern languages
\[
A^*a_1A^*\cdots a_kA^*.
\]
This proves the observation. No well-quasi-order theorem is needed.

Now suppose an abstract \(\operatorname{co}P_1\)-pair \((s,t)\) has profinite witnesses \(U,V\), with \(\Gamma(U)=s\), \(\Gamma(V)=t\), and \(V\le_{P_1}U\). Let \(D\) be the scattered-subword downward closure of the regular preimage \(\Gamma^{-1}(s)\). The language \(D\) is regular: in an automaton for the preimage, allow every letter transition to be traversed without reading that letter. It is downward closed, so \(D\in\operatorname{co}P_1\).

Since \(U\in\overline D\) and \(U\le_{\operatorname{co}P_1}V\), also \(V\in\overline D\). The nonempty clopen set
\[
\overline D\cap\Gamma^{-1}(t)
\]
contains a finite word \(v\). By definition of \(D\), it is a scattered subword of some finite \(u\in\Gamma^{-1}(s)\). These are the witnesses in (6).

Therefore (3) computes exactly the required lower pairs.

## 3. Correctness of the finite enrichment

Suppose all current records are true. For each record \(q\in N\), choose one common source \(h_q\) realizing it. Substituting these sources for the record letters gives
\[
\sigma:\widehat{N^*}\to K.
\]
Products and closedness imply that \(\sigma(w)\) realizes the evaluation record \(\Gamma(w)\) for every abstract profinite word \(w\). The empty word realizes the ambient unit.

Let \(t=(e,F)\) be idempotent and \((t,r)\in R_N\). Choose finite witnesses \(u,v\) from (6), and put \(a=\sigma(u)\), \(z=\sigma(v)\). Deleting the substituted blocks gives
\[
z\le_{P_1}a,
\qquad\text{equivalently}\qquad
a\le_{\operatorname{co}P_1}z.
\]
The polynomial-closure inequality gives
\[
a^{\omega+1}\le_{P_2}a^\omega z a^\omega.
\tag{7}
\]
Both \(a^\omega\) and \(a^{\omega+1}\) retain the entire record \(t\).

For \(f,f'\in F\), choose upper witnesses at \(a^\omega\), with images \(f,f'\). Equation (7) then gives a \(P_2\)-upper word of \(a^{\omega+1}\) with image \(f\mu(z)f'\). The source \(a^{\omega+1}\) already supports every member of \(F\). It therefore realizes (4).

Products and weakening preserve truth. This proves that every record in \(S\) is true.

## 4. The structural completion facts used for completeness

We recall the precise part of the structural proof needed here.

Let \(E_0\subseteq K\times(M\times2^M)\) be the diagonal witnessed expansion. At each step, from
\[
(H,(e,F))\in E_n,\qquad
H^2=H,\qquad(e,F)^2=(e,F),\qquad
H\le_{\operatorname{co}P_1}Z,
\tag{8}
\]
add
\[
\bigl(H,(e,F\cup F\{\mu(Z)\}F)\bigr),
\tag{9}
\]
and take closed products and weakening.

The structural completion theorem and cut-preservation argument in the accompanying proposal establish:

1. These stages are correct, and the final record projection is exactly the true table in (5).
2. Every stage admits cuts:
   \[
   (xy,l)\in E_n
   \Longrightarrow
   \exists p,q:\quad
   (x,p),(y,q)\in E_n,\quad l\le pq.
   \tag{10}
   \]
3. At each literal, the records are precisely the weakenings of its diagonal record.

For the last assertion, \(\{\varepsilon\}\in\operatorname{co}P_1\), and polynomial closure therefore contains every finite singleton. A finite word has itself as its only \(P_2\)-upper word. Correctness gives the literal restriction, and the diagonal supplies every allowed weakening.

The semantic construction in this section is used only to prove completeness of the finite computation. The algorithm of Section 1 does not manipulate its words or compact rows.

## 5. Completeness: lift an actual insertion to a finite lower pair

We prove by induction that every record occurring in \(E_n\) belongs to \(S\). Initialization is immediate. Fix an insertion premise (8), and put
\[
t=(e,F),\qquad r=\mu(Z).
\]
The empty-support case adds nothing, so we may assume \(F\ne\varnothing\).

### A finite language associated with the requested record

Construct an automaton whose states are the records in \(S\), with initial state \(1_S\). For every \(p,q\in S\), allow an \(\varepsilon\)-transition
\[
p\longrightarrow pq
\]
carrying record \(q\). For every letter \(a\in A\), allow an \(a\)-transition
\[
p\longrightarrow p\delta_{\mu(a)}
\]
carrying that diagonal record. Accept at the states \(q\ge t\), and call the accepted language \(L_t\).

The language is regular and downward closed under scattered subwords. To delete a matched letter, replace its transition by the \(\varepsilon\)-transition carrying the same diagonal record. The observation of Section 2 therefore gives
\[
L_t\in\operatorname{co}P_1.
\tag{11}
\]

### Cuts place the actual source in its closure

Every finite scattered subword \(a_1\cdots a_k\) of \(H\) supplies a factorization
\[
H=H_0a_1H_1\cdots a_kH_k.
\]
Repeated cuts in \(E_n\) attach records to these factors whose product dominates \(t\). By induction the factor records lie in \(S\). At each displayed letter, replace its record by the full diagonal record if necessary; this only increases the product.

The factorization gives an accepting path for \(a_1\cdots a_k\) in the automaton. Thus every finite scattered subword of \(H\) belongs to \(L_t\). The finite forbidden-pattern description from Section 2 shows that
\[
H\in\overline{L_t}.
\]
By (8) and (11), also \(Z\in\overline{L_t}\).

The set \(\overline{L_t}\cap\mu^{-1}(r)\) is nonempty and clopen. Choose a finite word \(z\) in it. Hence
\[
z\in L_t,\qquad\mu(z)=r.
\tag{12}
\]

### Read the accepting path in the finite record alphabet

An accepting path for \(z\) gives a finite word \(w\) over the alphabet \(S\): read every carried record, including those on \(\varepsilon\)-transitions. Its evaluation is some
\[
q=(e,G)\ge(e,F)=t.
\]
The subsequence \(v\) consisting only of the letter-transition records evaluates to
\[
\Gamma(v)=\delta_r.
\]
We may insert a unit \(\varepsilon\)-transition so that \(w\) is nonempty.

Since \(v\) is a scattered subword of \(w\), it is also one of \(w^\omega\). Consequently,
\[
w^\omega\le_{\operatorname{co}P_1}v.
\]
This supplies the abstract lower pair
\[
(q^\omega,\delta_r)
\]
in the finite monoid \(S\).

Now \(q^\omega=(e,G^\omega)\) is idempotent. At its fixed point the finite construction contains
\[
\bigl(e,\ G^\omega\cup G^\omega\{r\}G^\omega\bigr).
\]
Because \(F\subseteq G\) and \(F^2=F\), every positive power of \(G\) contains \(F\). This record therefore dominates
\[
\bigl(e,\ F\cup F\{r\}F\bigr),
\]
which is the record of the actual insertion (9).

Thus every elementary insertion projects into \(S\). Products and weakening preserve this inclusion. Closed generation also preserves it, because the record coordinate is finite. The induction is complete.

Structural completeness puts every true record in the final semantic projection, hence in \(S\). Together with Section 3, this proves (5). \(\square\)

## 6. What this removes, and what remains

For this case, the effective part is exactly a finite expansion:

* start with the diagonal monoid;
* compute finite lower pairs by matching and deleting record letters;
* enlarge the idempotent records;
* close under products and repeat.

No target procedures, additional-comparison allowance, group descriptions, or selected tuples of lower demands occur. The finite automaton in Section 5 is a proof device; its states are the same records already in the expansion.

There are three ingredients beyond the construction itself, and each has a specific role:

| Ingredient | Role |
|---|---|
| Simultaneous correctness | Makes substitution realize a whole support at one source. |
| Cuts of the semantic stages | Turn finite scattered subwords of an actual source into paths over the finite record table. |
| Regular downward-closed languages | Turn those paths into a lower-class test, so the actual comparison transfers membership to the middle word. |

The structural completion theorem is still the source of completeness of the semantic construction. The present argument removes the uniform effective induction for \(P_2\); it does not replace that structural theorem.

### Why the same proof does not immediately handle the next level

At the next step the reverse comparison would use \(P_2\). For any infinite profinite word \(H\), its \(P_2\)-downset contains \(H\) and contains no finite word. Indeed, if a finite \(x\) satisfied \(x\le_{P_2}H\), the singleton test \(\{x\}\in P_2\) would force \(H=x\).

Thus the finite-word extraction in (12) cannot simply be repeated with \(P_2\) in place of \(P_1\). This identifies the exact limitation of this proof. It does not disprove completeness of the finite saturation at higher levels.

## 7. Two further consequences for the ongoing search

### The Boolean lower class admits a slightly stronger rule

The following stronger update is unnecessary for the theorem above. We record it only to distinguish two possible choices of lower class. The update
\[
(e,F)\longmapsto(e,F\cup FGF)
\tag{13}
\]
is sound whenever \((e,F)\) is idempotent and is a \(\mathcal V\)-pair with a record \((s,G)\). In the substitution proof, the middle word itself realizes every member of \(G\), so its upper witnesses can be used in (7).

For the Boolean class \(J=\operatorname{Bool}(P_1)\), this stronger rule also computes exactly the \(P_2\)-records. In the path argument, replace the final comparison by
\[
w^\omega\equiv_J w^{\omega-1}vw^\omega.
\]
Both sides have every finite word over the content of \(w\) as a scattered subword. The second evaluation has support
\[
B=G^{\omega-1}\{r\}G^\omega.
\]
Applying (13) at \((e,G^\omega)\) gives support
\[
G^\omega\cup G^\omega B G^\omega
=G^\omega\cup B,
\]
which again dominates \(F\cup F\{r\}F\).

This proves equality of the final outputs of these two computations: the original rule with lower class \(\operatorname{co}P_1\), and the stronger rule with lower class \(J\). It makes no claim that their rounds coincide. The original rule with lower class \(J\), and the rules for general higher classes, remain separate questions.

### Exact support multiplication cannot coexist with old stability in general

The earlier four-element example gives a stronger architectural conclusion. Let
\[
M=\langle a\mid a^4=a^2\rangle=\{1,a,e,g\},
\]
and take the Boolean semilattice variety \(\mathbf{SL}\). There is no finite correct and stable relational expansion over \(M\) whose support map satisfies the equality
\[
\rho(xy)=\rho(x)\rho(y).
\tag{14}
\]
Here correctness and stability have their original meanings from *main.tex*, and \(\eta(x)\in\rho(x)\) is required.

To see this, use the canonical alphabet \(M\). The preimage of \(a\) is the language consisting of one letter \(a\), surrounded by letters \(1\):
\[
\{1\}^*a\{1\}^*.
\]
It belongs to \(\operatorname{Pol}(\mathbf{SL})\). Hence no correct pair can lead from \(a\) to another image.

Choose \(x\) in a proposed expansion with \(\eta(x)=a\). Correctness forces \(\rho(x)=\{a\}\). By (14), the idempotent \(t=x^\omega\) has
\[
\eta(t)=e,\qquad \rho(t)=\{e\}.
\]
Put \(r=x^{\omega+1}\), whose source image is \(g\). The abstract one-letter powers witnessing \(t,r\) have the same content, so \((t,r)\) is an \(\mathbf{SL}\)-pair. Old stability would require
\[
ege=g\in\rho(t)=\{e\},
\]
a contradiction.

Thus a return to an old-style stable expansion would have to allow genuine relational multiplication, with support products contained in the product support, or use a weaker completeness condition. Merely choosing a different submonoid of \(M\times2^M\) cannot restore the old combination of correctness and stability.

## Relation to the revised general proof

The general proof has also received a local simplification. In its normalization calculation, the reverse comparison directly supplies a comparison for the dual lower class. Including the original finite lattice where needed gives a lower lattice whose polynomial closure is the desired positive level. One insertion now proves the required top comparison.

That change removes the intermediate lower-level equivalence argument and the explicit group-cancellation calculation. The auxiliary lattice is used only in that local proof; the actual stages and the uniform exact-computation statement are unchanged.

The full proof therefore remains at **7/10** for cleanliness relative to the old *main.tex*. The finite proof above settles a substantial special case of the proposed simplification, while the general replacement for the effective induction is still missing.
