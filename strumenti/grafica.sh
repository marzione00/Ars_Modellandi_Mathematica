#!/usr/bin/env bash
# Build the README banner, the slide contact sheet and the experiment plots.
set -euo pipefail
cd "$(dirname "$0")/.."
stage=$(mktemp -d)
trap 'rm -rf -- "$stage"' EXIT
for name in testata anteprima esperimenti; do
  xelatex -no-shell-escape -halt-on-error -interaction=batchmode -output-directory="$stage" "sito/grafica/$name.tex" || {
    tail -30 "$stage/$name.log"
    exit 1
  }
done
pdftocairo -svg "$stage/testata.pdf" "$stage/testata.svg"
sed -e 's/width="[^"]*" height="[^"]*" viewBox=/width="1280" height="220" viewBox=/' \
  -e '/^<svg /a <title>Ars Modellandi Mathematica · Lectiones</title><desc>The course mark and six trajectories approaching a stable focus.</desc>' \
  -e 's/[[:blank:]]*$//' "$stage/testata.svg" > sito/testata.svg
pdftocairo -singlefile -png -scale-to-x 1980 -scale-to-y 1140 "$stage/anteprima.pdf" sito/anteprima
for n in 1 2 3 4 5 6 7 8 9; do
  pdftocairo -f "$n" -l "$n" -svg "$stage/esperimenti.pdf" "$stage/chart.svg"
  sed 's/[[:blank:]]*$//' "$stage/chart.svg" > "sito/figure/experiment$n.svg"
done
