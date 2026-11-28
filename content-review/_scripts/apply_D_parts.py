"""Remaining al-Wafi 'parts' findings: which verse(s) each commentary piece explains.

Applied when Gemini gives a plain piece → verses assignment inside the block's verse range.
Proposals that split a piece, or that aren't clear, stay with the user. Piece text is never
changed, so saved highlights stay anchored.
"""
import json, glob, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *
FILES = sorted(glob.glob(P('data/commentaries/wafi/s*.json')))
books = {f: json.load(open(f)) for f in FILES}
B = {b['id']: b for d in books.values() for b in d['blocks']}
dec = decisions(); stats = {}
def tally(k): stats[k] = stats.get(k, 0) + 1
for f in json.load(open(P('content-review/viewer/findings.json'))):
    if f['track'] != 'D' or f['category'] != 'wrong-parts': continue
    key = f"{f['id']}~{f['category']}"
    st = dec.get(key, {})
    if not (st.get('status') == 'ask' or st.get('note', '').startswith('Pieces now point')): continue
    b = B.get(f['id'].split('-')[1]); prop = (f['proposed'] or '').replace('`', '')
    if not b or not b.get('parts') or re.search(r'تقسيم|split|بفصل|فصل P|divide', prop, re.I):
        tally('ask'); continue
    pairs = {}
    for grp, lst in re.findall(r'((?:P\d+(?:\s*[-–]\s*P?\d+)?\s*(?:,|،|and|و|\s)\s*)*P\d+(?:\s*[-–]\s*P?\d+)?)[^\[\]P]{0,25}?\[([^\]]+)\]', prop):
        for a, b2 in re.findall(r'P(\d+)(?:\s*[-–]\s*P?(\d+))?', grp):
            for k in range(int(a), int(b2 or a) + 1): pairs.setdefault(k, lst)
    if not pairs:
        m = re.fullmatch(r'\s*(?:parts\s*:\s*)?\[([^\]]+)\]\s*', prop)
        k = re.search(r'P(\d+)', f['item'] or '') or re.search(r'P(\d+)', f['id'])
        if m and k: pairs[int(k.group(1))] = m.group(1)
    ok = bool(pairs)
    plan = {}
    for k, lst in pairs.items():
        vs = [int(x) for x in re.findall(r'\d+', lst)]
        if not vs or k >= len(b['text']) or not all(b['from'] <= v <= b['to'] for v in vs): ok = False; break
        plan[k] = vs
    if not ok: tally('ask'); continue
    for k, vs in plan.items():
        for v, lst in b['parts'].items():
            if k in lst: lst.remove(k)
        for v in vs:
            l = b['parts'].setdefault(str(v), []); l.append(k); l.sort()
    decide(dec, f['id'], f['category'], 'fixed', 'Pieces now point to the verses they explain: ' + '; '.join(f"P{k} → {', '.join(map(str, vs))}" for k, vs in plan.items()) + '.')
    tally('fixed')
for fn, d in books.items():
    with open(fn, 'w') as fh: fh.write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
save_decisions(dec); print(stats)
