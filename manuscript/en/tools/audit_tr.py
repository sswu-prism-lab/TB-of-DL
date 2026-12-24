#!/usr/bin/env python3
"""Check an English chapter against its Korean source.

    python3 tools/audit_tr.py CH06            # one or more units
    python3 tools/audit_tr.py --all           # every file in en/chapters
    python3 tools/audit_tr.py CH06 --json out/audit-CH06.json

Run from anywhere; paths are resolved from this file (manuscript/en/tools).

Errors (exit code 1):
  * missing first line  "% translated-from: <commit> chapters/<unit>.tex"
  * Korean text outside \\korean{...}, or a \\mycmt left in the English file
  * different sequence of environments, sectioning commands, labels, citation keys,
    included graphics, footnotes, index entries or lettrines
  * a math span that differs (text inside \\text{...} etc. is ignored), or a different
    number of math spans. When the paragraphs are aligned the spans are compared as a
    multiset per paragraph (English word order may move a span within its paragraph);
    otherwise as one sequence. A bare $\\cdot$ between words is the Korean interpunct,
    not mathematics, and is left out (English writes "and", a comma or a slash there). So is a
    number followed by a Korean large-number unit ($25$만), which English writes out (250,000).
  * a different number of paragraphs (the translation is paragraph-aligned)
  * the shared macro block of en/main.tex differs from ../main.tex
Warnings:
  * references (\\refsec, \\refeq, ...) that differ as a multiset within a paragraph
  * numbers in prose that appear in the Korean paragraph but not in the English one
  * glossary terms whose English rendering is missing from the aligned English paragraph
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

EN = Path(__file__).resolve().parents[1]
MAN = EN.parent
HANGUL = re.compile(r'[\uac00-\ud7a3\u3131-\u318e]')

SECTIONING = re.compile(r'\\(part|chapter|section|subsection|subsubsection|paragraph)\*?(?=[\[{\s])')
LABEL = re.compile(r'\\(label|lab[a-z]+)\{([^{}]*)\}')
REF = re.compile(r'\\(ref\*?|eqref|pageref|ref[a-z]+|Refeq|hyperref)(\[[^\]]*\])?(\{[^{}]*\})?')
CITE = re.compile(r'\\(sidecite|cite|parencite|textcite|footcite|citeauthor\*?|nocite)(?:\[[^\]]*\])*\{([^{}]*)\}')
GRAPHICS = re.compile(r'\\includegraphics\s*(?:\[[^\]]*\])?\s*\{([^{}]*)\}')
FOOTNOTE = re.compile(r'\\(footnote|sidenote|marginnote)\b')
INDEX = re.compile(r'\\index\{')
LETTRINE = re.compile(r'\\lettrine\b')
ENV = re.compile(r'\\(begin|end)\{([^{}]*)\}')
TEXT_IN_MATH = re.compile(r'\\(text|textrm|textit|textbf|mbox|textnormal|textup|textsf|texttt|operatorname\*?)\s*\{')
NUM = re.compile(r'(?<![\w.])\d[\d,]*(?:\.\d+)?')


def strip_comments(text):
    """Drop comments. A line that holds only a comment disappears entirely (it must not
    turn into a blank line, or it would split a paragraph in two)."""
    out = []
    for line in text.split('\n'):
        if re.match(r'\s*%', line):
            continue
        i, buf = 0, []
        while i < len(line):
            c = line[i]
            if c == '\\' and i + 1 < len(line):
                buf.append(line[i:i + 2]); i += 2; continue
            if c == '%':
                break
            buf.append(c); i += 1
        out.append(''.join(buf))
    return '\n'.join(out)


def read_group(s, i):
    """s[i] == '{' -> (content, index after the matching '}')."""
    depth, j = 0, i
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2; continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError(f'unbalanced braces near: {s[i:i + 60]!r}')


def remove_groups(s, cmd_regex, keep=''):
    """Replace every \\cmd{...} (balanced) with `keep` (or drop it)."""
    out, pos = [], 0
    for m in cmd_regex.finditer(s):
        if m.start() < pos:
            continue
        j = m.end() - 1 if s[m.end() - 1] == '{' else s.find('{', m.end())
        if j < 0:
            continue
        _, k = read_group(s, j)
        out.append(s[pos:m.start()]); out.append(keep); pos = k
    out.append(s[pos:])
    return ''.join(out)


KOREAN_CMD = re.compile(r'\\korean\s*\{')
INDEX_CMD = re.compile(r'\\index\s*\{')
MYCMT = re.compile(r'\\mycmt\s*\{')   # author glosses; dropped in the English edition
GREEK_TEXT = {'ε': '\\varepsilon', 'δ': '\\delta', 'α': '\\alpha', 'λ': '\\lambda', 'σ': '\\sigma'}   # Unicode Greek letters in Korean running text


def math_spans(s):
    """Math spans in reading order: display environments, \\[..\\], \\(..\\) and $..$."""
    envs = r'(equation\*?|align\*?|gather\*?|multline\*?|flalign\*?|alignat\*?|eqnarray\*?)'
    spans = []
    for m in re.finditer(r'\\begin\{' + envs + r'\}(.*?)\\end\{\1\}', s, re.S):
        spans.append((m.start(), m.end(), m.group(2)))
    taken = [(a, b) for a, b, _ in spans]

    def free(i):
        return not any(a <= i < b for a, b in taken)
    for m in re.finditer(r'\\\[(.*?)\\\]|\\\((.*?)\\\)', s, re.S):
        if free(m.start()):
            spans.append((m.start(), m.end(), m.group(1) if m.group(1) is not None else m.group(2)))
    taken = [(a, b) for a, b, _ in spans]
    i = 0
    while i < len(s):
        c = s[i]
        if c == '\\':
            i += 2; continue
        if c == '$' and free(i):
            j = i + 1
            depth = 0   # a '$' inside braces (e.g. \text{$L$ times}) does not close the span
            while j < len(s):
                if s[j] == '\\':
                    j += 2; continue
                if s[j] == '{':
                    depth += 1
                elif s[j] == '}':
                    depth -= 1
                elif s[j] == '$' and depth <= 0:
                    break
                j += 1
            spans.append((i, j + 1, s[i + 1:j]))
            i = j + 1; continue
        i += 1
    spans.sort()
    return spans


def norm_math(m):
    # Korean percentage-point unit inside math ($0.9\%p$) is translated as words
    # ("$0.9$ percentage points", STYLE.md), so the unit is not part of the comparison
    m = re.sub(r'\\%p(?![A-Za-z])', '', m)
    # a Korean word set upright in math (\mathrm{데이터}) is translated (\mathrm{data}, STYLE.md);
    # Hangul groups and lowercase words of three or more letters become one placeholder on both sides
    m = re.sub(r'\\mathrm\s*\{([^{}]*)\}',
               lambda g: r'\mathrm{W}' if HANGUL.search(g.group(1)) or re.fullmatch(r'[a-z]{3,}', g.group(1))
               else g.group(0), m)
    # words inside math (\text{...}) are translated, and Korean postpositions split them around
    # the symbols differently from English word order (f\text{는 }x_k\text{에서 미분 가능} ->
    # f\text{ is differentiable at }x_k), so the groups are dropped, not just their contents
    m = remove_groups(m, TEXT_IN_MATH, keep='')
    m = remove_groups(m, KOREAN_CMD, keep='T')
    # a bare Korean word in math ($\mathrm{card}[칸]$) is translated as an upright word
    # ($\mathrm{card}[\mathrm{cell}]$), so both become the same placeholder
    m = re.sub(r'[\uac00-\ud7a3\u3131-\u318e]+', r'\\mathrm{W}', m)
    m = re.sub(r'\\(refeq|Refeq|refsec|refsubsec|refch|refthm|refdef|refprop|reflemma|refapx)\{[^{}]*\}', 'R', m)
    return re.sub(r'\s+', '', m)


def paragraphs(s):
    return [p for p in re.split(r'\n\s*\n', s) if p.strip()]


def plain_words(p):
    p = re.sub(r'\$[^$]*\$', ' ', p)
    p = re.sub(r'\\[a-zA-Z]+\*?', ' ', p)
    return p


def load_glossary():
    rows = []
    gp = EN / 'glossary.tsv'
    if not gp.exists():
        return rows
    lines = gp.read_text(encoding='utf-8').splitlines()
    head = lines[0].split('\t')
    for ln in lines[1:]:
        r = dict(zip(head, ln.split('\t')))
        if r.get('kind') not in ('term', '') or r.get('status') in ('contested', 'C'):
            continue
        ko = r['ko']
        if len(re.sub(r'[^\uac00-\ud7a3]', '', ko)) < 2 or '$' in ko:
            continue
        en = re.sub(r'\s*\([^)]*\)$', '', r['en']).replace('--', '-').lower()
        rows.append((ko, en))
    return rows


def en_has(term, text):
    t = text.lower().replace('--', '-').replace('–', '-')
    t = re.sub(r'\s+', ' ', t)
    forms = {term, term.replace('-', ' '), term.replace(' ', '-')}
    for f in forms:
        stem = re.escape(f)
        if re.search(r'(?<![a-z])' + stem + r'(s|es|d|ed)?(?![a-z])', t):
            return True
    return False


def shared_macros(path):
    txt = path.read_text(encoding='utf-8')
    if 'BEGIN SHARED MACROS' in txt:
        txt = txt.split('BEGIN SHARED MACROS', 1)[1].split('END SHARED MACROS', 1)[0]
    else:
        a = txt.index('% blackboard bold')
        b = txt.index('\\newcommand{\\opd}')
        txt = txt[a:txt.index('\n', b)]
    return [ln.strip() for ln in txt.splitlines() if ln.strip().startswith('\\newcommand')]


def audit(unit, glossary):
    kp, ep = MAN / 'chapters' / f'{unit}.tex', EN / 'chapters' / f'{unit}.tex'
    errors, warnings = [], []
    if not kp.exists():
        return {'unit': unit, 'errors': [f'no Korean source {kp}'], 'warnings': []}
    if not ep.exists():
        return {'unit': unit, 'errors': [f'no English file {ep}'], 'warnings': []}
    kraw, eraw = kp.read_text(encoding='utf-8'), ep.read_text(encoding='utf-8')
    first = eraw.split('\n', 1)[0]
    hm = re.fullmatch(r'%\s*translated-from:\s*([0-9a-f]{7,40})\s+chapters/(\S+)\.tex\s*', first)
    if not hm:
        errors.append('first line must be "% translated-from: <commit> chapters/<unit>.tex"')
    elif hm.group(2) != unit:
        errors.append(f'header names {hm.group(2)}, file is {unit}')
    k, e = strip_comments(kraw), strip_comments(eraw)

    # Korean residue
    e_nok = remove_groups(e, KOREAN_CMD)
    for n, line in enumerate(e_nok.split('\n'), 1):
        if HANGUL.search(line):
            errors.append(f'Korean text at English line ~{n}: {line.strip()[:80]}')
            if len([x for x in errors if x.startswith('Korean text')]) >= 15:
                errors.append('... (more Korean text omitted)'); break
    if '\\mycmt' in e:
        errors.append(f'\\mycmt left in English file ({e.count(chr(92) + "mycmt")}x)')

    def seq(rx, s, f=lambda m: m.group(0)):
        return [f(m) for m in rx.finditer(s)]
    checks = [
        ('environments', ENV, lambda m: f'{m.group(1)}:{m.group(2)}'),
        ('sectioning', SECTIONING, lambda m: m.group(1)),
        ('labels', LABEL, lambda m: f'{m.group(1)}{{{m.group(2)}}}'),
        ('citation keys', CITE, lambda m: ','.join(x.strip() for x in m.group(2).split(','))),
        ('graphics', GRAPHICS, lambda m: m.group(1).strip()),
        ('footnotes/margin notes', FOOTNOTE, lambda m: m.group(1)),
        ('index entries', INDEX, lambda m: 'index'),
        ('lettrines', LETTRINE, lambda m: 'lettrine'),
    ]
    for name, rx, f in checks:
        a, b = seq(rx, k, f), seq(rx, e, f)
        if a != b:
            i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            errors.append(f'{name} differ: Korean {len(a)}, English {len(b)}; first difference at #{i + 1}: '
                          f'{a[i] if i < len(a) else "-"} vs {b[i] if i < len(b) else "-"}')

    # paragraphs
    kpar, epar = paragraphs(k), paragraphs(e)
    if len(kpar) != len(epar):
        errors.append(f'paragraphs: Korean {len(kpar)}, English {len(epar)} (translation must stay paragraph-aligned)')

    # math (a bare \cdot between words is the Korean interpunct, not mathematics)
    def spans_of(t):
        t = remove_groups(t, MYCMT)   # math inside a dropped gloss (\mycmt{$k$-means}) has no English counterpart
        t = remove_groups(t, INDEX_CMD)   # an index key may gain math in English (\index{f-divergence@$f$-divergence})
        out = []
        for x in math_spans(t):
            m = norm_math(x[2])
            if m == '\\cdot':
                continue
            if (re.match(r'\s*[만억](?!큼|\s?되|\s?해도)', t[x[1]:x[1] + 4]) and re.fullmatch(r'[\d.,{}]+', m) and not m.startswith('0.')
                    and not re.search(r'분의\s*$', t[max(0, x[0] - 4):x[0]])):
                continue     # $25$만: English converts the Korean large-number unit (250,000); 만큼 ('as much as'), 만 되어도/만 해도, a value below 1 such as $0.0107$만 ('only') and the numerator of a fraction ($5$분의 $1$만, 'only a fifth') are not that unit
            if m.startswith('\\cdot') and m[5:] and not m[5].isalpha():
                m = m[5:]    # an interpunct fused with the math after it ($\cdot1/\sqrt L$)
            if m.endswith('\\cdot') and m[:-5].strip():
                m = m[:-5]   # ... or with the math before it ($\cdot\omega_0\cdot$ in a list of words)
            parts = m.split('\\cdot')
            if len(parts) > 1 and all(re.fullmatch(r'[A-Za-z]|\d+(?:[./]\d+)?', p) for p in parts):
                out.extend(parts)   # a list of symbols or numbers joined by interpuncts ($Q\cdot K\cdot V$ -> $Q$, $K$, and $V$; $1/2\cdot2/3$ -> $1/2$ and $2/3$)
                continue
            out.append(m)
        # a bare Unicode Greek letter in the Korean text (used in titles to keep PDF bookmarks clean);
        # pdflatex cannot set it, so English writes \texorpdfstring{$\varepsilon$}{epsilon}
        bare = t
        for x in sorted(math_spans(t), key=lambda x: -x[0]):
            bare = bare[:x[0]] + bare[x[1]:]
        out.extend(GREEK_TEXT[ch] for ch in bare if ch in GREEK_TEXT)
        return out
    km, em = spans_of(k), spans_of(e)
    if len(km) != len(em):
        errors.append(f'math spans: Korean {len(km)}, English {len(em)}')
    if len(kpar) == len(epar):
        nbad = 0
        for n, (kp_, ep_) in enumerate(zip(kpar, epar), 1):
            a, b = Counter(spans_of(kp_)), Counter(spans_of(ep_))
            if a != b:
                nbad += 1
                if nbad <= 10:
                    errors.append(f'paragraph {n}: math differs: Korean-only {[x[:50] for x in (a - b).elements()][:3]} / '
                                  f'English-only {[x[:50] for x in (b - a).elements()][:3]}')
        if nbad > 10:
            errors.append(f'... {nbad - 10} more paragraphs with math differences')
    else:
        bad = [(i, a, b) for i, (a, b) in enumerate(zip(km, em)) if a != b]
        for i, a, b in bad[:10]:
            errors.append(f'math span #{i + 1} differs: {a[:70]!r} vs {b[:70]!r}')
        if len(bad) > 10:
            errors.append(f'... {len(bad) - 10} more math differences')

    # macro drift
    if shared_macros(MAN / 'main.tex') != shared_macros(EN / 'main.tex'):
        errors.append('shared macro block of en/main.tex differs from ../main.tex')

    # paragraph-level warnings (only when aligned)
    term_misses = Counter()
    if len(kpar) == len(epar):
        for n, (kp_, ep_) in enumerate(zip(kpar, epar), 1):
            kr = Counter(re.sub(r'^\\Refeq', r'\\refeq', m.group(0)) for m in REF.finditer(kp_))
            er = Counter(re.sub(r'^\\Refeq', r'\\refeq', m.group(0)) for m in REF.finditer(ep_))
            if kr != er:
                warnings.append(f'paragraph {n}: references differ: {sorted((kr - er).elements())[:3]} / {sorted((er - kr).elements())[:3]}')
            kn = Counter(x.replace(',', '') for x in NUM.findall(plain_words(kp_)))
            en_ = Counter(x.replace(',', '') for x in NUM.findall(plain_words(ep_)))
            miss = kn - en_
            if miss:
                warnings.append(f'paragraph {n}: numbers missing in English: {sorted(miss.elements())[:6]}')
            if glossary and HANGUL.search(kp_):
                kw = ' ' + re.sub(r'\s+', ' ', plain_words(kp_))
                for ko, en in glossary:
                    if re.search(r'[\s(“‘"\'{\[~·]' + re.escape(ko), kw) and not en_has(en, ep_):
                        term_misses[(ko, en)] += 1
                        if term_misses[(ko, en)] == 1:
                            warnings.append(f'paragraph {n}: glossary "{ko}" -> "{en}" not found')
    return {'unit': unit, 'errors': errors, 'warnings': warnings,
            'counts': {'paragraphs': [len(kpar), len(epar)], 'math': [len(km), len(em)],
                       'labels': len(seq(LABEL, k)), 'citations': len(seq(CITE, k))},
            'base': hm.group(1) if hm else None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('units', nargs='*')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--json', type=Path)
    ap.add_argument('--no-glossary', action='store_true')
    ap.add_argument('--max-warnings', type=int, default=40)
    a = ap.parse_args()
    units = a.units or []
    if a.all:
        units = sorted(p.stem for p in (EN / 'chapters').glob('*.tex'))
    if not units:
        ap.error('give units (e.g. CH06) or --all')
    glossary = [] if a.no_glossary else load_glossary()
    results, failed = [], 0
    for u in units:
        r = audit(u, glossary)
        results.append(r)
        status = 'OK' if not r['errors'] else 'FAIL'
        failed += bool(r['errors'])
        print(f'{u}: {status}  errors={len(r["errors"])} warnings={len(r["warnings"])}  {r.get("counts", "")}')
        for x in r['errors']:
            print('   E', x)
        for x in r['warnings'][:a.max_warnings]:
            print('   w', x)
        if len(r['warnings']) > a.max_warnings:
            print(f'   w ... {len(r["warnings"]) - a.max_warnings} more warnings')
    if a.json:
        a.json.parent.mkdir(parents=True, exist_ok=True)
        a.json.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding='utf-8')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
