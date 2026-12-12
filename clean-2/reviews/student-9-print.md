# Round 9, c · independent student reading

Source SHA-256 13ad055db621dd42880cd71d2023e295cf8c8121b4c860456591ecff71cfd97a. PDF 49ecdaf7. Fresh first-year Track B reader. Locations use rendered page and column, from main.columns.txt. I reuse inputs within each check.

**1L, abstract.** “true on every word” — {ab} vs {bb}, j=1, ∃x a(x) works by “order and letter predicates”. “positions in increasing order” — ab over A={a,b} at 1 gives ε,a,b. By “words allowed” this lies in A∗ a A∗. k=0 gives A∗ or ∅ at one, complement of A∗ b A∗ allows a∗ at two. “Restricted” drops ε there.

1L “all unions of preimages” — map a to 1, b to 0 in ({0,1},max). The fiber 1 = A∗ a A∗ separates 1 from 0. “unions of intersections” uses ∩ over rejected fibers for each accepted one, then ∪. “may need limits” — unary even vs odd positive lengths at two, where each singleton uses empty-word gaps (complement of A∗ a A∗), so every pair of distinct finite words is distinguishable. “eventual images” — a^(n!) stabilizes by eventual periodicity, multiplied by a gives odd lengths, contained in odd by “sufficiently late”. “above” at one also compares a to aa by the unrestricted gaps.

1L “failure” — ε≤a at one by the gaps, 0→1 thus fails. “above the same u” — h=ε=hh, v₁=v₂=b, z=a allowed by A∗, yielding bab above ε. F={0} acquires 0·1·0=1, retaining 0. “at concatenated words” — multiply {1} at a by {0} at b to get {1} at ab. “keep” — {0} at every b^(n!) thus also at its limit. “states of image s” — recording {0,1} for image 0 licenses both with one base. “justified” — this insertion into {0} has the same-image witness ε. The detailed state test is still to come.

1L “reversal” — complement of “has a” contains h=ε, excludes z=a, so insertion premise at two fails exactly when that level-one test distinguishes z from h here. Introduction restarts independently. “ending” — ba vs bab agree on the existence of a, by “positions”.

**1R.** “still witnesses” — positions 1,1 in a keep equality, order and letters in ab. “last letter” — x=1 fails for y=2 in ab. Hence “given two regular languages” generalizes this exact one-vs-two test.

1R “order” — W existential, X={ab}, Y={a}. ∃x b(x) works, reverse fails by “still witnesses”. “membership” — change Y to A+∖X and necessarily L=X. “empty blocks” allow ∀x a(x) at j=2. “part of the input” includes j=4 beyond the cited three.

1R Theorem 1 promises witness syntax too. “Adding a block” — paper's aba, marks 2,3 → a,b,ε,a,ε by “before … between … after”. {a} b {ε} a {ε} works, k=0 gives {a} with L₀={a}. “finite unions” allows either that product or {a} in Pol(V) if V contains both needed factors. Footnote “unused” — ∃x true excludes ε. “must be empty” follows since no x exists there.

1R footnote “negate” — X={ε}, Y=A+ at j=2 gives ¬∃x true. At one only true works on ε and then Y must be empty. Heading duplication only in extraction.

**2L.** 1R A+ to A∗ by “To alternate quantifier types we take complements at the preceding level.” (1) makes Π₁ contain “no b” as complement of A∗ b A∗, hence Σ₂ contains A∗ a (no b).

2L “restrictions” — A∗ on {a,b} induces true on A+, so ε disagreement cannot affect X,Y there. “deleting” — aba → aa. Complement of union of “has a” and “has b” gives {ε}, so 1R “last” uses A∗ a {ε}. “one step W = Pol(V)” generalizes (1). “two-sided quotient” — for L ending in a, x=b,y=ε, w=ε fails, w=a succeeds. V must also allow the resulting test on w.

2L “joint action” — DFA for contains a and DFA for only b's yield M={1,p}, b→1, a→p=p² by transformations. I={p}, J={1}. “intersect … then … union” keeps each s, discards every m. In reverse one separator does all. “fails” for swapped fibers by b,ba and deletion. “Must two such words exist” — unary words a⁴,a⁵ separated by {ε} a … a {ε} with every gap {ε}. Even pointwise success need not give a finite union for multiples of four. Hence “allowing profinite words”.

2L “eventually stabilize” — powers a^(n!) eventually fix each finite action, giving u∈K divisible by four. Ua has residue one by “multiplying”, and belongs to the second language by “eventually”. “equivalent” promises an ordered pair across the two languages, still to prove. **2R** “independently” — Σ₁, u=b,z=b, v₁=ab,v₂=ba give b≤bb b≤ab b ba by deletion.

