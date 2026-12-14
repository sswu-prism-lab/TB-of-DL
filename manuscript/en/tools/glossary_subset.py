#!/usr/bin/env python3
"""The part of the glossary that a chapter needs, most frequent first.

    python3 tools/glossary_subset.py CH06            # TSV on stdout
    python3 tools/glossary_subset.py CH06 --md       # Markdown table

Reads ../chapters/<unit>.tex (Korean) and en/glossary.tsv. A term is listed when its Korean
form occurs in the chapter (at a word start; particles may follow). Context rules (kind=rule)
are listed whenever their Korean word occurs.
"""
import argparse
import re
from pathlib import Path

EN = Path(__file__).resolve().parents[1]
MAN = EN.parent


def plain(tex):
    tex = re.sub(r'(?m)^\s*%.*$', '', tex)
    tex = re.sub(r'(?<!\\)%.*', '', tex)
    tex = re.sub(r'\$[^$]*\$', ' ', tex)
    tex = re.sub(r'\\(mycmt|sidecite|cite|label|lab\w+|ref\w*)\{[^{}]*\}', ' ', tex)
    tex = re.sub(r'\\[a-zA-Z]+\*?(\[[^\]]*\])?', ' ', tex)
    return ' ' + re.sub(r'[{}~()\[\]`\'".,;:!?]', ' ', tex) + ' '


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('unit')
    ap.add_argument('--md', action='store_true')
    a = ap.parse_args()
    text = re.sub(r'\s+', ' ', plain((MAN / 'chapters' / f'{a.unit}.tex').read_text(encoding='utf-8')))
    lines = (EN / 'glossary.tsv').read_text(encoding='utf-8').splitlines()
    head = lines[0].split('\t')
    rows = []
    for ln in lines[1:]:
        r = dict(zip(head, ln.split('\t')))
        keys = r['ko'].split('/')
        n = sum(text.count(' ' + k) for k in keys if k)
        if n:
            rows.append((r['kind'] == 'rule', -n, r['ko'], r['en'], r['status'], r.get('note', '')))
    rows.sort()
    if a.md:
        print('| 한국어 | English | 횟수 | 상태 | 비고 |\n|---|---|---:|---|---|')
        for _, n, ko, en, st, note in rows:
            print(f'| {ko} | {en} | {-n} | {st} | {note} |')
    else:
        print('ko\ten\tcount\tstatus\tnote')
        for _, n, ko, en, st, note in rows:
            print(f'{ko}\t{en}\t{-n}\t{st}\t{note}')


if __name__ == '__main__':
    main()
