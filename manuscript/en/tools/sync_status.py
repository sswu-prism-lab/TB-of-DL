#!/usr/bin/env python3
"""Which Korean paragraphs changed since each English chapter was translated?

    python3 tools/sync_status.py --all
    python3 tools/sync_status.py CH06 CH07

Every English chapter starts with "% translated-from: <commit> chapters/<unit>.tex".
This script diffs the Korean file between that commit and HEAD and maps the changed
lines to paragraph numbers (paragraphs = blocks separated by blank lines, comment-only
lines ignored — the same rule tools/audit_tr.py uses). Because the translation is
paragraph-aligned, paragraph N of the English file is the one to update.

In a shallow clone the base commit may be missing; fetch more history first, e.g.
    git fetch --depth=200 origin main
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

EN = Path(__file__).resolve().parents[1]
MAN = EN.parent
REPO = MAN.parent


def para_of_lines(text):
    """line number (1-based) -> paragraph number (1-based) or None."""
    out, para, in_para = {}, 0, False
    for n, line in enumerate(text.split('\n'), 1):
        if re.match(r'\s*%', line):
            out[n] = para if in_para else None
            continue
        if not line.strip():
            in_para = False
            out[n] = None
            continue
        if not in_para:
            para += 1
            in_para = True
        out[n] = para
    return out


def changed_paragraphs(unit, base):
    rel = f'manuscript/chapters/{unit}.tex'
    r = subprocess.run(['git', '-C', str(REPO), 'diff', '--unified=0', base, 'HEAD', '--', rel],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return None, r.stderr.strip()
    cur = (MAN / 'chapters' / f'{unit}.tex').read_text(encoding='utf-8')
    pmap = para_of_lines(cur)
    paras = set()
    for m in re.finditer(r'^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@', r.stdout, re.M):
        start, length = int(m.group(1)), int(m.group(2) or 1)
        lines = range(start, start + max(length, 1))
        for ln in lines:
            p = pmap.get(ln)
            if p is None:                       # a deletion or a blank line: take the neighbour paragraph
                p = pmap.get(ln - 1) or pmap.get(ln + 1)
            if p:
                paras.add(p)
    return sorted(paras), None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('units', nargs='*')
    ap.add_argument('--all', action='store_true')
    a = ap.parse_args()
    units = sorted(p.stem for p in (EN / 'chapters').glob('*.tex')) if a.all else a.units
    if not units:
        ap.error('give units or --all')
    stale = 0
    for u in units:
        ep = EN / 'chapters' / f'{u}.tex'
        if not ep.exists():
            print(f'{u}: no English file'); continue
        m = re.match(r'%\s*translated-from:\s*([0-9a-f]{7,40})', ep.read_text(encoding='utf-8'))
        if not m:
            print(f'{u}: no translated-from header'); stale += 1; continue
        paras, err = changed_paragraphs(u, m.group(1))
        if err:
            print(f'{u}: cannot diff from {m.group(1)} ({err.splitlines()[0] if err else "?"})'); stale += 1; continue
        if paras:
            stale += 1
            print(f'{u}: {len(paras)} paragraph(s) changed since {m.group(1)[:7]}: {paras}')
        else:
            print(f'{u}: up to date with HEAD (base {m.group(1)[:7]})')
    sys.exit(1 if stale else 0)


if __name__ == '__main__':
    main()
