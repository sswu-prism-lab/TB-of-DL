#!/usr/bin/env python3
"""Check the English notebook figures in en/images.

    python3 tools/check_en_figs.py                 # every en/images/fig_*.pdf
    python3 tools/check_en_figs.py CH03 fig_6_2_5  # chapters and/or single figures

For each figure:
  * dummy glyphs: "\\u00a4" in the extracted text means a glyph the font lacks (for example a
    minus sign drawn in a NanumGothic without U+2212),
  * Hangul: any left in the figure,
  * clipping: dark pixels in the outermost two pixel rows or columns of a 150 dpi rendering,
    the sign of a label cut by the page edge (pdftotext silently drops the cut letters).
Needs pdftotext and pdftoppm (poppler-utils) and Pillow. Exit code 1 if anything is found.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

EN = Path(__file__).resolve().parent.parent
HANGUL = re.compile('[가-힣ㄱ-ㆎ]')


def figures(args):
    every = sorted((EN / 'images').glob('fig_*.pdf'))
    if not args:
        return every
    out = []
    for a in args:
        if a.upper().startswith('CH'):
            n = str(int(a[2:]))
            out += [p for p in every if p.stem.split('_')[1] == n]
        else:
            out += [p for p in every if p.stem == a]
    return out


def edge_hits(pdf, tmp):
    stem = Path(tmp) / pdf.stem
    subprocess.run(['pdftoppm', '-r', '150', '-png', '-singlefile', str(pdf), str(stem)], check=True)
    im = Image.open(f'{stem}.png').convert('L')
    w, h = im.size
    px = im.load()
    hits = {}
    for side, coords in (('left', ((x, y) for x in range(2) for y in range(h))),
                         ('right', ((x, y) for x in range(w - 2, w) for y in range(h))),
                         ('top', ((x, y) for y in range(2) for x in range(w))),
                         ('bottom', ((x, y) for y in range(h - 2, h) for x in range(w)))):
        n = sum(px[c] < 160 for c in coords)
        if n:
            hits[side] = n
    return hits


def main():
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for pdf in figures(sys.argv[1:]):
            text = subprocess.run(['pdftotext', str(pdf), '-'], capture_output=True, text=True).stdout
            problems = []
            if '¤' in text:
                problems.append(f'{text.count(chr(0xa4))} dummy glyph(s)')
            if HANGUL.search(text):
                problems.append('Hangul: ' + ' '.join(sorted(set(HANGUL.findall(text))))[:60])
            hits = edge_hits(pdf, tmp)
            if hits:
                problems.append('touches the edge: ' + ', '.join(f'{k} {v}px' for k, v in hits.items()))
            print(f'{pdf.stem}: ' + ('; '.join(problems) if problems else 'ok'))
            bad += bool(problems)
    print(f'{bad} figure(s) with problems')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