2R “possible together” — take A={a,b,c}, Σ₁ and words of length ≤3, longer→0, identifying ab=ba and their contexts. Image s=[ab] permits target [acb] from ab and [bca] from ba by deletion, never both. Thus two singleton T entries, neither source gives that pair in D. “single u” distinguishes their quantifiers.

2R Ex. 2 “common scattered subwords” — aa, bb both map to 0, each below one length-three target. Length ≥4 excluded by Σ₁, listed common deletions all nonzero. “generate” shifts from membership (2) to obtaining F. “multiply witnesses” — at a and b use ab and a for the first and b for the second, giving {ab·b,a·b}={0,ab} since abb maps to 0.

2R–3L “interior copy” — A∗ a A∗, V trivial, content monoid, h=lim a^(n!)=h², w=a, z=w′=b. Mark copy 1 of a⁴, replace copy 2 via quotient A∗. The word abaa has content {a,b} of hzh. “enlargements” — F={{a}}, F²=F. G adds {a,b}. Another z=c gives {a,c}, and multiplying keeps both via {a}.

3L “least” — dropping {a,b} from G by “weaken” must remain available in every solution. “single member” — the product above includes both extensions in one set without any union rule. Thm 4 requires the converse beyond soundness of (3).

3L “just the table T” — 2R Ex. 2 needs aa,bb split. Refine µ by content, reach (0,{a}) on aa, (0,{b}) on bb. “for insertion” — V trivial permits ε,b, so (4) forces b via {1}{b}{1} at the identity. “complete” asks for all D there, “correct” for one common source of projected image, as 2R requires.

**3R.** “another state” — µ constant, λ tracks content, S={1} everywhere. ε witnesses correctness even at state {a}. (5) gives both subsets there. “prescribed regular language” — restricting sources to {a} excludes ε. New β would need to preserve this distinction.

3R “both µ, β” — β tracking length 0,1,≥2 and content fixes {a}, so (6) now requires h=a for u=a. “trivial morphism” forgets this restriction. “single refinement” warns ∩λ pointwise need not be attained globally.

3R “recognize one” marks the shift from existence (6) to effective Thm 7 for V=Π_{j−1}. At j=1, 2L's contains-a morphism only needs {A∗ a A∗} plus constants, reused in unions of intersections. “rules … at finite states” — aa and bb may now reach one state 0.

3R–4L “family” avoids the 2R merger by storing separate sets. “cover” — at state p (contains a, 2L), A∗ a A∗ covers, image {p} bounds D(a) by “also contains”. “trees” — ab split into a,b has product p·1. “count rounds” — in trivial V at identity insert a, obtaining {1,p}, then subsets. “at u itself” now needs a uniform bound as states grow.

4L “record membership” — Lₐ=A∗ a A∗ fixes only p, L_b=A∗ gives both images, so (5) can use one set at each of these two states. “need not be idempotent” relaxes 3L (3) for the search only. With h=b, s=1,F={1},z=a at i=1, b^(n!) keeps s,F and its limit squares to itself (“idempotent limit of powers”). At i=2 switch z to ε so z≤Σ₁b. “entire set” requires the same b with F and s, motivating relations.

4L “groups” would allow parity at the base. “covering” — Ex. 2's fiber 0 is covered by the two repeated-letter tests, each missing one of aba,bab. The witnesses aa≤aba and bb≤bab bar individual separation. A singleton list permits ∪ because all pieces miss the same language. Thus exclusion from T concerns joint failure.

4L–R “compare” — j=3 gives 5/2 over trivial base, singleton list gives separation. Relating Boolean closure here to complements in (1) deferred explicitly. **4R** resets finite words. “left quotient” — a⁻¹{ab}={b}.

4R “Joining” — track contains a and parity: a→(p,odd), aa→(p,even). “syntactic” for contains a merges these by all contexts, distinguishing b already at ε,ε. “replace” — b→a keeps a yes-test on any context, giving 1≤p, ↑1={1,p}.

4R “adjoin” — for L=contains a, add A∗, so q(b)={A∗}⊂q(a)={A∗,L}, q⁻¹(↑q(a))=L. Quotients ensure this inclusion survives multiplication.

**5L.** Lemma 8 “consume” — a⁻¹(A∗ a A∗) gets A∗ a A∗ or A∗. LR identity splits R at first letter, ε contributes L. “superimpose” — in aba mark a at 1 for one product and both a's for a second, share 1. With trivial factors q, replacing b by any word retains both. Finitely many such products yield ∩ as needed in 2L.

5L “complements suffice” explicitly identifies the operation from (1) in Pol(Πᵢ), Bool(Σᵢ). E.g. Containing a and omitting b comes from ∩ of Σ₁ and Π₁ tests already in Σ₂ by Lemma 8. “no two finite words” returns to 2L. “tuple” — coordinate recognizing {a} splits a,aa.

