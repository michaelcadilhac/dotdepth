# Finite check of the binary sandwich claim

The check completed for each alternating-word cutoff $L=3,4,5,6,7$ from [the binary block construction](direct-blocks-binary.md). It found zero failures among the 1,790 cases $(L,H,U,C)$ with $1\notin U$, $U\notin\{\{x\},\{y\}\}$, and $UCU=U$. Every such case satisfied $UBU\subseteq U$. The computations cover the five specified cutoffs.

For each cutoff and each $H=\langle G\rangle$, start from $U=H$ and repeatedly append $EH$ until no new $U$ appears. Both $E$ and $C$ range over the 11 distinct nonempty subsets of $\{1,x,y\}$, $\{x,xyx\}$, or $\{y,yxy\}$. This includes every expression $HE_1H\cdots E_kH$, including $k=0$. Every one of the 1,271 reachable sets that meet the identity and singleton exclusions was tested against every seam $C$.

| Cutoff $L$ | Generators $G$ | Reachable $U$ | Eligible $U$ | $U$ with a matching $C$ | Matching $(U,C)$ |
| ---: | :--- | ---: | ---: | ---: | ---: |
| 3 | $\varnothing$ | 72 | 57 | 18 | 160 |
| 3 | $\{x\}$ or $\{y\}$, each | 24 | 20 | 10 | 84 |
| 3 | $\{x,y\}$ | 7 | 6 | 4 | 30 |
| 4 | $\varnothing$ | 112 | 94 | 18 | 160 |
| 4 | $\{x\}$ or $\{y\}$, each | 38 | 33 | 10 | 84 |
| 4 | $\{x,y\}$ | 9 | 8 | 4 | 30 |
| 5 | $\varnothing$ | 160 | 139 | 18 | 160 |
| 5 | $\{x\}$ or $\{y\}$, each | 50 | 45 | 10 | 84 |
| 5 | $\{x,y\}$ | 11 | 10 | 4 | 30 |
| 6 | $\varnothing$ | 218 | 194 | 18 | 160 |
| 6 | $\{x\}$ or $\{y\}$, each | 69 | 63 | 10 | 84 |
| 6 | $\{x,y\}$ | 13 | 12 | 4 | 30 |
| 7 | $\varnothing$ | 284 | 257 | 18 | 160 |
| 7 | $\{x\}$ or $\{y\}$, each | 85 | 79 | 10 | 84 |
| 7 | $\{x,y\}$ | 15 | 14 | 4 | 30 |

Run `python3 proof-search/check_direct_binary.py` from the repository root. The [checker](check_direct_binary.py) computes multiplication from lengths and seam letters. It independently merges runs in the concatenated words to check both parenthesizations of every triple and all pairs of alternating representatives through length $L+4$. A second enumeration using raw-word run merging for each product reproduced the reachable counts, matching seam counts, and absence of failures. All runs completed.
