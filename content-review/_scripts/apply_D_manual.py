"""Apply content-review/_scripts/d_print_manual.py to the al-Wafi data and record the outcomes."""
import json, glob, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *
from d_print_manual import FIX, DROP, NO_CHANGE
FILES = sorted(glob.glob(P('data/commentaries/wafi/s*.json')))
books = {f: json.load(open(f)) for f in FILES}
blocks = [b for d in books.values() for b in d['blocks']]
B = {b['id']: b for b in blocks}
dec = decisions()
rows = [json.loads(l) for l in open(P('content-review/findings.jsonl'))]
cats = {}
for r in rows:
    if r['track'] == 'D': cats.setdefault(r['id'], set()).add(r['category'])
def near(fid):
    bid = fid.split('-')[1]
    if bid in B: return [B[bid]]
    n = int(''.join(c for c in bid if c.isdigit()))
    return [b for b in blocks if b.get('from') and b['from'] - 3 <= n <= (b.get('to') or b['from']) + 3]
def mark(fid, status, note):
    for c in cats.get(fid, []):
        k = f'{fid}~{c}'
        if dec.get(k, {}).get('status') == 'ask': decide(dec, fid, c, status, note)
bad = []
for fid, reps in FIX.items():
    cand = near(fid); ok = True
    for rep in reps:
        if rep[0] == '*':
            _, old, new = rep; hit = False
            for b in cand:
                for i, t in enumerate(b['text']):
                    if old in t: b['text'][i] = t.replace(old, new); hit = True
            ok = ok and (hit or any(new in t for b in cand for t in b['text']))
            continue
        old, new = rep
        where = [(b, i) for b in cand for i, t in enumerate(b['text']) if t.count(old) == 1]
        if len(where) == 1:
            b, i = where[0]; b['text'][i] = b['text'][i].replace(old, new)
        elif not any(new in t for b in cand for t in b['text']):
            ok = False
    if ok: mark(fid, 'fixed', 'Checked against the printed al-Wafi: fixed to match the book.')
    else: bad.append(fid)
for fid in DROP: mark(fid, 'dropped', 'Checked against the printed al-Wafi: the app already matches the book.')
for fid in NO_CHANGE: mark(fid, 'dropped', 'Nothing to change: there is no paragraph break here (or it is harmless), and the wording matches the printed book.')
for fn, d in books.items():
    with open(fn, 'w') as fh: fh.write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
save_decisions(dec); print('not applied:', bad)
