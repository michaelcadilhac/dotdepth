# Structured note v9 · focused scientific recheck

I compared the [v9 source](../versions/v9/structured.tex) with [frozen v8](../versions/v8/structured.tex) and checked the three changes on [PDF pages 5, 8 and 9](../versions/v9/structured.pdf). The [v8 clarification](scientist-v8.md) is resolved. The changes preserve the claims and their dependencies.

| Frozen file | SHA-256 |
| --- | --- |
| structured.tex | 1bfceb0265564598096a68b742fec7f1dffdd93fa8f6fd93fae3156854bfd937 |
| structured.pdf | 7a0f3dfe3e597811f9fc8a9981e29d738af77ab054f3fa5864817f90131fc416 |

- **Page 5, [Lemma 3.5](../versions/v9/structured.tex#L440-L465).** The enlarged moves exclude an infinite sequence. The finite branching assertion now applies explicitly to the actual recursion, justifying termination and induction on the calls in Proposition 3.6.
- **Page 8, [§4.3](../versions/v9/structured.tex#L747-L754).** Fixing the new edge's level $k$ and subtree $S$ keeps $K=K_S$ fixed. The induction still ranges over all $T,n,u$, allowing increases on old edges and on the new edge.
- **Page 9, [conclusion of Proposition 4.4](../versions/v9/structured.tex#L913-L927).** The prescribed root $u$ is the one used to choose $\alpha$. By [(2)](../versions/v9/structured.tex#L756-L781), shortcut exclusions hold throughout its class and the joint tuple returns to $u$. Attainment follows with $n=1$.

No issue remains within this recheck. The five labelled sketches, full independent proof audit and external verification remain pending.
