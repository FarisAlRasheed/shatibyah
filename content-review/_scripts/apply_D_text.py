"""Track D text findings: fix only clear typos.

1. Poem quotes: when the commentary quotes a Shatibiyyah line and Gemini's correction matches our
   verified poem text (while the current wording doesn't), apply it.
2. Small typos listed by hand in TYPOS after reading each one (a few letters, meaning not changed).
Everything else goes to the user.
"""
import json, glob, re, sys, os, difflib
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *
from wafi_ayah_check import norm

FILES = sorted(glob.glob(P('data/commentaries/wafi/s*.json')))
books = {f: json.load(open(f)) for f in FILES}
B = {b['id']: b for d in books.values() for b in d['blocks']}
ed = {v['n']: v for v in json.load(open(ED))['verses']}
dec = decisions()
items = [x for x in json.load(open(P('content-review/viewer/findings.json'))) if x['track'] == 'D']
TYPOS = json.load(open(P('content-review/_scripts/d_typos.json'))) if os.path.exists(P('content-review/_scripts/d_typos.json')) else {}

def poem_norm(b):
    lo = (b.get('from') or 1) - 2; hi = (b.get('to') or b.get('from') or 1) + 2
    return ' ' + ' '.join(norm(ed[n]['a'] + ' ' + ed[n]['b']) for n in range(max(1, lo), min(1173, hi) + 1)) + ' '

def piece_for(b, cur):
    c = norm(cur)
    for i, t in enumerate(b['text']):
        if c and c in norm(t): return i
    return None

def changed(a, b):
    sm = difflib.SequenceMatcher(None, a.split(), b.split())
    return [(' '.join(a.split()[i1:i2]), ' '.join(b.split()[j1:j2])) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal']

stats = {}
def tally(k): stats[k] = stats.get(k, 0) + 1
pending = []
for f in items:
    key = f"{f['id']}~{f['category']}"
    if key in dec: continue
    b = B.get(f['id'].split('-')[1]); cur, prop = f['current'] or '', f['proposed'] or ''
    if not b:
        decide(dec, f['id'], f['category'], 'ask', 'Please check.'); tally('noblock'); continue
    if key in TYPOS:
        t = TYPOS[key]
        if t['action'] == 'fix':
            clean = lambda s: re.sub(r'`?P\d+`?\s*(\[[^\]]*\])?\s*:', ' ', s.replace('*', '')).replace('«', ' ').replace('»', ' ').replace('|', ' ')
            A, Bw = clean(cur).split(), clean(prop).split()
            sm = difflib.SequenceMatcher(None, A, Bw, autojunk=False)
            ok_all, any_change = True, False
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == 'equal': continue
                for ctx in (1, 2, 0):
                    old = ' '.join(A[max(0, i1 - ctx):i2 + ctx]); new = ' '.join(A[max(0, i1 - ctx):i1] + Bw[j1:j2] + A[i2:i2 + ctx])
                    if not old.strip(): continue
                    where = [k for k, x in enumerate(b['text']) if x.count(old) == 1]
                    if len(where) == 1:
                        b['text'][where[0]] = b['text'][where[0]].replace(old, new); any_change = True; break
                    if any(new in x for x in b['text']) and not any(old in x for x in b['text']):
                        any_change = True; break  # already applied
                else:
                    ok_all = False
            hit = ok_all and any_change
            decide(dec, f['id'], f['category'], 'fixed' if hit else 'ask', t['note'] if hit else 'Could not find the text to change. Please check.')
            tally('typo' if hit else 'typo-miss')
        else:
            decide(dec, f['id'], f['category'], t['action'], t['note']); tally(t['action'])
        continue
    # Poem quotes: Gemini's version matches our verified verse text and the current one doesn't.
    pn = poem_norm(b)
    ch = changed(norm(cur), norm(prop))
    i = piece_for(b, cur)
    if i is not None and ch and all(n for o, n in ch):
        ok = True
        for o, n in ch:
            ctxp = norm(prop); k = ctxp.find(n)
            win = ctxp[max(0, k - 12):k + len(n) + 12].strip()
            words = win.split()
            if not (f' {n} ' in pn and any(' '.join(words[j:j + 3]) in pn for j in range(max(0, len(words) - 2)) if n in ' '.join(words[j:j + 3]))):
                ok = False
        if ok and f' {norm(cur)} ' not in pn:
            # Apply on the raw text: swap each changed word, using its first raw occurrence in the piece.
            raw = b['text'][i]; good = True
            for o, n in changed(cur, prop):
                if o and raw.count(o) == 1: raw = raw.replace(o, n)
                else: good = False
            if good:
                b['text'][i] = raw
                decide(dec, f['id'], f['category'], 'fixed', 'The quoted Shatibiyyah words now match the poem text (checked against qasim.pdf).'); tally('poem'); continue
    pending.append(f)

for f in pending:
    decide(dec, f['id'], f['category'], 'ask', f"Wording change in al-Wafi: «{(f['current'] or '')[:140]}» → «{(f['proposed'] or '')[:160]}». We don't have the printed book to confirm it. Please decide.")
    tally('ask')
for fn, d in books.items():
    with open(fn, 'w') as fh: fh.write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
save_decisions(dec)
print(stats)
json.dump([{'key': f"{f['id']}~{f['category']}", 'cur': f['current'], 'prop': f['proposed'], 'why': f['reasoning'][:300]} for f in pending],
          open(P('content-review/out/d_pending.json'), 'w'), ensure_ascii=False, indent=1)
