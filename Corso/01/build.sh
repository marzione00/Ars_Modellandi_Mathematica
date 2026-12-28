#!/usr/bin/env bash
# Standalone build for the English Module 01 package.
set -euo pipefail
cd "$(dirname "$0")"
root="$PWD"
case "${1:-01}" in
  01|all) ;;
  *) echo "This standalone package builds module 01." >&2; exit 2 ;;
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
compile Modulo_01_en 3 Modulo_01_en.tex
compile Modulo_01_notes_en 1 '\PassOptionsToPackage{pdfpagelabels=false}{hyperref}\AddToHook{begindocument/before}{\setbeameroption{show only notes}\hypersetup{pdftitle={Complex numbers and iteration. Teaching notes. Module 01}}}\input{Modulo_01_en.tex}'
compile AMM_01_Practice 2 AMM_01_Practice.tex
compile AMM_01_Solutions 2 AMM_01_Solutions.tex
mkdir -p "$root/Slide/Modulo_01"
cp Modulo_01_en.pdf Modulo_01_notes_en.pdf AMM_01_Practice.pdf AMM_01_Solutions.pdf "$root/Slide/Modulo_01/"
cd "$root"
python3 sito/export.py
python3 Laboratorio/complex_numbers.py > "$stage/results.txt"
cp "$stage/results.txt" Laboratorio/results.txt
python3 Slide/Modulo_01/verify.py
if command -v node > /dev/null; then node sito/test.cjs; fi
