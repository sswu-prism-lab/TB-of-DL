#!/usr/bin/env bash
#
#  build-en.sh — build the English edition (Theoretical Foundations of Deep Learning)
#
#  Usage
#     ./build-en.sh draft              all translated chapters (en/chapters/*.tex), the usual build
#     ./build-en.sh draft CH06,CH07    only these
#     ./build-en.sh all                the whole book (only once every chapter is translated)
#     ./build-en.sh clean
#
#  How numbering works
#     Labels are identical in both editions, so a chapter that is not typeset takes its
#     numbers from the Korean full build: its .aux is copied from $KO_AUX_DIR
#     (default ../chapters, i.e. after ../build.sh all). Run the Korean full build first.
#
#  Output: out/main-en-draft.pdf or out/main-en.pdf, and a short report.
#  Figures: ./images/<name> is used when present, otherwise ../images/<name> (Korean);
#  the report lists the Korean figures that were used.

set -u
cd "$(dirname "$0")"
KO_AUX_DIR="${KO_AUX_DIR:-../chapters}"
# Class and style files come from the Korean manuscript through a folder of symlinks.
# (Putting ".." itself on TEXINPUTS would let a missing English chapter silently fall back
#  to the Korean file of the same name.)
export TEXINPUTS=".:./.texinputs:${TEXINPUTS:-}"
export extra_mem_top=10000000 extra_mem_bot=10000000
LATEX="pdflatex -interaction=nonstopmode -file-line-error"
LOG=/tmp/dlbuild-en.log

prepare () {
  mkdir -p .texinputs chapters out
  for f in kaobook.cls kaohandt.cls kao.sty kaobiblio.sty; do ln -sf "../../$f" ".texinputs/$f"; done
  python3 -I tools/shadow_sty.py || exit 1
}

all_units () {   # every unit the book includes, in book order
  grep -oP '^\\(dlch|dlplain|dlapx)\{[^}]*\}(\{[^}]*\})?' main.tex |
    sed -E 's/^\\dlch\{([0-9]+)\}/CH\1/; s/^\\dlplain\{([^}]*)\}/\1/; s/^\\dlapx\{[0-9]+\}\{([^}]*)\}/\1/'
}

seed_aux () {    # $1 = comma list of units typeset in this run
  local unit
  for unit in $(all_units); do
    case ",$1," in *",$unit,"*) continue ;; esac
    if [ -f "chapters/$unit.tex" ] && [ -f "chapters/$unit.aux" ]; then
      continue                       # translated and built before: keep its own aux
    fi
    if [ -f "$KO_AUX_DIR/$unit.aux" ]; then
      # \newmarginnote lines record where the Korean layout put its margin notes, keyed
      # by absolute page number. Those keys collide with the English pages, and as these
      # aux files are read after the English chapters' own, a collision moves an English
      # margin note (a listing caption, a margin figure) to the Korean position. Drop them.
      grep -v '^\\newmarginnote{' "$KO_AUX_DIR/$unit.aux" > "chapters/$unit.aux"
    else
      echo "  !! no aux for $unit in $KO_AUX_DIR (references to it will print ??)"
    fi
  done
}

pass () {
  rm -f main.mw
  echo "  [pass] $2"
  if [ -z "$1" ]; then $LATEX main.tex > $LOG 2>&1; else $LATEX "$1\\input{main}" > $LOG 2>&1; fi
  if ! grep -q 'Output written on main.pdf' $LOG; then
    echo "  !! pdflatex produced no PDF (pass $2). Last errors:"
    grep -m5 '^!\|:[0-9]*: ' $LOG || tail -20 $LOG
    return 1
  fi
}

report () {
  echo
  echo "── report ─────────────────────────────────────────"
  echo "  pages               : $(grep -o 'Output written on main.pdf ([0-9]* pages' $LOG | grep -o '[0-9]*' | head -1)"
  echo "  errors              : $(grep -c '^!\|^\./.*:[0-9]*: ' main.log)"
  echo "  undefined references: $(grep -c 'Reference.*undefined' main.log)"
  echo "  undefined citations : $(grep -c 'Citation.*undefined' main.log)"
  local ko photo
  ko=$(grep -o '<\.\./images/[^>]*\.pdf>' main.log | sort -u | sed 's/[<>]//g')
  photo=$(grep -o '<\.\./images/[^>]*\.\(jpg\|png\)>' main.log | sort -u | wc -l)
  echo "  Korean figures used : $(printf '%s\n' "$ko" | grep -c . ) (vector figures that may carry Korean text)"
  [ -n "$ko" ] && printf '      %s\n' $ko
  echo "  shared photos       : $photo (jpg/png, no text to translate)"
  local hangul
  # count in Python: a grep bracket range of Hangul is read byte-wise under the POSIX locale and overcounts
  hangul=$(pdftotext out/"$1" - 2>/dev/null | python3 -I -c 'import re, sys; t = sys.stdin.buffer.read().decode("utf-8", "replace"); print(sum(1 for l in t.splitlines() if re.search("[\uac00-\ud7a3]", l)))')
  echo "  lines with Hangul   : $hangul (in the PDF text; \\korean{} passages and Korean figures count too)"
  echo "────────────────────────────────────────────────────"
}

case "${1:-draft}" in
  clean)
    rm -rf chapters/*.aux kaotheorems.sty kaorefs.sty .texinputs
    find . -maxdepth 1 -name 'main.*' ! -name 'main.tex' -delete
    echo "cleaned"; exit 0 ;;
  all)
    prepare
    seed_aux ""
    pass "" 1 || exit 1; biber main > /tmp/dlbiber-en.log 2>&1
    pass "" 2 || exit 1; pass "" 3 || exit 1
    makeindex main.idx > /dev/null 2>&1; pass "" 4 || exit 1
    cp main.pdf out/main-en.pdf; report main-en.pdf ;;
  draft)
    units="${2:-}"
    if [ -z "$units" ]; then
      units=$(ls chapters/*.tex 2>/dev/null | xargs -n1 basename 2>/dev/null | sed 's/\.tex$//' | grep -v '^CH00$' | paste -sd, -)
    fi
    if [ -z "$units" ]; then echo "no translated chapters in en/chapters yet"; exit 1; fi
    echo "  draft units: $units"
    prepare
    seed_aux "$units"
    pre="\\def\\DRAFT{$units}"
    pass "$pre" 1 || exit 1; biber main > /tmp/dlbiber-en.log 2>&1
    pass "$pre" 2 || exit 1; pass "$pre" 3 || exit 1
    cp main.pdf out/main-en-draft.pdf; report main-en-draft.pdf ;;
  *) echo "usage: $0 draft [CH06,...] | all | clean"; exit 2 ;;
esac
