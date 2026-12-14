#!/usr/bin/env python3
"""Make the English versions of a chapter's notebook figures.

    python3 tools/make_en_figs.py CH06                       # every notebook figure of the chapter
    python3 tools/make_en_figs.py CH06 --only fig_6_1_4      # selected figures
    python3 tools/make_en_figs.py CH06 --skip fig_6_4_4      # all but these

Each notebook in <repo>/CHxx/ is run headless, unchanged except for four switches:
  * SAVE_PDF = True and FIG_DIR = the output folder (default: en/images),
  * KO_FONT = None, so every lab(ko, en) call takes its English text,
  * the text font is NanumGothic, the font of the book's Korean figures, so Latin glyphs,
    digits and sizes match the Korean edition (DejaVu Sans stays the mathtext font, and the
    minus sign is the ASCII hyphen, as in the Korean figures; a NanumGothic without U+2212
    gets that glyph from DejaVu Sans, see font_with_minus),
  * figsize=(10.8, 6.9) of the notebooks becomes the book figure size (--figsize), the size of
    the figures in ../images (580.9 x 364.9 pt after the tight bounding box).

Run it with the versions pinned in <repo>/requirements.txt (numpy, scipy, matplotlib), so the
numbers in the figures are the numbers in the text. After a run, compare every figure with its
Korean counterpart in ../images: same curves, same numbers, English labels.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

EN = Path(__file__).resolve().parents[1]
REPO = EN.parents[1]
BOOK_PT = (580.874, 364.874)      # page size of the book's notebook figures (../images/fig_*.pdf)

RUNNER = r'''
import json, os, re, sys
os.environ['MPLBACKEND'] = 'Agg'
nb_path, outdir, figsize, font = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
nb = json.load(open(nb_path, encoding='utf-8'))
src = '\n\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'code')
src, a = re.subn(r'^SAVE_PDF\s*=\s*False', 'SAVE_PDF = True', src, count=1, flags=re.M)
src, b = re.subn(r"^FIG_DIR\s*=\s*'[^']*'", 'FIG_DIR = ' + repr(outdir), src, count=1, flags=re.M)
setfont = ''
if font:
    setfont = ("import matplotlib.font_manager as _fm\n"
               "_fm.fontManager.addfont(" + repr(font) + ")\n"
               "plt.rcParams['font.family'] = _fm.FontProperties(fname=" + repr(font) + ").get_name()\n"
               "plt.rcParams['axes.unicode_minus'] = False\n")       # as in the Korean figures
src, c = re.subn(r'^if KO_FONT:', 'KO_FONT = None\n' + setfont + 'if KO_FONT:', src, count=1, flags=re.M)
src, d = re.subn(r'figsize=\(10\.8, 6\.9\)', 'figsize=(' + figsize + ')', src)
assert a == 1 and b == 1 and c == 1, (a, b, c)
src = src.replace('plt.show()', 'plt.close("all")')
os.chdir(os.path.dirname(os.path.abspath(nb_path)))
exec(compile(src, nb_path, 'exec'), {'__name__': '__main__'})
'''


def find_font():
    """NanumGothic.ttf, if any copy is installed (system fonts or a pip package)."""
    try:
        import matplotlib.font_manager as fm
        for f in fm.fontManager.ttflist:
            if f.name == 'NanumGothic' and f.fname.lower().endswith('.ttf'):
                return f.fname
    except Exception:
        pass
    for base in [Path(sys.prefix), Path('/usr/share/fonts'), Path.home() / '.fonts']:
        for p in base.rglob('NanumGothic.ttf'):
            return str(p)
    return ''


def font_with_minus(font, tmp):
    """A copy of `font` that also has U+2212 MINUS SIGN, or `font` itself if it has one.

    Log-axis tick labels are mathtext ($\\mathdefault{10^{-5}}$), and mathtext draws the minus
    as U+2212 in the default text font. Some NanumGothic builds (e.g. the one bundled with
    koreanize-matplotlib) lack that glyph, and the tick reads "10\u00a45" with a dummy box. The
    Korean figures were made with a NanumGothic that has it, so the English figures get the
    DejaVu Sans minus (scaled to the font's units) under a separate family name."""
    try:
        from fontTools.ttLib import TTFont
        from fontTools.pens.ttGlyphPen import TTGlyphPen
        from fontTools.pens.transformPen import TransformPen
        import matplotlib
    except ImportError:
        return font
    f = TTFont(font)
    if 0x2212 in f.getBestCmap():
        return font
    dv = TTFont(str(Path(matplotlib.get_data_path()) / 'fonts' / 'ttf' / 'DejaVuSans.ttf'))
    s = f['head'].unitsPerEm / dv['head'].unitsPerEm
    src = dv.getBestCmap()[0x2212]
    pen = TTGlyphPen(None)
    dv.getGlyphSet()[src].draw(TransformPen(pen, (s, 0, 0, s, 0, 0)))
    order = f.getGlyphOrder() + ['uni2212']
    f.setGlyphOrder(order)
    f['glyf']['uni2212'] = pen.glyph()
    f['glyf']['uni2212'].recalcBounds(f['glyf'])
    adv = round(dv['hmtx'][src][0] * s)
    f['hmtx']['uni2212'] = (adv, f['glyf']['uni2212'].xMin)
    for tab in f['cmap'].tables:
        if tab.isUnicode():
            tab.cmap[0x2212] = 'uni2212'
    f['maxp'].numGlyphs = len(order)
    for rec in f['name'].names:                       # a family name of its own, so that
        if rec.nameID in (1, 4, 16):                  # findfont cannot pick the original
            rec.string = rec.toUnicode() + ' Minus'
        elif rec.nameID == 6:
            rec.string = rec.toUnicode() + '-Minus'
    out = Path(tmp) / (Path(font).stem + '-minus.ttf')
    f.save(str(out))
    return str(out)


def figure_name(nb_path):
    nb = json.loads(nb_path.read_text(encoding='utf-8'))
    src = ''.join(''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'code')
    m = re.search(r"save_book_fig\(\s*fig\s*,\s*'([^']+)'\s*\)", src)
    return m.group(1) if m else None


def page_size(pdf):
    out = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    m = re.search(r'Page size:\s+([\d.]+) x ([\d.]+)', out)
    return (float(m.group(1)), float(m.group(2))) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('chapter', help='e.g. CH06')
    ap.add_argument('--only', nargs='*', default=[])
    ap.add_argument('--skip', nargs='*', default=[])
    ap.add_argument('--out', type=Path, default=EN / 'images')
    ap.add_argument('--figsize', default='8.3, 5.3', help='inches, replaces the notebooks\' (10.8, 6.9)')
    ap.add_argument('--font', default=None, help='path to NanumGothic.ttf (default: search)')
    ap.add_argument('--log', type=Path, default=None,
                    help='folder for each notebook\'s printed output (to check the numbers quoted in the text)')
    a = ap.parse_args()
    font = a.font if a.font is not None else find_font()
    if not font:
        print('warning: NanumGothic not found; English figures fall back to DejaVu Sans')
    a.out.mkdir(parents=True, exist_ok=True)
    nbs = sorted((REPO / a.chapter).glob('*.ipynb'))
    with tempfile.TemporaryDirectory() as tmp:
        if font:
            font = font_with_minus(font, tmp)
        runner = Path(tmp) / 'runner.py'
        runner.write_text(RUNNER, encoding='utf-8')
        for nb in nbs:
            name = figure_name(nb)
            if not name or (a.only and name not in a.only) or name in a.skip:
                continue
            r = subprocess.run([sys.executable, str(runner), str(nb), tmp, a.figsize, font],
                               capture_output=True, text=True)
            pdf = Path(tmp) / f'{name}.pdf'
            if a.log:
                a.log.mkdir(parents=True, exist_ok=True)
                (a.log / f'{name}.txt').write_text(r.stdout + r.stderr, encoding='utf-8')
            if r.returncode or not pdf.exists():
                print(f'{name}: FAILED\n{r.stderr[-2000:]}')
                continue
            pdf.replace(a.out / pdf.name)
            w, h = page_size(a.out / pdf.name) or (0, 0)
            note = '' if abs(w - BOOK_PT[0]) < 15 and abs(h - BOOK_PT[1]) < 15 else '  (size differs from the book figures)'
            print(f'{name}: {w:.1f} x {h:.1f} pt -> {a.out / pdf.name}{note}')


if __name__ == '__main__':
    main()
