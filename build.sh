#!/usr/bin/env bash
# Compile all frames and the corresponding teaching notes with XeLaTeX.
set -euo pipefail
cd "$(dirname "$0")"
base="$PWD"
if [[ ${1:-} == corso ]]; then
  case "${2:-all}" in
    01|02|03|04|05|06|07|08|09|10) exec bash "Corso/$2/build.sh" "$2" ;;
    all) for unit in 01 02 03 04 05 06 07 08 09 10; do bash "Corso/$unit/build.sh" "$unit"; done; exit 0 ;;
    *) echo "Use bash build.sh corso [01|02|03|04|05|06|07|08|09|10|all]" >&2; exit 2 ;;
  esac
fi
case "${1:-all}" in
  01|02|03|04|05|06|07) modules=("$1") ;;
  all) modules=(01 02 03 04 05 06 07) ;;
  *) printf 'Use bash build.sh [01|02|03|04|05|06|07|all]\n' >&2; exit 2 ;;
esac
stage=$(mktemp -d)
trap 'rm -rf -- "$stage"' EXIT
cp -R Sorgenti "$stage/"
cd "$stage/Sorgenti"
opts=(-no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error -recorder)
for mod in "${modules[@]}"; do
  out="$base/Slide/Modulo_${mod}"
  filename="Modulo_${mod}_en"
  notes="Modulo_${mod}_notes_en"
  if [[ "$mod" == 01 ]]; then title="Complex numbers"; elif [[ "$mod" == 02 ]]; then title="Ordinary differential equations"; elif [[ "$mod" == 03 ]]; then title="Linear differential equations"; elif [[ "$mod" == 04 ]]; then title="Bernoulli, Riccati and homogeneous equations"; elif [[ "$mod" == 05 ]]; then title="Linear systems and population dynamics"; elif [[ "$mod" == 06 ]]; then title="Laplace transforms and differential equations"; else title="Graphs, random walks and Markov chains"; fi
  for pass in 1 2 3; do
    xelatex "${opts[@]}" "$filename.tex"
  done
  xelatex "${opts[@]}" -jobname="$notes" '\PassOptionsToPackage{pdfpagelabels=false}{hyperref}\AddToHook{begindocument/before}{\setbeameroption{show only notes}\hypersetup{pdftitle={'"$title. Teaching notes. Module $mod"'}}}\input{'"$filename"'.tex}'
  if grep -Ei 'Overfull|Missing character:|Warning:|destination with the same identifier' "$filename.log" "$notes.log"; then
    exit 1
  fi
  python3 "$base/strumenti/outline.py" "$filename.pdf" "$notes.pdf"
  mkdir -p "$out"
  cp "$filename.pdf" "$notes.pdf" "$out/"
  printf 'Wrote both PDFs to %s\n' "$out"
done
