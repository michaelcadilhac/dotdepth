# First-year reader report

I read all of clean-2/main.tex in order, lines 1–2749, including the extension and conclusion. There are no appendices. SHA-256 e9cebd12862a9b98583b780f64f9275bff78a64fb460d3aa9ef00157a5f1aa4e. I used define.orgtex for notation. This was a fresh reading with undergraduate TCS background. I assessed exposition, without checking external results or certifying the mathematics.

**Verdict — Not acceptable yet for the stated reader.** I understood the decision problem and the uniform output in lines 41–48. I could follow the main text through the proof. One part of the abstract requires knowledge of this particular proof.

## First barrier

**Lines 53–60, missing meaning.** I know how the tests compare two words. At “a least closed relation stable under insertion at idempotents” I cannot say what is inserted into what, or which comparison permits it. At “Its answers become exact under refinement” I cannot tell whether the answer describes each word or allows different words with the same observed image. This matters because the stronger reading fails in lines 1237–1252.

Can the abstract give the operation and the quantifiers instead of those labels? For instance, explain that one allows sequences whose images eventually stabilize in each finite monoid. If a word h satisfies hh = h and z passes every test of the preceding class passed by h, then hzh passes every new test passed by h. The finite procedure asks which sets of second-word images are possible for **one common first word** with a prescribed finite image. Lines 148–174, 215–223 and 293–330 made these distinctions clear to me later.

## Reading record and changes of goal

- **70–203, 259–330.** The last-letter example explains alternation. The aba/bab example shows why two singleton answers do not establish a common source. Lines 293–302 distinguish completeness for every word from correctness witnessed by one source, possibly in another state.
- **415–647, 652–906.** The coordinate account of limits and the compact separation proof supplied the topology I needed. Cuts and insertion prove soundness. For the converse, lines 674–687 allow extra finite sets. Lines 783–788 explain why a test covering a word bounds its full support, which gives the forest construction a concrete purpose.
- **911–1139, 1146–1320.** Weakening could defeat a depth count. Lines 976–1016 allow a larger set, and soundness forces equality for the full support at 1131–1135. Projecting before taking arbitrary products avoids a false lifting assumption at 1115–1117. The finite subcover at 1183–1211 then gives one set per state and the least separator image at 1278–1309.
- **1326–1669, 1674–1915.** Reversal must retain both the source image and its available set. The second relation must admit cuts (1391–1402). Lines 1729–1784 establish this for generated relations by leaving an intact copy of the idempotent word. The identities describe instructions before any evaluation.
- **1921–2257, 2285–2346.** Dropping source idempotence at 1338 is explicitly provisional. Lines 1955–1979 explain how to realize the enlarged value at a power for occurrence alone. Reversal can lengthen a list, but the safety argument at 2064–2102 handles that growth. Increasing families justify checking only the last round's premises (2194–2202). The cover transfers these answers to the output tests, and marked products yield the requested logic.
- **2349–2749.** The new base can require a forward comparison as well as reversal (2375–2396, 2679–2717). Restricting insertion witnesses to words agreeing with the empty word on group tests is justified at 2515–2518 and 2656–2662. The regular languages preserve group images, enough for the compact separation test at 2537–2556.

## Local clarifications, nonblocking

- **210–213.** “Since we can multiply witnesses” assumes compatibility of the comparison. A short pointer to the quotient argument in 451–478 and 549–552 would help here.
- **858–859.** “Give the block its idempotent product” could mean the whole block. Only the marked interval has guaranteed idempotent product. Call that product the block's color.
- **1343.** “A word h above z of image s” briefly sounds as if z has image s. Write “A word h of image s above z.”
- **2135–2137.** A paragraph break interrupts “In products this value is forced by multiplicativity.”
