#!/bin/zsh

cd "$(dirname "$0")/.." || exit 1
[[ -d _build ]] || { echo "Run latexmk -r src/legacy.latexmkrc from the repository root first."; exit 1 }
MAIN=${1:-main-flawed}
EXT=fdb_latexmk
[[ -e _build/$MAIN.$EXT ]] || { echo "_build/$MAIN.$EXT not found, exiting."; exit 1 }

rm -f $MAIN.tar.bz2
grep '^[[:space:]]*"[^/]' _build/$MAIN.$EXT | sed 's/^[^"]*"\([^"]*\).*/\1/' | \
    grep -v "^$MAIN.tex\$" | \
    xargs -d '\n' tar cvjf $MAIN.tar.bz2 -P -h --hard-dereference --transform 's,.*/,,' src/$MAIN.tex && \
    echo "$MAIN.tar.bz2: done."

