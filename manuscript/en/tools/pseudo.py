#!/usr/bin/env python3
"""Pseudo-translation for testing the English pipeline (build, web conversion, audit).

    python3 tools/pseudo.py CH06 --out /tmp/pseudo/chapters

Writes a copy of ../chapters/<unit>.tex in which every Hangul syllable is replaced by Latin
letters and \\mycmt{...} glosses are removed, with the translated-from header. Everything
else (math, labels, citations, figures, structure) stays byte-identical, so the result must
pass tools/audit_tr.py and build like a real translation. Never commit its output into
en/chapters.
"""
import argparse
import re
import subprocess
from pathlib import Path

EN = Path(__file__).resolve().parents[1]
MAN = EN.parent
INIT = ['g', 'k', 'n', 'd', 't', 'r', 'm', 'b', 'p', 's', 's', '', 'j', 'j', 'c', 'k', 't', 'p', 'h']
VOW = ['a', 'e', 'a', 'e', 'o', 'e', 'o', 'e', 'o', 'a', 'e', 'e', 'o', 'u', 'o', 'e', 'i', 'u', 'u', 'i', 'i']


def latin(ch):
    c = ord(ch) - 0xAC00
    if not 0 <= c < 11172:
        return 'x'
    return INIT[c // 588] + VOW[(c % 588) // 28] + ('n' if c % 28 in (4, 21) else '')


def drop_mycmt(s):
    out, i = [], 0
    while True:
        j = s.find('\\mycmt{', i)
        if j < 0:
            out.append(s[i:]); return ''.join(out)
        out.append(s[i:j])
        k, depth = j + len('\\mycmt'), 0
        while k < len(s):
            if s[k] == '{':
                depth += 1
            elif s[k] == '}':
                depth -= 1
                if depth == 0:
                    break
            k += 1
        i = k + 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('units', nargs='+')
    ap.add_argument('--out', type=Path, required=True)
    a = ap.parse_args()
    sha = subprocess.run(['git', '-C', str(MAN), 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip() or '0000000'
    a.out.mkdir(parents=True, exist_ok=True)
    for u in a.units:
        src = (MAN / 'chapters' / f'{u}.tex').read_text(encoding='utf-8')
        lines = []
        for line in drop_mycmt(src).split('\n'):
            if re.match(r'\s*%', line):          # comments stay as they are
                lines.append(line); continue
            lines.append(re.sub(r'[가-힣]', lambda m: latin(m.group(0)), line))
        body = '\n'.join(lines)
        body = re.sub(r'[ㄱ-ㆎ]', 'x', body)
        (a.out / f'{u}.tex').write_text(f'% translated-from: {sha} chapters/{u}.tex\n' + body, encoding='utf-8')
        print(f'{u}: pseudo-translation written to {a.out / (u + ".tex")}')


if __name__ == '__main__':
    main()
