# James reading of draft A

I read the complete manuscript with source digest
`e82620cfc8cf3e6e6d1809028c33741cc4d981fae2ab3067bc642cfd3e0466f6`,
then inspected the 29 rendered pages in order, including the bibliography.
Locations below refer to that source and rendering. I used the local
article for voice and the project brief, Charles's notes and the writer
brief for the intended audience. This is a reading of the argument.

## Where the question becomes natural

On p. 3, lines 83–96, every tuple witnessing the existential sentence
in \(a\) still works in \(ab\). The last-position formula then gives
the reader a reason to ask how many blocks suffice. Lines 114–121 set
Place's three blocks beside the new input \(j\). As in the original
article, a change in what a formula can express earns the general
question. I would keep this opening.

On pp. 4–5 the unary example explains the need for limits. The two
independent replacements in \(uzu\) explain the need for a set of
images. Example 2 shows exactly what goes wrong if one combines the
witnesses \(aa\) and \(bb\) just because both have image \(0\).
Example 28 on p. 22 closes the argument by calculating
\(\{0,aba\}\) and \(\{0,bab\}\) and taking their subsets separately.

## First loss of the thread

**Page 6, lines 368–372.** Definition 4 has just specified a *single*
middle value. The overview now invokes “one insertion with several
possible middle values.” I could no longer tell whether the proof
required a stronger rule or an extra round. Lemma 15 on p. 13 proves
that the given rules already suffice. A small replacement would locate
the idea where the reader first needs it.

> When arbitrarily many factors have the same idempotent image, one
> round will account for all the factors between two short products.
> At the same idempotent word we can multiply the sets obtained by
> separate insertions, allowing several middle values in that round
> (Lemma 15).

This is an issue with the description of the rule. The proof multiplies
the individual enlargements and takes a sufficiently high power, all at
the same word.

## Other local repairs

* **Page 1, lines 61–67.** “Insert a word \(z\) between copies of
  \(h\)” describes how to get an upper word while leaving implicit
  which set grows where. The main result concerns the greatest set at
  a fixed first word. I suggest “At a word \(h\) with \(h^2=h\) we can
  also enlarge a set \(F\) with \(F^2=F\) by inserting the image of
  \(z\) between factors from \(F\), provided \(h\) lies above \(z\) at
  the preceding level.”
* **Page 13, lines 941–959.** After Definition 13 has made soundness
  central, Theorem 16 allows \(G\) to contain extra values. Explain why
  before the proof of Lemma 17. “A clopen enlargement of \(Q\) may
  admit extra values. This is why we first ask for a set containing the
  full support. Soundness will give equality once we return to \(Q\).”
  The finite intersection at lines 1176–1182 then has a clear purpose.
* **Page 24, lines 1902–1904.** Lemma 31 isolates the exceptional
  forward comparison, but the reader learns its significance three
  pages later. Add “At level two, dropping \(h\leq_{\mathcal C}z\)
  can authorize an insertion contradicted by a separator in
  \(\mathcal C\) (Example 35).” The complete example can stay at the end.
* **Page 27, lines 2101–2105.** “The reserved coordinate changes no
  list of rounds” can suggest that the numbers of rounds are unchanged
  even if the value monoid grows. The bound in (13)–(14) depends on
  that size. Lemma 27 allows any finite number of copies. I suggest
  “Recording \(\delta\) adds no new kind of recursive call. At level
  \(i>1\) we still add only rounds of index \(i-1\) to the second
  argument, each with the prefix as its second argument.”
* **Pages 27–28, lines 2162–2167.** The first sentence of Example 35
  breaks immediately after “from,” separating the two preimages.
  Keep the heading and first sentence together in the final layout.

## What carries through the proofs

The change from images to relations has a specific occasion on p. 11.
Both \(a^4\) and \(a^\omega\) have image \(1\) above \(a\), but only
the latter carries \(\{1,g^2\}\) after one round. The next reversal
explains why the value at the lower word can itself be a pair.
The two inclusions in (8) each have a use in (16). Example 26 then
shows why lowering the new index alone cannot establish termination.
I would keep these transitions, along with the short proof of Theorem 5
after Lemma 21. It returns to the original morphism before adding a
coordinate in full generality.