5L–R “simultaneously” — u=lim a^(n!) meets (p,even) already at aa, multiply by a for (p,odd). Prescribing the joined coordinate gives an open cylinder. “closure” contains u for the positive even powers by this same sequence.

5R “diagonal” — from aⁿ first keep even terms for parity, then multiples of six for mod 3, and continue, retaining stabilization. “nested preimages” — an open member fixing parity and mod 3 at the limit contains every sufficiently refined cylinder. “continuous images” — parity projects the closed even cylinder to a closed singleton.

5R “same image” — u contributes even parity already achieved at aa. “preserves … products” — u·a approximated by a^(n!)a. “isolated” — any two-factor limit equal to a has only ε·a or a·ε available. “insertion” — mod 3, a^ω maps to 0 and a^(ω−1) to 2.

5R–6L “violating” — contains-a excludes b, so failure a≰Σ₁b persists throughout two clopen tests. “compatible” — b≤ab survives prefix u by density. Lemma 9 “intersect” — u=ab against {a,b} uses both letter tests, then ∪ handles X. This supplies 2L's converse.

**6L.** “Return to the surjective recognizer” — Ex. 2's two-piece cover uses different missing targets as allowed by ∀u∃m. A common source would force one piece to meet both. “directed V-pair” — Σ₁ gives (0,aba) via aa. “factorization” — ab≤Σ₁aab allows split a|b → aa|b by deletion.

6L “finite number” — ∩ on left requires a, right b, concatenation forces ordered split. Compactness gives all constraints, then images give (7) with compatibility in reverse. “only the finite image” — b maps to 1 in 2L's example though bb≠b. Need an insertion argument beyond word idempotence.

6L–R Lemma 11 “both surrounding powers” — k=1, exponent 2, n!=6 permits 2+4 and 4+2, hence one unmarked copy in w⁷. Quotient transfer as in 2R–3L, w=ε forces k=0. “least word relation” P returns for soundness.

6R “projection” — a limit of bases keeping targets aba,bab would still admit each separately by compactness, requiring a common limiting base. Lemma 11 at h²=h gives (3) by (7) and transitivity. “other inclusion” changes from soundness at words to generating D at λ-states, p projecting back.

6R “independently” — λ=µ, V trivial, e=1, choose F={1} from ε and m=p via h=b,z=a, bb≠b. (8) yields {1,p} without shared h. “pulled back” — convergent words eventually have fixed λ-state, explaining (9)'s lower bound.

**7L.** “whole language” — 2R–3L content example, J={{b},{c}} inserts via G_b G_c in one round then removes {a,b,c}. “single available F” — separate alternatives {aba},{bab} at 0 would permit neither mixed product in (8), explaining concern with (4).

7L Ex. 15 “least” — L_aa in Ex. 2 has images {aba,0}. “ww still has state e” — w=aa, F={0}, every aa·word·aa still maps to 0. “J₁=M” permits M at ε then M{a}M{a}M gives that entire L_aa image. Neither repeated-letter test yields both length-three targets.

7L–R “maximal” — union {0,aba,bab} lies only on (9)'s right side. “before we can decide” motivates τ. Take V=Σ₁ and µ=λ tracking content, τ only presence of a. At e={b}, Uₑ=A∗ even allows ∅-content middle, barred by exact “contains b”. Thus Jₑ⊆Jₑ^τ can be strict.

7R “exact comparison” switches Uₑ by (10) for proof only. In the preceding test with µ=λ use “contains b” instead, excluding ∅. “may extend outside” — L_aa at 0 includes aba but image fits {0,aba}. (11) suffices by “u ≤W v then implies v ∈ L” and weakening.

7R “suppressing τ” — same proof with respective Uₑ. In 2L's max-like monoid, V trivial, e=p,F={p}, L=L′=contains a, Uₑ=A∗, so arbitrary middle still gives {p}. “empty word and letters” — U₁=A∗ gives M, M{p}M={p} for a.

**8L.** “finite monoid T” is local to forest statement. “binary node” — ab joins p and 1. “Adjacent bounds need not agree” — even at state 0 in Ex. 15, alternating aa,bb yield distinct bounds. Arbitrarily long flat nodes still have height one. Need bounded operations despite this.

8L “interval” — already two successive Ex. 15 bounds give {0}, idempotent. A block beyond binary height capacity forces some such interval generally. “last full block” — recorded F,G,F,H uses first through third together, then H alone. L,L′ are the two chosen intervals.

8L “strictly between” — the G block's state is e by e²=e, so Uₑ covers it. Adjacent intervals can have ε of state 1≠e between, hence direct concatenation. “Discard” leaves no F, giving ≤|E| steps with ≤2r boundary languages each. “All words” extends finite lists to limits by clopen union.

