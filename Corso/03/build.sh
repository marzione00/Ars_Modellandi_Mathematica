#!/usr/bin/env bash
# Standalone build for the English Module 03 package.
set -euo pipefail
cd "$(dirname "$0")"
root="$PWD"
case "${1:-03}" in
  03|all) ;;
  *) echo "This standalone package builds module 03." >&2; exit 2 ;;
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
compile Modulo_03_en 3 Modulo_03_en.tex
compile Modulo_03_notes_en 1 '\PassOptionsToPackage{pdfpagelabels=false}{hyperref}\AddToHook{begindocument/before}{\setbeameroption{show only notes}\hypersetup{pdftitle={Riccati equations and oscillations. Teaching notes. Module 03}}}\input{Modulo_03_en.tex}'
compile AMM_03_Practice 2 AMM_03_Practice.tex
compile AMM_03_Solutions 2 AMM_03_Solutions.tex
mkdir -p "$root/Slide/Modulo_03"
cp Modulo_03_en.pdf Modulo_03_notes_en.pdf AMM_03_Practice.pdf AMM_03_Solutions.pdf "$root/Slide/Modulo_03/"
cd "$root"
python3 sito/export.py
python3 Laboratorio/oscillations.py > "$stage/results.txt"
cp "$stage/results.txt" Laboratorio/results.txt
python3 Slide/Modulo_03/verify.py
