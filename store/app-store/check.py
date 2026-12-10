"""Checks the App Store texts and screenshots against Apple's limits.

Run from the repo root:  python3 store/app-store/check.py
Limits (Apple, checked 2026-11-29): name and subtitle 30 characters, promotional text 170,
description 4000, keywords 100 bytes; screenshots PNG/JPEG, no alpha, exact sizes per set, 1-10 per set.
"""
import re, struct, sys, zlib
from pathlib import Path

HERE = Path(__file__).parent
LIMITS = {  # section heading -> (limit, unit)
    'Name': (30, 'chars'), 'Subtitle': (30, 'chars'), 'Promotional text': (170, 'chars'),
    'Description': (4000, 'chars'), 'Keywords': (100, 'bytes'),
}
SIZES = {
    'iphone-6.9': {(1320, 2868), (1290, 2796)},
    'iphone-6.3': {(1206, 2622), (1179, 2556)},
    'ipad-13': {(2064, 2752), (2048, 2732)},
}
problems = []


def blocks(md):
    """First fenced block under each '## heading'."""
    out = {}
    for sec in re.split(r'^## ', md, flags=re.M)[1:]:
        head = sec.split('\n', 1)[0].split(' (')[0].strip()
        m = re.search(r'```\n(.*?)\n```', sec, re.S)
        if m:
            out[head] = m.group(1)
    return out


for lang in ('ar', 'en'):
    texts = blocks((HERE / f'listing-{lang}.md').read_text())
    for head, (limit, unit) in LIMITS.items():
        t = texts.get(head)
        if t is None:
            problems.append(f'{lang}: missing {head}')
            continue
        n = len(t.encode()) if unit == 'bytes' else len(t)
        ok = n <= limit
        print(f'{"ok " if ok else "BAD"} {lang} {head}: {n}/{limit} {unit}')
        if not ok:
            problems.append(f'{lang} {head} is {n} {unit}, limit {limit}')
        if head == 'Keywords' and (', ' in t or ' ,' in t):
            problems.append(f'{lang} keywords: no spaces around commas')


def png_info(p):
    b = p.read_bytes()
    if b[:8] != b'\x89PNG\r\n\x1a\n':
        return None
    w, h, depth, ctype = struct.unpack('>IIBB', b[16:26])
    return w, h, ctype  # ctype 4 or 6 = has alpha


for name, sizes in SIZES.items():
    files = sorted((HERE / 'screenshots' / name).glob('*.png'))
    if not 1 <= len(files) <= 10:
        problems.append(f'{name}: {len(files)} screenshots, need 1-10')
    for f in files:
        w, h, ctype = png_info(f)
        ok = (w, h) in sizes and ctype not in (4, 6)
        print(f'{"ok " if ok else "BAD"} {name}/{f.name}: {w}x{h}{" alpha" if ctype in (4, 6) else ""}')
        if not ok:
            problems.append(f'{name}/{f.name}: {w}x{h} colour type {ctype}')

print('\n' + ('All checks passed.' if not problems else 'Problems:\n- ' + '\n- '.join(problems)))
sys.exit(1 if problems else 0)