**8R.** “Extra languages” — a lone U₀=A∗ might exceed Ex. 15's bounds, but the list still contains a suitable L_aa at aa. Cor. 17 follows by (9). “at u itself” shifts from Lemma 16 to Thm 4. Derivations needing n rounds at refinement n would evade any fixed round limit.

8R “in that order” — insert to {1,p}, multiply by {p}→{p}, weaken to ∅, take a constant limit. Products preserve inclusion and limits, so post-limit multiplication can move earlier. τ returns as restricted comparison. “Counting” — size just dropped, but right products of {1} give four subsets, those of {1,p} only ∅,{p},{1,p}.

8R–9L “weight one” — {1}→{1,p} above. On FE, left multiplication sends {1} strictly up, {p} to itself and {1,p} to itself. A permutation could not have that strict rise. Weight zero cannot increase the count either.

**9L.** “Weakening” — {1,p}→{1} loses depth in this monoid, since products cannot recover exactly {1} from a strict insertion. “larger set” keeps {1,p} through weakening, uses max depth for products and a constant subsequence for limits.

9L “idempotent power” — with a³=a², F={1}⊆G={1,a} gives H=G²⊇F, still at h by h²=h. A strict insertion pays one extra depth, equality needs none. Thus b suffices by weakening. “fixed round” now lets k vary independently by successive joins.

9L–R “exhausting” — τ with only presence of a (7R) wrongly allows b→ε. Adding “contains b” deletes that pair. Projection only forgets tests. “enlarged set alone” — {1,p} arises from {1} with m=p or itself with m=1, losing the inserted data.

9R “replace only u” — β=parity maps (ε,{1},p) to (even,{1},p), distinct from (even,{1,p},1). Lemma 20 asks pointwise equality for sets after ∩, eventual global equality for these finite triples.

9R “images” — fixing the first k coordinates of u eventually fixes parity, and nested compact fibers guarantee every persistent value. “lifts” — odd·odd has representatives a,a giving aa, even. Weakening can discard the image element after lifting. “all k” transfers idempotence, round n transfers F.

**10L.** “relaxed case” — eventual contains-b test transfers b-presence hₖ→zₖ→z. “factorization of a state” — odd·odd gives even but cannot split ε. Thus project generated pairs, permit another word h for each β, recover u by closedness and joined neighborhoods.

10L Thm 4 “uniform bound” forces D through every R_b,k into P_b, soundness forces any larger G equal to D. “subset” — Σ₁, parity, singleton odd above ε cannot appear at round zero, yet has depth zero since multiplying nonempty subsets of a group never shrinks size. “just one set” returns to correcting the Ex. 15 merger under projected image p.

10L–R “allow” — q tracking contains a gives ρ_q(p)={p}, ρ_q(1)={1,p}. “Although” — h=b,z=a maps in q to 1,p, so h^(ω+1) vs h^ωzh^ω yields 1≤p. Lemma 11 supplies this even if h²≠h. “forbid” — Lₐ=contains a excludes image 1, realizing D(a) exactly.

10R “need not belong” — β=parity, even words fail upward closure ε≤a. γ constrains only the subcover index, q uses W tests alone. “least sets … shrink” by projection, D(u) still below by completeness. As in 10L, varying β and closedness convert neighborhood witnesses to u.

10R–11L Ex. 22 “four residues” — {1,g²} is idempotent and adding its g-sandwich gives all four. “cofinite” — {ε} a A∗ has every length ≥1. Multiples of four force infinitely many lengths. “every refinement” — at λ=µ, n=4 works. a⁴ alone defines its singleton, yet a⁴≤Π₁aᵏ for k=0,…,3 forces all states' images at e. For general λ use an idempotent exponent.

11L “extra images” — h=a^ω shares state e, inserts a²→ha²h of image g², obtaining M in one round. “subset” repeats 10L's group test with {g}. Remark 23 “choice of generators” — replacing a by letter g∈M sends a² to [g][g], evaluation g², while [g²] needs a representative in reverse. I will check where changing the alphabet or generators is needed.

11L “representative” — [g²]→a², its powers keep images by composition. “Return to an arbitrary input recognizer” returns to universal separators with β trivial, ρ_q correct. In 10L's presence test, X=no a implies q(X)={q(b)} hence U_F=A∗ since q(b)≤q(a).

11L–R “least µ-image” — for that X, ε forces every word by deletion, so any Σ₁ superset has image {1,p}. In general correctness fixes one h∈X for all m in ρ_q(x), density realizes each image, taking U_F proves equality.

11R “same U_F” — swapping X to contains a gives that test itself against ∅ and no-a. Ex. 25 “match” — v=ab, prefix a, suffix a leaves b, hence quotient L_b. q captures L_ab exactly at ab. For aa or aba, L_aa forces only 0 or aba by Ex. 15. D(aba) likewise includes 0 via abaa.

