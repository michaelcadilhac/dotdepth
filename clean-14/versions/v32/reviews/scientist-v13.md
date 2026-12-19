# Structured note v13 · focused scientific recheck

I compared [v11](../versions/v11/structured.tex), [v12](../versions/v12/structured.tex) and [v13](../versions/v13/structured.tex) against the [v11 review](scientist-v11.md). The [v12 PDF](../versions/v12/structured.pdf) changed only on page 8 and the [v13 PDF](../versions/v13/structured.pdf) only on pages 2 and 6 relative to v12. I compared page renderings and inspected all three affected pages.

| Frozen file | SHA-256 |
| --- | --- |
| v12 structured.tex | 37db313a31681a62c82568b13545579adb455e00f33cb89a7fd58c3eda8dc469 |
| v12 structured.pdf | d843b91592b12c0c942b2248761a1041e8a24f770f89e44d78d68860b3ef9921 |
| v13 structured.tex | 3c52e570278dbf4e4d54ca83b30e8c9940a9b16cd468c8855cd225d55cafac88 |
| v13 structured.pdf | 1d741caa9e27253268e4ad034e19ed599adbc8e5d9809fcf76cec68ee19f1ed7 |

- **v12, page 8.** Three nonbreaking spaces keep “for all $i$” with the [last equation of Lemma 4.6](../versions/v12/structured.tex#L849-L852). The joint solution and the use of products in Lemma 4.7 are unchanged.
- **v13, page 2.** The [preview](../versions/v13/structured.tex#L165-L170) now specifies which merges will be used. The tuple operation in Definition 1.5 remains general. [Definition 2.1](../versions/v13/structured.tex#L217-L227) requires an actual middle above $h$, and [Lemma 2.5](../versions/v13/structured.tex#L329-L342) uses the same premise at another root $v$ to obtain the output at $vh$.
- **v13, page 6.** [Lemma 3.7](../versions/v13/structured.tex#L538-L559) applies (2) separately with $x=y=\varepsilon$ to the two neighborhood witnesses. Their agreement on the base gives supporting roots $v,z$ with equal $(\omega+1)$-powers under $\pi$, exactly as needed for $\pi(q)=\pi(h)$. The [substitution proof](../versions/v13/structured.tex#L622-L638) still uses one witness in all contexts.

**Verdict.** Both revisions preserve the claims and their dependencies. No issue remains in this local check. The scope and deferred checks of the v11 review are unchanged.
