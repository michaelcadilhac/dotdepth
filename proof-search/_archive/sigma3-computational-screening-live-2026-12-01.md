# Σ₃ computational screening

Status at 13:32 CET, 1 December 2026. Paths are relative to the inner `dotdepth` repository.

## Checked results

- **M1250**. The independent [base and first-expansion report](research-cache/lower-profile-parser1250/base-verification.json) certifies 48,846 Σ₂ pairs and binds the 39,145-element first expansion with 9,308 graph pairs. This required no multiplication table for the first expansion. The separate separator upper is owned by root.
- **M411**. The cap-4 counter increments on the `b` self-loop at old state 2. The [stopping and reference report](research-cache/211-capped-counter/cap4-411/ordinary-repair-verification.json) certifies the transition from 1,539 ratings and 1,411 pairs to 1,731 ratings and 1,443 pairs. The next update has the same downset with 490 maximal ratings. All 32 inherited projected gaps repair. Both `(333,365)` and `(333,409)` occur in the second graph and project to distinct old pairs, `(195,135)` and `(195,188)`. The [42-node premise](research-cache/211-capped-counter/cap4-411/ordinary-positive-333-365.json) checks a direct update for `(333,365)` at first-expansion ID 1358, with outside factors 333 and 239 and middle 147. The joint upper checks 3,270 tests with zero escapes.
- **M435, M571, M1027, M1051**. The exact base reports and lift checks are under `research-cache/299-high-rank-ratings/{mask0-435,mask2-571,mask1-1027,mask3-1051}/`. Their first expansion sizes are 4,771, 7,331, 24,843 and 24,891. Each first graph projects to 699 of the 731 old M211 pairs. In each case a letter substitution produces 1,947 paired states and exactly 472 nonidempotent lifts of old full idempotents, all over the absorbing zero 23. The M299 pair-transfer argument applies to the nonzero-root gaps and repairs all 32 projections by round two. These checks cover the inherited projected pairs.
- **M628**. The independent [reference upper](sigma3-628-upper-verification.json) passed and equals the [certified stopping graph](sigma3-628-stop-verification.json) with 2,104 entries. It checked 30,558,784 nontrivial U-products, 30,376 PBPol majorants and 991 nested rules.
- **M684**. The independent [reference upper](sigma3-684-upper-verification.json) passed and equals the [certified stopping graph](sigma3-684-stop-verification.json) with 2,016 entries. It checked 22,953,681 nontrivial U-products, 18,290 PBPol majorants and 861 nested rules.

## Job history

| Input | Sessions | Work and evidence |
| --- | ---: | --- |
| M628, M684 | 59858, 22637 | Reference upper checks finished and passed. Logs `research-cache/fast-sigma3-targets/{628,684}-reference-upper-verification.log`. |
| M1051 / mask3 | 64124, 50709, 91042 | Extended base oracle hit 360 seconds. Independent positive and upper checks on the returned family passed, proving exactness at 129,759 projected pairs and 16,718 maximal ratings. The inherited lift check passed. |

Session 99716 disappeared after saving three of four inputs. Mask3's separate 180-second recovery returned an incomplete positive family. Its upper check rejected the candidate at root 124 and content 95. The verified 360-second result is saved separately. The M628 and M684 reference checks used the saved complete-positive pickles and the original checker. An optional grouped C++ product-domination check matched the original product counts for M157 and M394 and rejected both a malformed M157 U-family and a separate invalid nontrivial U-product. There are no active screening subprocesses in this inventory. [Product-checker validation log](research-cache/fast-sigma3-validation/grouped-product-checker-validation.log)
