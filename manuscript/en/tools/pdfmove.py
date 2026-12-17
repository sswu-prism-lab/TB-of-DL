#!/usr/bin/env python3
"""Move point labels inside an English notebook figure (PDF) without re-running the notebook.

    python3 tools/pdfmove.py images/fig_53_3_5.pdf tools/pdfmove/fig_53_3_5.tsv

(needs PyMuPDF and NanumGothic, as make_en_figs.py). Used only where re-running would change measured
numbers that the text quotes (wall-clock figures), and the run's fixed label offsets make labels collide.
The figure is rewritten in place; make_en_figs.py keeps it (its KEEP set) unless it is named in --only.

MAP.tsv lines:  text<TAB>new text<TAB>x<TAB>y<TAB>align
  text: an exact text span of the page (every span with that text is moved);
  x, y: the new anchor in PDF points (y downwards; y is the baseline);
  align: l (text starts at x), c (centred on x), r (text ends at x).
The span's own glyphs are removed (text only: markers and lines stay) and the new text is set in
NanumGothic at the span's size and colour.
"""
import sys
from pathlib import Path

import pymupdf as fitz

sys.path.insert(0, str(Path(__file__).resolve().parent))


def spans_of(page):
    return [s for b in page.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans']]


def main(pdf, mapfile):
    from make_en_figs import find_font
    moves = []
    for raw in open(mapfile, encoding='utf-8'):
        raw = raw.rstrip('\n')
        if not raw.strip() or raw.startswith('#'):
            continue
        t, n, x, y, a = raw.split('\t')
        moves.append((t, n, float(x), float(y), a))
    doc = fitz.open(pdf)
    page = doc[0]
    before = spans_of(page)
    targets = {t for t, *_ in moves}
    found = {}
    for s in before:
        if s['text'] in targets:
            found.setdefault(s['text'], []).append(s)
    missing = sorted(targets - set(found))
    if missing:
        sys.exit(f'not on the page: {missing}')
    for ss in found.values():
        for s in ss:
            x0, y0, x1, y1 = s['bbox']
            page.add_redact_annot(fitz.Rect(x0 + 0.3, y0 + 0.6, x1 - 0.3, y1 - 0.6))
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE,
                          text=fitz.PDF_REDACT_TEXT_REMOVE)
    fp = find_font()
    page.insert_font(fontname='NG', fontfile=fp)
    font = fitz.Font(fontfile=fp)
    for t, n, x, y, a in moves:
        s = found[t][0]
        c = s['color']
        col = ((c >> 16 & 255) / 255, (c >> 8 & 255) / 255, (c & 255) / 255)
        w = font.text_length(n, fontsize=s['size'])
        page.insert_text(({'l': x, 'c': x - w / 2, 'r': x - w}[a], y), n, fontsize=s['size'], fontname='NG',
                         color=col)
    doc.subset_fonts()
    tmp = pdf + '.tmp.pdf'
    doc.save(tmp, garbage=4, deflate=True)
    Path(tmp).replace(pdf)
    after = [s['text'] for s in spans_of(fitz.open(pdf)[0])]
    kept = [s['text'] for s in before if s['text'] not in targets]
    lost = [t for t in kept if t not in after]
    print(f'{pdf}: {sum(len(v) for v in found.values())} spans moved; other text lost: {lost}')


if __name__ == '__main__':
    main(*sys.argv[1:3])
