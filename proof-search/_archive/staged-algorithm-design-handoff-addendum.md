# A failed shortcut for universal address choices

**Proposed rule.** Play one depth-hn trie game on h consecutive tagged copies of the length-n tape. Max chooses the digits of track 1 on the first copy, track 2 on the second, and so on. Apply the [finite game lemma](sigma4-staged-regular-pullback.md#a-finite-game-on-the-tape) to this serial record.

**First failed implication.** A [synchronous leaf test](sigma4-automatic-address-credits.md#addresses-verification-and-soundness) need not be regular on the serial play. Even on a unary tape two tracks can emit exactly when their digit strings agree. After the first copy a finite checker would have to distinguish all 2ⁿ binary choices. If two choices reach the same state, appending the second copy spelling the first choice gives opposite required verdicts. Both plays use identical copies of the tape. Guessing the first track in advance would also change who controls the universal move.

**Revisit only if** the leaf tests admit a finite summary passed between successive copies, or a separate construction justifies access to the earlier choices without changing the move order. The [track induction](sigma4-staged-pullback-independent-audit.md#reset-segments-and-track-induction) retains them synchronously. The failure concerns this serial encoding alone.
