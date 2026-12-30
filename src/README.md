# Original manuscript and early attempts at a repair

**[main-flawed.tex](main-flawed.tex) is the earlier, withdrawn argument.**
Thomas Place found a flaw in the proof of Lemma 19. See the
[withdrawal notice](https://arxiv.org/abs/2501.14899v2) and the
[current full paper](../clean-15/).

The other sources here include the earlier arXiv draft and work on stable
expansions. The original build remains available from the repository root
with `latexmk -r src/legacy.latexmkrc @main-flawed`. It uses LuaLaTeX and the
files in [lib](../lib/). The corresponding packaging script is
[`src/package.sh`](package.sh).