11R “another state” — q(aab) lacks ba, q(aba) adds ba, but aab≰aba by length. Only aa below aba has image 0 and lacks b. “minimal” — q(aa),q(bb) force U_{0} to add aba,bab while excluding ab,ba. “least language” — unary multiples of four, remove any extra length from a cofinite candidate and still retain all four residues.

**12L.** “How can we find” moves Prop. 24 from existence to computation. “suffices” — at aab a cover language L_aa bounds q-comparisons by {0,aba}. a source aa of image 0 certifies that bound. Products concatenate sources, weakening keeps the same one. Insertion next requires its own check.

12L (14) “some word” — h=a⁴ can be powered to a^ω preserving image 1, F={1} and comparison against z=a at i=2 by initial intervals. “keep F” — switch F to {1,g²}, insert a² first at a^ω. a⁴ cannot carry F by singleton. Now g gives {g,g³}, union M. At i=1 no order test remains.

12L–R “both arguments” — at i=3 use z′=ε carrying (1,{1}) initially. Inserting at a^ω one level down compares a^ω≤Π₁ ε, so keep (1,{1}) at ε while collecting above it by ε≤Σ₁a^ω. “shrink” allows (1,∅) too, never changing the first coordinate.

12R “least” — [ {(a,(g,{g}))} ] contains (a²,(g²,∅)) by product then weakening and unit at ε. “after multiplication” — monoid 1,x,y,0 with x²=y and other nonunit products 0, order 0<y only. ↓x·↓x must include 0 below y, motivating D(H).

12R “factorization” — [ {(aa,g²)} ] on the cyclic group is product-closed yet offers no values at a, so (15) adds substance. The recognizer graph does factor g²=g·g. Constant S=M shows S(ε) may exceed ↓1. Full support of the graph at a^ω in Σ₂ is M by Ex. 22.

**13L.** Lemma 27 uses 10 before (15) to split a support witness, closed projection for limits. “same u” — graph on both sides at a^ω gives (1,{1,g²}) using a^ω and a^ωa²a^ω separately. Both need this first word, as in (2).

13L “full supports on both factors” — a singleton in a product may come from larger factors by downward closure. “coordinate” — keep ℓ=1, F={1,g²} in Ex. 22, m=g from a. h=a^ω permits both choices of outside values, so g_m(t)=(1,M). Soundness needs F in the support and h²=h.

13L–R “strict” — m=1 would leave F unchanged, already included by Q. “other” coordinates shrink only by weakening within a generator, products preserve soundness via Lemma 27. “dominates” — start F={1}, insert g and g² separately. Multiplying adds g³, weakening recovers {1,g,g²}.

13R “whole value” — t²=t also keeps ℓ in repeated multiplication. “analogue” changes from graph supports to R=[B]. “at a limit” — a^(n!) gives eventually {1}, its limit has M. Inserting g at this limit supplies a missing value, unavailable from limits of products alone.

13R Thm 31 “last hypothesis” — e.g. B supplies ε,a and their images, [B] covers a² while B need not. Starting smaller than [B↑S] is allowed only if the supports at ε,a reach Q_b. Need to recover d(F) even with delayed entry.

13R–14L “first coordinate” remains in [B], hence sound inclusion. “any surjective” — λ constant now fine since Q₀ sends all values to one state by union. Product witnesses can concatenate, no lift at prescribed u needed.

14L “whole value” — use ℓ={1}≤ℓ′={1,g} under set inclusion and same F. Powering both coordinates retains t by monotonicity and t²=t, preserving at least d(G) by multiplication. Thus Lemma 19 still bounds rounds using only the changing coordinate.

14L “entire t” — constant (1,{1,g²}),m=g persist on the subsequence from 10L, now by closed graph of S. “Covering” — to exclude g² for the graph, Y is the clopen length-2-mod-4 fiber. For general S use compact projection, permitting Lemma 9 again.

14L–R “include l” — x=1 does not force ℓ=g to be idempotent. State (1,g) prevents applying the insertion too early. “generators” — for v=a in the Σ₂ graph example, V={a} realizes {g}, available from B↑S ⊆ Q_b. V and script V distinguish language and class in print.

14R “forest” uses (e,ℓ) to retain both products, same F intervals as 8L. “before weakening” — if larger ℓ alternates on converging products, even terms alone fix one larger value. Clopen covers then projection give (17). Since no sound F strictly exceeds full support, only ℓ needs weakening at the depth deadline.

14R–15L “without first solving” turns (17)'s generator hypothesis into a construction of sequences for ↑. “whole of L” — constant unit α into {0<1} with min includes 0 after weakening. Empty sequence gives I(α), adding one level-2 step can use the cyclic graph as its own separately specified S.

