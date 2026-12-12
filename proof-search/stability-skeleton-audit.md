# Review of the stability skeleton

The object reviewed here is the [mathematical skeleton](stability-skeleton.md), not a typeset article. The final reviewed SHA-256 is
`351e3a7a4975f27f713d1bb377799312416f7d69862d75ecf87bcb16c54b04d4`.

## Findings

Two independent GPT-6.3 Astra reviewers at Ultra found no outstanding mathematical objection to the revised skeleton in their respective scopes. A fresh student reader at Extra High reconstructed the two characterizations and the reason for the common bound, then checked the revisions to the passages that had caused difficulties. The second student check was a local follow-up.

| Scope | Check | Outcome |
| --- | --- | --- |
| §§1–6 and the direct construction | Finite completeness, uniform bound, convergence through products, parameter theorem, strict generator test | Passed. Only the source image under $\mu$ must be preserved by a successful test. |
| §§5–8 | Rewriting, arbitrary observations, recursive termination, forward comparison, group extension and preservation of results | Passed. The finite forest has a different size bound. No efficiency gain was established. |
| Student reading | Meaning of the two objects, first use of strengthened machinery, feasibility of obtaining the initial supports | The revised skeleton supplied the missing distinctions. Carry both source arguments below into the full text. |

The initial reading concerned `dad472039cb3ffc303a0578dd4f466ddd9c9881f056e1861d13ec2b26d34d031`. The revision added the scattered-subword example, strengthened the parity distinction, specified quotient closure and downset products, brought the comparison forward, and clarified why the seed description is semantic. It also added a direct construction using finite tests. Both mathematical reviewers checked this addition and re-read the revised file.

## Points that must survive writing

1. On a fixed quotient, a family of supports can lose information if replaced by its union. The triangle implies the family rule on subsets. The proof never needs the converse.
2. Under refinement the finite generator premises decrease **after projection**. For a tuple persisting at all stages, take representatives of the idempotent states and of the prescribed middle. A convergent subsequence has an idempotent first word, since all finite observations eventually occur. Every lower test eventually occurs too. Fixed-round convergence places the whole old value at this word. In the extension the first word and the middle therefore agree with the unit on the group languages.
3. A successful test with a nonidempotent word $h$ supplies the entire enlargement at $h^\omega$. This has the prescribed input image because $p(e)$ is idempotent. Products concatenate the sources of these enlarged supports. No claim is made about the auxiliary state of $h^\omega$.
4. For each output state choose one representative $u$ and a forest language $L$ covering it. The test order ensures that $L$ also contains every representative above $u$ in that order. Its whole image is bounded by one certified support over $\mu(u)$. This explains why the algorithm may discard the auxiliary refinement.
5. The full answer table need not be computed before the direct construction. The check uses the true preceding relation through the comparison procedure. This still requires the recursive argument. It is not a reduction to lower-level separation alone.

## A further check on the distinction between least objects

For the trivial lattice and $\lambda=\mu$, the opening example also demonstrates strict inclusion $P^\mu(s)\subsetneq 2^{S^\mu_s}$. Here is an elementary argument independent of the forest proof.

For a finite word $w$, let $C(w)$ be the images of words containing $w$ as a scattered subword. At $s$ take all subsets of $C(w)$ for some $w$ of image $s$. These families contain the seeds and are multiplicative. If $s^2=s$ and $F^2=F\subseteq C(w)$, the word $ww$ still has image $s$. It witnesses $F$ by multiplying the two choices, and $F\{m\}F$ by inserting a representative of $m$ between them. Thus the families are stable. Conversely the least family contains $M$ at the unit by combining all the insertions there. Products then give
\[
 C(a_1\cdots a_k)=M\{\mu(a_1)\}M\cdots M\{\mu(a_k)\}M.
\]
For the joint syntactic morphism of the two singletons $\{aba\}$ and $\{bab\}$, each target belongs to the least stable set at the dead image by the witnesses $aa$ and $bb$. No word with that image is a common scattered subword. Thus the two-element support fails in the least finite family. This calculation was obtained after the skeleton review. It does not change the reviewed skeleton.
