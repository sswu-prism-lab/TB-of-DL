#!/usr/bin/env python3
"""Put English labels into a Korean notebook figure (PDF) without re-running the notebook.

    python3 tools/pdftr.py ../images/fig_54_7_5.pdf images/fig_54_7_5.pdf tools/pdftr/fig_54_7_5.tsv

(needs PyMuPDF and NanumGothic, as make_en_figs.py). The figures made this way are those with a
map in tools/pdftr/ (Chapters 1 and 2, whose panels are composites; 6.4.4; 54.7.5 and 54.8.5); make_en_figs.py
keeps them (its KEEP set) unless they are named in --only.

Used only for figures whose numbers must stay those of the Korean run (wall-clock measurements
that the text quotes and that a re-run on another machine does not reproduce).

MAP.tsv lines:  korean<TAB>english<TAB>align[<TAB>size]
  align: c (centered on the Korean text), l (same left edge), r (same right edge).
  English may contain '\\n' (lines stack upward from the Korean baseline for titles: the last
  line sits on the Korean baseline).
Every Korean text span of the page must be listed (exact text; other spans may be); the Korean glyphs are removed
(text only: lines and fills stay), and the English is set in NanumGothic at the span's size,
colour and direction (horizontal, rotated 90 degrees, or a slanted tick label).
"""
import re
import sys

from pathlib import Path

import pymupdf as fitz

sys.path.insert(0, str(Path(__file__).resolve().parent))
HANGUL = re.compile('[가-힣ㄱ-ㆎ]')


def font_path():
    from make_en_figs import find_font
    return find_font()


def main(ko, out, mapfile):
    table = {}
    for raw in open(mapfile, encoding='utf-8'):
        raw = raw.rstrip('\n')
        if not raw.strip() or raw.startswith('#'):
            continue
        parts = raw.split('\t')
        k, e, a = parts[0], parts[1].replace('\\n', '\n'), parts[2]
        size = float(parts[3]) if len(parts) > 3 and parts[3] else None
        table[k] = (e, a, size)
    doc = fitz.open(ko)
    page = doc[0]
    spans = []
    for b in page.get_text('dict')['blocks']:
        for line in b.get('lines', []):
            for s in line['spans']:
                if HANGUL.search(s['text']) or s['text'].strip() and s['text'] in table:
                    spans.append((s, line['dir']))
    missing = sorted({s['text'] for s, _ in spans if s['text'] not in table})
    if missing:
        sys.exit(f'not in map: {missing}')
    unused = sorted(set(table) - {s['text'] for s, _ in spans})
    if unused:
        print('warning: map entries not on the page:', unused)
    for s, d in spans:
        r = fitz.Rect(s['bbox'])              # inset along the text, so that a hat on a neighbouring symbol is not removed
        if abs(d[0]) > 0.95 and r.width > 8:
            r += (1.2, 0, -1.2, 0)
        elif abs(d[0]) < 0.05 and r.height > 8:
            r += (0, 1.2, 0, -1.2)
        page.add_redact_annot(r)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE,
                          text=fitz.PDF_REDACT_TEXT_REMOVE)
    fp = font_path()
    page.insert_font(fontname='NG', fontfile=fp)
    font = fitz.Font(fontfile=fp)
    for s, d in spans:
        en, align, size = table[s['text']]
        size = size or s['size']
        c = s['color']
        col = ((c >> 16 & 255) / 255, (c >> 8 & 255) / 255, (c & 255) / 255)
        x0, y0, x1, y1 = s['bbox']
        ox, oy = s['origin']
        lines = en.split('\n')
        lead = size * 1.15
        if 0.05 < abs(d[1]) < 0.95:           # slanted tick label: right end stays where it was
            w = font.text_length(en, fontsize=size)
            w0 = fitz.Font(fontfile=fp).text_length(s['text'], fontsize=s['size'])
            p = fitz.Point(ox + (w0 - w) * d[0], oy + (w0 - w) * d[1])
            page.insert_text(p, en, fontsize=size, fontname='NG', color=col, morph=(p, fitz.Matrix(d[0], -d[1], d[1], d[0], 0, 0)))
            continue
        vertical = abs(d[0]) < 0.5            # rotated 90 degrees (reads bottom to top)
        for i, ln in enumerate(lines):
            w = font.text_length(ln, fontsize=size)
            shift = (len(lines) - 1 - i) * lead   # earlier lines sit further from the baseline
            if not vertical:
                x = {'c': (x0 + x1) / 2 - w / 2, 'l': x0, 'r': x1 - w}[align]
                page.insert_text((x, oy - shift), ln, fontsize=size, fontname='NG', color=col)
            else:
                cy = (y0 + y1) / 2
                y = {'c': cy + w / 2, 'l': y1, 'r': y0 + w}[align]
                page.insert_text((ox - shift, y), ln, fontsize=size, fontname='NG', color=col, rotate=90)
    doc.subset_fonts()
    doc.save(out, garbage=4, deflate=True)
    # report what is now on the page
    chk = fitz.open(out)[0]
    left = [s['text'] for b in chk.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans']
            if HANGUL.search(s['text'])]
    print(f'{out}: {len(spans)} spans replaced; Hangul left: {left}')


if __name__ == '__main__':
    main(*sys.argv[1:4])