The proof of the logical correspondence explains the nonempty-word
convention, and the enumeration on p. 24 supplies the promised sentence.
In the extension the order-three group shows why a bit recording
agreement with the empty word would be insufficient. The distinction
between group images of representatives and the reserved coordinate of
the actual value is explicit on p. 26. I found no missing mathematical
step behind the narrative issues above.

## Second reading of draft C

I read the complete revised source
`0f1afe27157a9d13cbc53c5a3131c1770eff1dc10632449d76b10c8e94679d7d`
and inspected all 29 rendered pages in order. **The earlier narrative
issues are resolved.** The abstract now tells me which set grows at
the fixed word \(h\) (lines 72–82). On p. 6, lines 375–388 explain
why products of separate insertions allow several middle values in
one round. That explanation prepares both the interval argument on
pp. 15–16 and the choice \(J=F\{m\}F\) on pp. 20–21.

The question following Theorem 16 on p. 13 explains why a clopen
enlargement may require a bound containing extra values. Soundness
gives equality upon returning to \(Q\) on p. 16. Example 28 now
concludes with precisely the pair ruled out in Example 2. The warning
after Lemma 31 on p. 25 anticipates the forward comparison, and
Example 35 now fits on p. 28. The proof of Theorem 34 on p. 27
correctly invokes the permitted kinds of recursive calls, allowing
the number of rounds to depend on the enlarged monoid.

I have no further request for a change to the argument. An optional
layout improvement would keep “Simultaneous insertion gives” with
the formula for \(\{1\}[\{a,b\}]\) in Example 28. The present page
break falls between the subject on p. 22 and the verb on p. 23.

## Revised passages in draft D

I checked the changes in `26a52dd8` in context, including their
rendering. The overview now explains what the finite morphism has to
preserve if a support is missing and how the finite cover leads to a
contradiction. The reversal asks for the image and set together at the
upper word. I requested two clarifications. In the abstract specify
that the given image is idempotent. On p. 6, lines 411–421, invoke (5)
to justify multiplying bounds and use \(F\cup FD(h)F\) to include the
adjacent blocks of p. 16. The proof already handles both cases.
Example 28 now fits on p. 23.

## Local check of draft E

I checked only the abstract and §1.3 of `6ee0589a` and their rendering on
pp. 1, 6 and 7. Both requests are resolved. The abstract now specifies
the idempotent image, the operations in one round and the direction of
the lower-level question. Lines 419–427 explain the use of (5) and the
term for adjacent blocks before invoking simultaneous insertion.
The contradiction and the transition to computing pairs read clearly
across the page break. No further change requested in these passages.

## Local check of draft F

I checked the three changes in `7601ad51` and their rendering on
pp. 13, 20 and 28. Definition 14 now gives the generators \(B\)
directly. In Proposition 22, lines 1533–1535, I suggest “all pairs
supplied by insertion in this round” in place of “the new insertion
pairs of this round.” The compactness argument on p. 13 applies to
all pairs supplied by insertion, including any already in \(Q\).
On p. 28, \(t\in K\) clearly distinguishes the collected set from
the set coordinate of \(t\). No layout issue in these passages.

## Local check of draft G

In draft G (`a750cef1`), Definition 14 and the proof of Proposition 22 on rendered pages 13 and 20 now both include all pairs supplied by insertion, even those already in \(Q\), resolving the ambiguity in the compactness argument.

## Local check of draft H

In draft H (`c2dab8b1`), the two reminders on rendered pages 15–17 make clear that Theorem 16 starts with the closed stable submonoid \(Q\), proves the bound in any clopen stable submonoid \(R\) containing it, and returns to \(Q\) for the conclusion.

## Local check of draft I

The three revisions in draft I (`9d1205df`) clearly identify \(S\) as the relation whose supports \(F\) bounds on page 15 and distinguish the comparison \(h\leq_{\mathcal C}z\) in the base on page 27 from \(z\leq_{\mathcal P_{i-1}}h\) at the preceding level on page 28.

## Local check of draft J

I checked the three changes in `69ed402a` against rendered pages 7, 22 and 28. The fibers of \(\mu\) give a concrete covering problem. The reversal now makes clear why a subset of the full support suffices in one direction and why we can take the full support in the other. In Theorem 34 I could identify the round whose prefix gives \(Q\). No further change requested.
