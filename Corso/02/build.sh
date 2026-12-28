#!/usr/bin/env bash
# Standalone build for the English Module 02 package.
set -euo pipefail
cd "$(dirname "$0")"
root="$PWD"
case "${1:-02}" in
  02|all) ;;
  *) echo "This standalone package builds module 02." >&2; exit 2 ;;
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
compile Modulo_02_en 3 Modulo_02_en.tex
compile Modulo_02_notes_en 1 '\PassOptionsToPackage{pdfpagelabels=false}{hyperref}\AddToHook{begindocument/before}{\setbeameroption{show only notes}\hypersetup{pdftitle={Initial values and first-order methods. Teaching notes. Module 02}}}\input{Modulo_02_en.tex}'
compile AMM_02_Practice 2 AMM_02_Practice.tex
compile AMM_02_Solutions 2 AMM_02_Solutions.tex
mkdir -p "$root/Slide/Modulo_02"
cp Modulo_02_en.pdf Modulo_02_notes_en.pdf AMM_02_Practice.pdf AMM_02_Solutions.pdf "$root/Slide/Modulo_02/"
cd "$root"
python3 sito/export.py
python3 Laboratorio/first_order.py > "$stage/results.txt"
cp "$stage/results.txt" Laboratorio/results.txt
python3 Slide/Modulo_02/verify.py
