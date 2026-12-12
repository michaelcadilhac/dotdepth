# Knuth review of the seventh release

No layout blocker. I inspected all 26 distinct page images rendered
from both PDFs in `build/round7/release` (TeX `1dd6060a`). The stored
PNGs match on pages 1–6 and 8–18. The full edition ends its text on
page 22 and the logic edition on page 19. In both editions the last
page contains only references. The brief sets no page limit.

On page 19 the two cases of Proposition 44 sit together above the
proof. The proof crosses columns between sentences and ends directly
above the proof of Theorem 1. Both applications of the empty-word
test fit in the right column. One optional fix would be to join
“and” to \(A^*\) with a nonbreaking space at line 2699, where \(A^*\)
occupies a line by itself.

All numbered displays are intact. Examples 2, 15 and 22 each fit in
one column. Example 25 opens at the foot of the left column on page 11,
with the calculation at \(aab\) and the separator together on the right.
Algorithm 1 fits in one column on page 18. Theorem 49 and (27) stay
together on page 21. The table in Example 50 is legible on page 22.
Both builds report three underfull lines and no overfull boxes.
