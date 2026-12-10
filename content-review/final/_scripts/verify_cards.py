"""Check each non-sure card verdict: the evidence quote is in that card's pack file, and the new
quote x is in the Mushaf text of each new place. Also: how often the quote occurs in the whole Mushaf."""
import json, glob, re, sys, os
sys.path.insert(0, 'content-review/_scripts')
from wafi_ayah_check import norm
Q = {}
for l in open('content-review/_ref/quran-uthmani.txt'):
    if l.count('|') < 2: continue
    s, a, t = l.rstrip('\n').split('|', 2); Q[(int(s), int(a))] = norm(t)
def nq(s): return norm(s).replace('ى', 'ي').replace('ة', 'ه').replace('ص', 'س') if s else ''
QN = {k: nq(v) for k, v in Q.items()}
pack = {}
for f in glob.glob('content-review/final/cards/*.md'):
    t = open(f).read()
    for m in re.finditer(r"id `([^`]+)`", t): pack[m.group(1)] = (f, nq(t))
rows = [json.loads(l) for f in sorted(glob.glob('content-review/final/out/cards_*.jsonl')) for l in open(f) if l.strip()]
for x in rows:
    if x['verdict'] in ('sure', 'letter_ok'): continue
    f, txt = pack[x['id']]
    ev = x.get('evidence', '')
    quotes = [q for q in re.split(r'[;:«»"]|\(|\)', ev.split(':', 1)[-1]) if len(nq(q).split()) >= 3]
    found = [q.strip()[:40] for q in quotes if nq(q.strip().rstrip('.…'))[:30] in txt]
    bad = []
    if x.get('q') and x.get('x'):
        parts = x['x'].split(' · ')
        for i, (s, a) in enumerate(x['q']):
            p = parts[i] if len(parts) == len(x['q']) else parts[0]
            if nq(p) not in QN.get((s, a), ''): bad.append(f'{s}:{a}')
    uniq = ''
    if x.get('x') and ' · ' not in x['x']:
        hits = [k for k, v in QN.items() if nq(x['x']) in v]
        uniq = f'mushaf hits {len(hits)}'
    print(x['id'], x['verdict'], '| evidence found' if found else '| EVIDENCE NOT FOUND', '| x not in ayah ' + ','.join(bad) if bad else '', uniq)
