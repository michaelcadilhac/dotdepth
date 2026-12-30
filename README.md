# The Alternation Hierarchy of First-Order Logic on Words is Decidable

**Corentin Barloy, Michaël Cadilhac, Charles Paperman and Howard Straubing**

| Current documents | Latest build | Sources and reviewed PDF |
| --- | --- | --- |
| Full paper · `clean-15` | [Download PDF](https://github.com/michaelcadilhac/dotdepth/raw/refs/heads/pdfs/paper.pdf) | [LaTeX](clean-15/) · [PDF](clean-15/paper.pdf) |
| Working expert note · Paperman XII | [Download PDF](https://github.com/michaelcadilhac/dotdepth/raw/refs/heads/pdfs/paperman-xii.pdf) | [LaTeX](clean-13/paperman-xii.tex) · [PDF](clean-13/paperman-xii.pdf) |

Given a finite automaton and an integer $k \ge 1$, we decide whether its
language is definable by a $\Sigma_k[<]$ sentence, and whether it is
definable by a Boolean combination of such sentences. We also decide
separation and covering. Our [general theorem](clean-15/introduction.tex#L125-L130)
applies in particular to the Straubing–Thérien, dot-depth and group-based
concatenation hierarchies.

## History

**4 December 2026, 10:59:35 UTC** · [`10aa077`][first] is the first commit
in this repository with a correct proof for all $\Sigma_k[<]$ levels.
It contains the [12-page proof][proof], its
[finite algorithm][algorithm] and an [internal proof check][check].
The PDF is dated 3 December, 14:38:36 UTC. GitHub [recorded the push][push]
on 4 December at 11:08:47 UTC.
The extension to Boolean combinations came later.

| Date | Milestone |
| --- | --- |
| July 2023 – August 2024 | [Work began][start] on the paper. Early proofs include Corentin Barloy’s [profinite factorization argument][barloy] and Howard Straubing’s [polynomial closure inequalities][straubing]. |
| 24–31 Jan 2025 | We [posted and withdrew](https://arxiv.org/abs/2501.14899v2) the [original argument](src/main-flawed.tex). We thank Thomas Place for finding the flaw in the proof of Lemma 19. |
| 4–17 Dec 2026 | The first proof included a [group-base extension][groups]. [Michaël Cadilhac and Charles Paperman](proof-search/FUTURE.md#L47) pursued stable expansions. [Paperman V][five] gives the half-level theorem for bases of finite idempotent index. |
| 20–21 Dec 2026 | [Paperman VII](clean-13/paperman-vii.pdf) adds the [Boolean levels](proof-search/boolean-all-levels.md). [Paperman VIII](clean-13/paperman-viii.pdf) unifies the arguments. |
| 23 Dec 2026, 13:29:54 UTC | [`b496583`][nine] is the **first commit proving both half and Boolean levels**, in Paperman IX. |
| 29 Dec 2026 | The current Paperman XII and full paper develop the proof using comparison trees. |

The Git and PDF dates document the development of the proof independently
of when the repository became public. The [research notes](proof-search/),
[earlier drafts](archive/), [expert notes](clean-13/) and [half-level paper](clean-14/)
preserve the development, including unsuccessful approaches. We used OpenAI’s
Codex extensively for [proof search](clean-13/audit-xii/root-languages/search/search-record.md),
drafting and [internal review](clean-15/reviews/).

## Building the papers

Run `make` at the repository root with TeX Live and latexmk installed.
The [GitHub Actions workflow](.github/workflows/latexmk.yml) runs the same
build and publishes both PDFs with their [source commit](https://github.com/michaelcadilhac/dotdepth/tree/pdfs).
Local builds go in `build/`.

[first]: https://github.com/michaelcadilhac/dotdepth/commit/10aa077ea542a3bcb3623f3fcf74e94580b13ed2
[proof]: https://github.com/michaelcadilhac/dotdepth/blob/10aa077ea542a3bcb3623f3fcf74e94580b13ed2/output/all-level-feedback-writeup.pdf
[algorithm]: https://github.com/michaelcadilhac/dotdepth/blob/10aa077ea542a3bcb3623f3fcf74e94580b13ed2/output/all-level-finite-feedback-algorithm.md
[check]: https://github.com/michaelcadilhac/dotdepth/blob/10aa077ea542a3bcb3623f3fcf74e94580b13ed2/output/all-level-compact-feedback-independent-audit.md
[push]: https://github.com/michaelcadilhac/dotdepth/actions/runs/47322503641
[start]: https://github.com/michaelcadilhac/dotdepth/commit/1e442382316dba93c6e9946364bff0d75b9a73aa
[barloy]: https://github.com/michaelcadilhac/dotdepth/commit/151040781801481c4487aeee973da159fcb28061
[straubing]: https://github.com/michaelcadilhac/dotdepth/commit/7ec8b9692e180fb7aff699c4d6b848636be72130
[groups]: https://github.com/michaelcadilhac/dotdepth/blob/10aa077ea542a3bcb3623f3fcf74e94580b13ed2/output/group-half-level-compact-feedback.md
[five]: https://github.com/michaelcadilhac/dotdepth/blob/eeb8153fa80a6f4132cde05e31952d4311da4b3a/clean-13/paperman-uniformity.tex#L42-L46
[nine]: https://github.com/michaelcadilhac/dotdepth/blob/b496583561e7e34bd971b877929e96d3f58b0be9/clean-13/paperman-ix.tex#L335-L352