**15L.** “hypothesis” — to give the preceding cyclic step a sound coordinate use (18)'s α. At a^ω it starts with (1,{1}), reaches (1,M) in one level-2 round. First coordinate fixed, so power requirement automatic. Repeating saturated rounds leaves the same relation but changes the supplied instructions.

15L “second argument” invokes (15). “splitting one” — ab|ba = abb|a gives j=2 and x=b,y=a. Clopen intersection enforces a common finite representative for both decompositions. Fixed-j subsequence transfers that split.

15L–R “intact copy” — h=a^ω=a·a^(ω−1), z=a^(ω−1)=zh. Split t=(1,{1}) as (g,{g})(g³,{g³}). Multiply the right factor by update r on h. Tr=r by Lemma 30, symmetric if the intact copy is left. Earlier and later factors stay on their respective sides.

15R “two prescribed preimages” — parity odd·odd permits a split of approximants in that product neighborhood. More coordinates force both limits. Finite values stabilize on a subsequence. “letters” — in ε·a·ε only a cannot be a new idempotent insertion, hence T(ε) can enlarge values on either side of τ(a).

15R–16L “no marks” — Σ₁ lets every word above ε, Σ₂ only ε via Π₁ singleton. For graph T of µ, the first case gives I₀=M by one simultaneous insertion, U=A∗ and U a U exactly contains those above a. Second gives I₀={1}, U={ε}.

**16L.** “substitution” — I₀ absorbs T(ε) since it contains 1 and lies in I₀=I₀². “Adding one” — α_T(a)=(α(a),↓τ(a)) gives the middle factor before multiplication by the recovered I₀ on both sides. b is now measured in D(H).

16L “even for b=0” uses unconditional stabilization in the proof on 14L. Thus multiplying by the enlarged unit gives the tested letter supports and meets Thm 31. “copy” (21) must track an old strict insertion while leaving new coordinate intact, then close again under new rounds.

16L–R “adjoin” — append full M at a^ω (idempotent) to old (1,{1}). Insert g to enlarge only the old set, then weaken M to {g} if needed. Reversing projection preserves strictness. “Even if” k=i and S=T, one old round gives schedule b new, one old, b new by (20),(21).

16R “without evaluating” builds a description. “now compute” asks for R[K] from a sound description. No rounds for α(a)=(g,{g}) gives (g^r,F) for F⊆{g^r} via submonoid and weakening, with no new values from limits.

16R–17L “drop” — (22) for h=a⁴,z=a at i=2, t=(1,{1}), requires output somewhere, so a^ω is permitted although a⁴ cannot carry the update. For general V=parity tests, h=z=a satisfies h≤V z, yet h^ω is even. A new middle word may be needed.

17L “need not realize m” — V parity, h=b,z=a. Recognizer records content and, only while b absent, parity (a congruence). F={image of b} idempotent, m=image of a forces odd. Yet J=F{m}F occurs at b^(ω−1)ab^ω of even parity, above u=b^ω in V. Lemma 30 adds J, FJF=J. Lemma 38 thus projects actual generators both ways.

17L “Any two” — h=ε,z=a always Π₀-comparable. “same z” — at i=2 take z=a,h=a⁴ as earlier. z≤Σ₁h puts t in the support above z, and weakening gives ↓t there, paired with g. This is (23), with Q now collected and S retained.

17L–R Ex. 39 “list” — formally r=s=1 gives X C X then Y X Y C Y X Y. “separately” — constant m, Q=T recording length capped at 2, targets length 0 and 1. Each occurs alone, Σ₂ tests ε and nonemptiness rule out one z below both. “increase” — one highest-level removal can add two blocks.

17R “erase” — last (3,[C]) allows prefix P, [C], or e.g. [(2,P), C, (2,P)] preserving C's children. “safe” at index 1 asks termination of children alone, at 2 allows any number of safe 1s inserted around them. Need safety of (2,P) in that move.

17R–18L “one fewer” — dropping final 3 and adding ten safe 1s changes counts (1,0,0)→(0,0,10). This proves safety of (2,P). Transferring to [C] uses safety of the original 3 even when C has index 5. Structural induction removes that hypothesis.

**18L.** “finitely many children” uses finite local tests and Lemma 40, validating Thm 36 by tree induction. “prescribed” — append parity β to Q. At h=a^ω β is even, hence idempotent. Strict updates involving original values still lift, equality keeps the exact β.

18L “over the profinite words” — β=even can retain updates specific to a^ω, so prescribed regular sets here use clopen extension. “When can we stop” returns to 12L's relaxed cover. For b=2 inspect round n=1 premises, containing round 0's by increase. b=0 gives no strict edge by depth.

18L–R “do not require” — λ content, µ tracks a, e={b}, F={1}, m=p, j=1. h=ε,z=a pass although λ(h)≠e. p(e)=1 enough. Lemma 42 needs sources projected to M and eventual success of all checks.

