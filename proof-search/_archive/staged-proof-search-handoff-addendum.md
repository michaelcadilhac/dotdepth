# A failed splice even when both loop equations hold

I tried to remove the last shared premise from the [two-loop reduction](sigma4-scalar-interface-compression.md#discarding-a-shared-comparison). For k≥3 take independent pivots B,Z,A of action e with respective Σₖ upper j, Σₖ₋₁ lower r and Σₖ upper i. Assume e,i,j idempotent and i e i=i, j e j=j. Use the product B Z A, filling unused ports by reflexivity. Its two upper actions e i and j e are idempotent. Its lower action is **e r e**. After release and exterior multiplication by the certified i and j arms the target is

    i (e i) (e r e) (j e) j = i e r e j.

The first failed step was to replace this product by i r j. The loop equations remove only the two exterior pads.

A concrete check uses the [four payload classes and their comparison witnesses](sigma4-scalar-interface-compression.md#four-payload-classes). Write each payload as a complete token with fresh start and end markers. Observe nonempty complete streams over these four classes avoiding adjacent A G. Also observe, on complete streams, first label I, last label J and occurrence of G. In the joint syntactic monoid let e,i,j,r be the respective A,I,J,G token actions. Accepted contexts of a whole token split at token boundaries. Doubling any one label, or replacing I by I A I or J by J A J, preserves every observation in every context. Thus both loop equations hold. I G J passes the avoidance test and I A G A J fails it. The linked payload witnesses even give a genuine common pivot after adjoining the markers.

This excludes that particular independent splice. It leaves open whether another construction works from the three independent premises alone. Reuse the splice only after checking the final scalar equality, or supply the mixed lower action across the boundary as in the linked reduction.
