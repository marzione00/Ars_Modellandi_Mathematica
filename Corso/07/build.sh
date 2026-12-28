#!/usr/bin/env bash
# Standalone build for the English Module 07 package.
set -euo pipefail
cd "$(dirname "$0")"
root="$PWD"
case "${1:-07}" in
  07|all) ;;
  *) echo "This standalone package builds module 07." >&2; exit 2 ;;
esac
stage=$(mktemp -d)
trap 'rm -rf -- "$stage"' EXIT
cp -R Sorgenti "$stage/"
cd "$stage/Sorgenti"
opts=(-no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode)
compile() {
  local name="$1" passes="$2" i
  shift 2
  for (( i=1; i<=passes; i++ )); do
    echo "$name · pass $i of $passes"
    if ! xelatex "${opts[@]}" -jobname="$name" "$@" > "$name.console"; then
      tail -n 40 "$name.console"
      exit 1
    fi
  done
  if grep -Ei 'Overfull|Missing character:|Warning:|destination with the same identifier' "$name.log"; then
    exit 1
  fi
}
compile Modulo_07_en 3 Modulo_07_en.tex
compile Modulo_07_notes_en 1 '\PassOptionsToPackage{pdfpagelabels=false}{hyperref}\AddToHook{begindocument/before}{\setbeameroption{show only notes}\hypersetup{pdftitle={Physics-informed neural networks. Teaching notes. Module 07}}}\input{Modulo_07_en.tex}'
compile AMM_07_Practice 2 AMM_07_Practice.tex
compile AMM_07_Solutions 2 AMM_07_Solutions.tex
mkdir -p "$root/Slide/Modulo_07"
cp Modulo_07_en.pdf Modulo_07_notes_en.pdf AMM_07_Practice.pdf AMM_07_Solutions.pdf "$root/Slide/Modulo_07/"
cd "$root"
python3 sito/export.py
python3 Laboratorio/pinn.py > "$stage/results.txt"
cp "$stage/results.txt" Laboratorio/results.txt
python3 Slide/Modulo_07/verify.py
