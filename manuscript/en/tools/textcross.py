"""Find words in a built PDF that a line or another word runs into.

usage: python3 tools/textcross.py PDF FIRST LAST [--dpi 150] [--png OUTDIR]

Two checks per page, for pages FIRST..LAST:
  line   a stroke (an axis, an arrow, a legend sample, a box edge) crosses the middle band of a
         word or touches its ends. The page is drawn a second time with every glyph removed
         (text-showing operators dropped, also inside included figure PDFs), and the band of each
         word, widened by 1.2pt at both ends, is looked at in that drawing. A flat fill behind a
         word (a box, a heatmap cell) is not reported; a change of shade inside the band is.
  text   the middle bands of two words of about the same size overlap (words of one character
         and accents are left out: in mathematics they sit on their base on purpose).
Labels that sit on purpose on a line (a value on a bar, a number in a heatmap cell) are also
reported; look at each report. With --png, each reported word is cut out of the normal drawing
of its page with a margin so it can be looked at.
"""
import argparse, html, re, subprocess, sys, tempfile
from pathlib import Path

import pikepdf
from PIL import Image

SHOW = {'Tj', 'TJ', "'", '"'}


def strip_text(pdf_in, pdf_out):
    pdf = pikepdf.open(pdf_in)
    seen = set()

    def clean(obj):
        ops = pikepdf.parse_content_stream(obj)
        return pikepdf.unparse_content_stream([(a, o) for a, o in ops if str(o) not in SHOW])

    def walk_res(res):
        if res is None or '/XObject' not in res:
            return
        for _, x in res.XObject.items():
            if x.get('/Subtype') != '/Form':
                continue
            key = x.objgen
            if key in seen:
                continue
            seen.add(key)
            x.write(clean(x))
            walk_res(x.get('/Resources'))

    for page in pdf.pages:
        page.contents_coalesce()
        page.Contents.write(clean(page))
        walk_res(page.get('/Resources'))
    pdf.save(pdf_out)


def words(pdf, p):
    out = subprocess.run(['pdftotext', '-bbox', '-f', str(p), '-l', str(p), pdf, '-'],
                         capture_output=True, text=True).stdout
    res = []
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', out):
        x0, y0, x1, y1 = (float(m.group(i)) for i in range(1, 5))
        res.append((x0, y0, x1, y1, html.unescape(m.group(5))))
    return res


def band(w):
    x0, y0, x1, y1, _ = w
    h = y1 - y0
    return x0, y0 + 0.30 * h, x1, y0 + 0.75 * h


def render(pdf, p, dpi, stem):
    subprocess.run(['pdftoppm', '-f', str(p), '-l', str(p), '-r', str(dpi), '-gray', '-png',
                    '-singlefile', pdf, stem], check=True)
    return Image.open(stem + '.png').convert('L')


def line_hits(img, ws, s):
    hits = []
    W, H = img.size
    px = img.load()
    for w in ws:
        bx0, by0, bx1, by1 = band(w)
        X0, X1 = int((bx0 - 1.2) * s), int((bx1 + 1.2) * s) + 1
        Y0, Y1 = int(by0 * s) + 1, int(by1 * s)
        if X1 <= X0 or Y1 <= Y0:
            continue
        vals = [px[x, y] for y in range(max(Y0, 0), min(Y1, H)) for x in range(max(X0, 0), min(X1, W))]
        if not vals:
            continue
        hist = {}
        for v in vals:
            hist[v // 8] = hist.get(v // 8, 0) + 1
        mode = max(hist, key=hist.get) * 8 + 4
        odd = sum(1 for v in vals if abs(v - mode) > 70)
        if odd >= 3 and odd < 0.6 * len(vals):
            hits.append((w, odd))
    return hits


ACCENTS = set('∼˜ˆ¯˙¨´`′″‴·¤˚ˇ˘⃗→←')


def plain(w):
    """A word worth comparing: two or more characters that are not all accents (a math accent,
    a stacked index or a subscript comes out of the PDF as a word of its own and sits on its base)."""
    t = w[4].strip()
    return len(t) >= 2 and any(ch not in ACCENTS for ch in t)


def text_hits(ws):
    bs = sorted(((band(w), w) for w in ws if plain(w)), key=lambda t: t[0][1])
    hits = []
    for i, (a, wa) in enumerate(bs):
        for b, wb in bs[i + 1:]:
            if b[1] >= a[3]:
                break
            ha, hb = wa[3] - wa[1], wb[3] - wb[1]
            if not 0.8 <= ha / hb <= 1.25:          # different sizes: an index on its base
                continue
            ix = min(a[2], b[2]) - max(a[0], b[0])
            iy = min(a[3], b[3]) - max(a[1], b[1])
            if ix > 0.8 and iy > 0.4:
                hits.append((wa, wb))
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf'); ap.add_argument('first', type=int); ap.add_argument('last', type=int)
    ap.add_argument('--dpi', type=int, default=150); ap.add_argument('--png')
    a = ap.parse_args()
    s = a.dpi / 72
    tmp = Path(tempfile.mkdtemp())
    bare = str(tmp / 'bare.pdf')
    strip_text(a.pdf, bare)
    n = 0
    for p in range(a.first, a.last + 1):
        ws = words(a.pdf, p)
        img = render(bare, p, a.dpi, str(tmp / f'b{p}'))
        lh, th = line_hits(img, ws, s), text_hits(ws)
        for w, odd in lh:
            n += 1
            print(f'p{p} line  {w[4]!r} at ({w[0]:.0f},{w[1]:.0f}) [{odd}px]')
        for wa, wb in th:
            n += 1
            print(f'p{p} text  {wa[4]!r} / {wb[4]!r} at ({wa[0]:.0f},{wa[1]:.0f})')
        if a.png and (lh or th):
            full = render(a.pdf, p, a.dpi, str(tmp / f'f{p}')).convert('RGB')
            out = Path(a.png); out.mkdir(parents=True, exist_ok=True)
            for k, w in enumerate([w for w, _ in lh] + [wa for wa, _ in th]):
                box = (int((w[0] - 40) * s), int((w[1] - 25) * s), int((w[2] + 40) * s), int((w[3] + 25) * s))
                full.crop(box).save(out / f'p{p}_{k}.png')
        (tmp / f'b{p}.png').unlink()
    print(f'{n} report(s)')


if __name__ == '__main__':
    main()
