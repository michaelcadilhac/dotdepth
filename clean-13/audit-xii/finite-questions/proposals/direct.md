# A direct proof of the finite replacement property

Fix \(k\) and the augmented morphism of Paperman XII. All trees are normalized and obey the multiplicity bounds of §4. We regard a map to \(M\) as a labelled tree, as in Definition 3.1. Throughout, \(q\preceq s\) means that a tree map into the tree of \(s\) preserves the given images and does not increase costs at any strictly higher level, as in Definition 8.2. At a positive level the root may map to another vertex of that level.

**Claim.** Finitely many generated labelled trees rooted at zero suffice to replace every generated labelled tree rooted at zero.

The proof will give one replacement at a positive level by putting in a single bidirected block the choices needed at equivalent representatives. A subtree that already has a replacement above a strict successor can instead be attached below that block.

### Local statement

A condition at a profinite word \(x\) prescribes agreement with \(x\) on finitely many initial coordinates of §2. At each level \(1\le i\le k\), for every profinite \(u\), there are a condition at \(u\) and **one** \(s\) rooted at \(i\), generated above \(u\), such that
\[
  q\preceq s
  \quad\text{whenever }q\text{ is rooted at }i\text{ and generated above some }v
  \text{ meeting the condition}.
\]

Descend on \(i\). First suppose the local statement holds at all higher levels. Consider the trees with root at \(i\) and all other vertices strictly higher, as in \(\tau_a\) in §6.3. We allow \(i=0\) in this step.

For each \(x\), there are finitely many of these labelled trees generated **at \(x\)** which suffice under \(\preceq\) for all such trees generated at words meeting a single condition at \(x\). Indeed, for each \(j>i\) take the local replacement \(s_j\) above \(x\). Require enough coordinates for all these choices to apply. In a tree generated at such a word, if any immediate \(j\)-subtree has more vertices than \(s_j\), delete all immediate \(j\)-subtrees, recording \(j\).

There are finitely many possible remainders, by the size and multiplicity bounds. Matching sufficiently many more coordinates ensures that every remainder generated at the given word is generated at \(x\). Otherwise words agreeing with \(x\) on successively more coordinates would generate one fixed excluded remainder along a subsequence, contradicting closedness. For each recorded \(j\), attach one \(s_j\) at the vacated level. By detachment and the local statement the deleted \(j\)-subtrees all map into it. At the root the largest size at that level drops strictly. All retained levels keep their costs. This gives the asserted finite list. At \(i=k\) we simply have singletons.

### From higher parts to entire trees

Suppose the local statement fails at \(i>0\). Take a failure \(u\) maximal for \(\le_i\). To obtain one, start at a failure and consider the languages \(G\in\mathcal W_i\) in turn. Replace the current word \(w\) by a failing \(v\in\overline G\) with \(w\le_i v\) whenever possible. A subsequential limit lies above every term and still fails. Otherwise its replacement and condition would work at every sufficiently late term of the convergent subsequence. Every failing successor of the limit agrees with it on all the languages considered, by the choice at each turn.

For each \(x\ge_i u\) choose one condition at \(x\).

* If \(x\equiv_i u\), use the condition and finite list for higher parts just proved at \(x\).
* Otherwise use the local statement at \(x\), available by maximality. This gives one replacement for whole trees generated above words satisfying the condition.

**Finite selection.** Finitely many of the chosen conditions suffice for every \(y\ge_i v\) as soon as \(v\) agrees with \(u\) on sufficiently many coordinates. Indeed, otherwise choose \(v_n\) agreeing with \(u\) through coordinate \(n\) and \(y_n\ge_i v_n\) missing every chosen condition of length at most \(n\). There are only finitely many distinct such conditions. A subsequential limit \(y\) lies above \(u\), so its own condition is eventually met along the subsequence, a contradiction.

Retain one centre and its chosen trees for each selected condition. Start with a singleton root of level \(i\) at \(u\). Attach the selected whole trees to it by ordinary \(i\)-edges, once per distinct labelled tree. Each is generated above \(u\) and each tree \(S\) contributes at most \(|K_S|\) distinct assignments. Join the selected higher parts to the same vertex by bidirected \(i\)-edges at their roots. Attachment and block assembly give a single tree generated at \(u\).

Take \(q\) generated above such a \(v\). Choose representatives for its root block by assembly, using a generating word \(z\ge_i v\) for a singleton. There are two cases.

* If one representative meets a selected condition for whole trees, \(q\) maps into the corresponding attached tree. Indeed it is generated above that representative by equivalence in the block.
* Otherwise each representative meets a selected condition for higher parts. By detachment each higher part is generated at its own representative. Map it into one of the corresponding joined parts. The map sends root to root since the two parts each have just one level-\(i\) vertex. Detach the outgoing ordinary \(i\)-branches and apply the same argument to each, choosing their representatives afresh. Transitivity keeps them above \(v\).

The maps combine since every joined root reaches every level-\(i\) vertex and only strictly higher costs count at those roots. This contradicts the choice of \(u\).

### The result at zero

Every normalized tree rooted at zero has all other vertices strictly higher. The finite-list assertion therefore applies to the entire tree at \(i=0\). Finitely many conditions suffice for all profinite words, by the same finite selection argument with no order restriction. The union of the corresponding lists proves the claim.

There is a paired version. For any relation on profinite roots closed under limits, choose the two local lists for each pair of related roots. Finitely many of the resulting pairs of conditions suffice, by simultaneous subsequence extraction. Take the union of the corresponding Cartesian products of lists. This is a finite family of pairs generated at related roots, receiving every such pair componentwise under \(\preceq\). In particular this works for \(\le_1\) and for \(\equiv_{\mathcal V}\).

All conditions, representatives and finite selections in this argument are used solely to prove existence. No part of the decision procedure tests whether a given labelled tree is generated at a specified profinite word.

