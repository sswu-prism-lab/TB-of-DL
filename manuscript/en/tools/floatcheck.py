#!/usr/bin/env python3
"""floatcheck.py PDF UNIT [UNIT ...] — every numbered figure, table, algorithm and listing of the
units must show its caption number ("Figure 19.3:") in the text of the built PDF.

A float pushed off the page (an 'h' figure placed after an algorithm at the foot of a page, 19.2.1)
leaves no error in the log; its caption number is simply missing from the PDF text.
Numbers come from en/chapters/UNIT.aux, so run it after the build."""
import re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
KINDS = {'fig': 'Figure', 'tab': 'Table', 'alg': 'Algorithm', 'lst': 'Listing'}


def main():
    pdf, units = sys.argv[1], sys.argv[2:]
    txt = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout
    txt = re.sub(r'\s+', ' ', txt)
    n = miss = 0
    for u in units:
        aux = (HERE / 'chapters' / f'{u}.aux').read_text(encoding='utf-8', errors='replace')
        for m in re.finditer(r'\\newlabel\{(fig|tab|alg|lst):([^}@]+)\}\{\{([^}]*)\}', aux):
            k, lab, num = m.groups()
            n += 1
            if f'{KINDS[k]} {num}:' not in txt:
                miss += 1
                print(f'MISSING  {u}  {KINDS[k]} {num}  ({k}:{lab})')
    print(f'{n} floats checked, {miss} missing')
    return 1 if miss else 0


if __name__ == '__main__':
    sys.exit(main())
