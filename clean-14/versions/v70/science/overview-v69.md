# Scientific recheck of the v69 overview

I compared the complete [v69 source](../versions/v69/paper.tex) with [v68](../versions/v68/paper.tex), following the [v68 check](algorithms-v68.md). I inspected the [PDF](../versions/v69/paper.pdf) on pp. 1, 3–6, 9, 11–12, 14, 19–20, 24–25, 27–28 and 33. The overview occupies about 2.4 pages. The proofs stand. One qualification is needed in §2.2.

| Frozen file | SHA-256 |
| --- | --- |
| Source | `31019d30e4201b3438a9478502ceb6b7c8972325a413fc003859f2af5d63150b` |
| PDF | `227c5969cca3d7ec626c5d5d9879ee2cd6f5b1bf3ff351c1f543a1c1173d419d` |

## Scope of a shortcut

On [p. 6](../versions/v69/paper.tex#L477-L495) distinguish the entries \(B=R(h)\) possible at the idempotent root from the subset \(F\) allowed for the two outer copies. Splitting \(y=xadb\) excludes a shortcut **in \(F\)** within the pair. For example, at \(h=\varepsilon\) over the trivial base take a leaf, \(F=\{1\}\) and the image \(d\ne1\) of a letter. Splitting \(1p=d\) gives \(1p=1\) and \(dq=d\). The entry \(d\) is a shortcut in \(B\).

For steps from different original equations a shortcut in \(F\) extends to one in \(B\), since \(F\subseteq B\) and \(B^2\subseteq B\). Thus [Lemma 7.2](../versions/v69/paper.tex#L2268-L2329) gives distinct targets and the bound \(|K_S|\). [Proposition 7.3](../versions/v69/paper.tex#L2338-L2346) uses the entries possible at one root. The stronger exclusion throughout a class enters only in proving goodness.

## Products and finite quotients

[Simon’s theorem](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=28) is used correctly. I recommend identifying the products on p. 6 as products of generating pairs, each labelled by a finite image of the root together with the old tuple. [Lemma 7.9](../versions/v69/paper.tex#L2696-L2756) includes limits at every height. Binary cuts split the equations. At larger nodes the common idempotent label ensures that the roots, their nonempty products, limits and idempotent powers share one finer image.

All [three applications of Lemma 7.4](../versions/v69/paper.tex#L2398-L2449) agree with the proof. Taking \(Z=\{u\}\) gives \(R(w)\subseteq R(u)\), so excluding shortcuts at \(u\) excludes them in its whole \(\alpha\)-class. The inclusion \(D_r(w)\subseteq D_r(u)\) transfers a solution back to \(u\). With \(\gamma=\alpha\), the idempotents supply a common \(h\) for merging. A separate refinement for the factor roots \(L\), including limits, gives [one \(v\in L\) per piece](../versions/v69/paper.tex#L2628-L2669). Neither witness must belong to its finer class. The quotients are existential.

## Other changes

The [quotation](../versions/v69/paper.tex#L262-L267) matches [Place, §VIII](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=12). For the [unary example](../versions/v69/paper.tex#L345-L351), eventual periodicity gives \(u^2=u\) and \(v=ua=au\), hence \(uvu=v\). Both limits belong to the closures of exactly the cofinite base languages. Lemmas 6.4 and 4.1 give inseparability by \(\mathcal V_1\), which still contains each singleton.

[The weaker comparisons](../versions/v69/paper.tex#L422-L475) retain the premise and recover exactly the output tuples over all roots. The reversed edge for \(k>1\), the order of the two languages for \(k=1\), preservation of successor powers and all choices in substitution agree with §§5–6. [Lemma 6.5](../versions/v69/paper.tex#L1854-L1938) may change the root and use \(emf\) as middle. [Remark 4.5](../versions/v69/paper.tex#L988-L1038) retains both directions, the common root, empty cases and one edge per forbidden language. The two covering languages miss \(Y_2\) and \(Y_1\), respectively.
