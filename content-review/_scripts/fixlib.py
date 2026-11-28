"""Shared helpers for applying reviewed content-review fixes.

Text edits keep the colour spans in colors.json aligned. Each span's start and end are
remapped through a character diff of the old and new half-verse. Every decision (fixed,
dropped, ask, already) is recorded in content-review/decisions.json, and the review page
shows them from there.
"""
import json, os, difflib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = lambda *a: os.path.join(ROOT, *a)
ED = P('data/editions/qasim/edition.json')
COL = P('data/editions/qasim/colors.json')
DEC = P('content-review/decisions.json')


def load():
    ed = json.load(open(ED)); col = json.load(open(COL))
    return ed, col


def save(ed, col):
    with open(ED, 'w') as f: f.write(json.dumps(ed, ensure_ascii=False, indent=2))
    with open(COL, 'w') as f: f.write(json.dumps(col, ensure_ascii=False, separators=(',', ':')))


def remap(old, new):
    """Map each offset 0..len(old) in old to an offset in new."""
    m = [0] * (len(old) + 1)
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        for k in range(i1, i2 + 1):
            if tag == 'equal': m[k] = j1 + (k - i1)
            elif k == i1: m[k] = j1
            elif k == i2: m[k] = j2
            else: m[k] = j1 + min(j2 - j1, k - i1)
    return m


def edit_half(ed, col, n, old, new):
    """Replace `old` with `new` in verse n (whichever half holds it, exactly once) and remap spans."""
    v = next(x for x in ed['verses'] if x['n'] == n)
    hits = [h for h in 'ab' if old in v[h]]
    if not hits and any(new in v[h] for h in 'ab'):
        return None  # already applied (scripts can be re-run)
    if len(hits) != 1 or v[hits[0]].count(old) != 1:
        raise ValueError(f'{n}: «{old}» found {sum(v[h].count(old) for h in "ab")} times')
    h = hits[0]; before = v[h]; after = before.replace(old, new)
    m = remap(before, after)
    for s in col['verses'].get(str(n), []):
        if s['h'] == h: s['s'], s['e'] = m[s['s']], m[s['e']]
    v[h] = after
    return h


def decisions():
    return json.load(open(DEC)) if os.path.exists(DEC) else {}


def decide(dec, fid, category, status, note):
    """status: fixed | dropped | ask | already"""
    dec[f'{fid}~{category}'] = {'status': status, 'note': note}


def save_decisions(dec):
    with open(DEC, 'w') as f:
        f.write(json.dumps(dec, ensure_ascii=False, indent=1, sort_keys=True))