18R “unchanged” — h^ω preserves p(e)=1 by idempotence and supplies {1,p}. No induction through dependencies of the state check needed because Lemma 37 uses word Q_n. “eventually” — β=µ in Lemma 20 retains exactly (1,{1},p) and all other checked triples at once.

18R–19L Algorithm 1 “τₖ, λₖ” indexes 18L's two auxiliary choices along Lemma 42's increasing sequences. “first k steps” — e.g. j=2 includes complements of A∗ a A∗ among the Π₁ tests, joined with enumerated finite actions. Rejected insertions trigger another refinement, accepted stage builds q.

**19L.** “output refinement” — in 11R's aab test, q-comparable representatives all in L_aa, hence the whole ρ fits the source for F. (5) now applies. “already know T” changes scope to arbitrary V with table supplied. For (1) Q_b[K] directly supplies T. Lookup would reject {0,aba,bab} at 0.

19L “adding languages” — adding L_b excludes q(aab)≤q(aa) because aab has b. More tests only restrict comparisons. “return” Thm 1 still needs syntax. “factor ε” — aba marked 2,3 has no positions in between. Branchwise quantifier induction on A∗ postpones prenex movement until domain is nonempty.

19L–R “between marks” — ∀y(I(y)⇒false) succeeds on that empty gap, ∃y(I(y)∧true) fails. “collect” — true∨∃x a(x) retains an empty-tuple true disjunct on ε. (∃x a(x))∧(∃x b(x)) uses two renamed witnesses. Fixing their order and letters splits comparisons between components into constants.

19R “absent” — over an empty gap with independent P, ∃y P becomes P∧∃y true=false. ∀y P becomes P∨∀y false=true. DNF combines factor tests by ∩, then ∪ of products. “nonempty” permits merging true∨∃x a(x) into ∃x(true∨a(x)), invalid at ε, resolving 19L's delay.

19R Thm 1 “equivalent automaton” — at j=1 the contains-a separator for {ab} vs {b} has expression A∗ a A∗, hence ∃x a(x). Enumeration after existence halts. “three steps” extends the settled result to new bases. With parity as base ε and a no longer compare automatically. Also need reversal and enumeration.

**20L.** “Lat” — C=Σ₁ gives P₁=Σ₁ by Lemma 8. z=ε≤P₁h=a but h≰C z, explaining the extra test at i=2. Boolean parity already contains its complements, so reverse comparison forces forward agreement. For i≥3 the preceding Boolean class supplies both directions and marked concatenation yields Pol(Vᵢ).

20L–R “empty word” — parity algebra G separates ε from odds by evens. Idempotent h maps to even since 2r=r in Z₂. Agreement on all G tests means same parity here. Thm 46 targets separation and membership for G with optional finite lattice adjoined.

20R “syntactic” — parity fibers are members of G, inverses are powers, giving the stated equivalence. “when we check an insertion” works for actual idempotent h by (16). The test (22) on 16R explicitly dropped h²=h. Need to check how the search is now restricted to the identity class.

20R (25) “on words agreeing” — augment parity by finite {∅,contains a,A∗}. h=aa,z=bb both even, yet δ(h)⊄δ(z), so (25) excludes this pair. Thm 47 generalizes Thm 46 to any enumerable C with such a finite test on the identity class.

20R–21L “trivial morphism” suffices for C=G since equivalence fixed. Lemma 48 “common inverse” — α parity, σ mod 4, lengths 1 and 5 append 3→4,8. Both α-even, hence originally same parity. Reverse pair of morphisms fails kernel inclusion at length 2. Syntactic fibers in G therefore give membership.

21L “restrict the witnesses in (22)” makes 20R's actual-insertion observation operational. (26) can drop odd h=z=a on parity, yet every actual insertion survives. Converse needs only Lemma 37, e.g. h=a⁴ needn't be idempotent. “only whether” — g·g²=1 vs g·g≠1 despite both inputs nonidentity. Need more group information.

21L “need not carry” — Ex. 22 update at a^ω has image identity in every group, represented by ε despite Σ₂ isolating ε and barring its nontrivial update there. (27) still distinguishes empty via trivial σ. For parity, (28) means some even representative, exactly failure to separate from ε.

21L–R “intersecting” — individual σ equality suffices since every G separator has one such recognizing σ. Lemma 9 imposes all tests. “equality” — keep actual δ of aa as containing a, so bb cannot pass as its upper word by weakening. “independently” — reverse to h=bb,z=aa, both even and no-a≤has-a under (25).

21R “single value” — h=bb,z=aa fail z≤P₁h by contains-a. Switch z to ε. a product containing ε has no marks, so ε≤P₁bb by (19) and (25). Equality keeps d,d′ intact when weakening to the principal downset. Lemma 45 then gives both needed tests.

21R “transitions” — specialize to Ex. 22 with trivial G,C, so (26) permits h=a^ω,z=a. From unit take ε-labelled update v=(1,{1,g}), then letter a with α(a)=(g,{g}), reaching (g,{g,g²}). Accept weaker (g,{g²}) on label a. δ erased leaves 17R's termination lists. Need equality (27) for such labels.

**22L.** “extra values” — that path reads εa=a, so group image 1·σ(a)=σ(a). h^ω realizing v also maps to identity, so the occurrence at h^ωa has this same image. Weakening preserves it, and projection of finite generation accounts for limits. This proves (27) in both directions.

22L “replacing” — eventual genuine triples have even h,z under parity, so (26) preserves eventual success. Same covers give (5) and Prop. 24. Q_b and Cor. 43 again suffice directly. “trivial” G,C — B_r={a} cannot be separated from ε, ∅ can, recovering occurrence tests.

22L–R Ex. 50 “reversal alone” — left-to-right 022·001=011, (011)²=011, (001)²=000. 012≤022 and G agreement license ε≤C a^ω, Lemma 11 then multiplication and powers yield z≤P₁h, yet 011≰000. ↑011 witnesses the advertised separation.

22R “would force” — dropping C permits 011·000·011=000 at λ(h). No source of image 011 could have that target since ↑011 separates all representatives. “fine enough” quantifies fixed β per (6). Ex. 22 still bars exactness at every word, while (23) retains one word for all values.

22R “procedure alone” asks about arbitrary lattices beyond (25). “at most |M|” — F={1,p} gives U_{1}∪U_p=A∗ in the presence example. Number of retained languages and size of q's image are distinct. First references [1,2] correspond to approach and factorization.

**23L.** Remaining references [3–11] correspond to the forest bound, translations, profinite setup, hierarchy and previous results. 23R empty. End of paper.

## Audit and verdict on c

I traced the examples back to their inputs. The abstract tests use its own product description and ordinary finite actions. The introduction independently supplies positions, markers, quotients, stabilization and joint witnesses. Ex. 2 distinguishes separate witnesses, Ex. 22 distinguishes a finite word from its limit, and Ex. 50 tests the actual order of the added comparison. Each distinction matters later. I checked references and symbols against the rendered columns, including the returns of T in 3L and 6L, P and S in 6R and 8R, depth in 13R, the auxiliary comparisons in 18L–R, and the expansion and q in 22R. Each has a usable local cue. The two uses of T for the source table and the operand of ↑ are separated by explicit descriptions.

The apparent conflicts have written resolutions. The search drops idempotence only for occurrence, with Lemma 37 replacing the middle word where necessary. The group extension restricts that search because actual insertions already satisfy the extra comparison. The two choices of Uₑ are separated at (10), and Theorem 31 distinguishes starting data from supports supplied by the last round. I found no sentence requiring a later passage to supply its meaning or purpose. Remark 23 on 11L is self-contained and dispensable. It answers the generator-dependence question directly but no later construction needs to change alphabet, so deleting it would shorten the route without losing a proof step.

**Acceptable for the stated reader, c 13ad055d.** Complete fresh sequential reading, abstract through references, all examples, algorithm and proofs included. Finite covers plus the uniform bound yield exact word supports. Keeping relation values during reversal makes the search effective, and the logical translation finishes separation and membership. The conditional extension identifies the extra information required. No unresolved reading barrier. This verdict concerns exposition. I used the rendered column extraction with selected PNG checks and did not independently validate the cited literature or certify scientific correctness.

## Separate local recheck of latest

Compared c to main.tex ee308226382c5a5ae47ddef6600fbcc7b70bdcc2395670a44dcae7b3acbb5b62 and the new rendered columns. This is a local check only.

1L “enlarges a set” — the same {0}→{0,1} is checked, inserting 0 instead leaves {0} unchanged. The revision makes strictness explicit. The shift of “quantify over positions” to 1R keeps the sentence contiguous across the break. 13R “missing images” identifies g,g²,g³ at a^ω directly. No shifted break there.

19L “maximum depth b” and “all profinite words u ∈ K” supply local roles for the union. Algorithm 1 in 18R uses Qₙ less than a column earlier. The split in “restrict the quantifiers / to the positions” changes no scope. 19R–20L “witnesses h, z in (22)” recalls both roles at the change of base, so the parity example still tests independence. The continuation “At / higher levels” follows immediately.

22L “since limits add no finite pair” still connects the product argument to (27). The pointwise order in Ex. 50 now starts under its table on 22L, with “a finite quotienting lattice” across the break. Reference [3] moves from 23L to 22R. The rendered text is legible at each change.

**Local verdict on ee308226** — all five edits and the reflow pass. No new variable-distance or first-reading issue in the affected passages. This local comparison does not supply a fresh whole-paper verdict for ee308226.
