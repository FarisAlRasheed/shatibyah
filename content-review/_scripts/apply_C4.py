"""Last Track C pass (2026-11-28).
- Split words: join the last green piece of half a with the first green piece of half b when the pieces spell
  Gemini's full word.
- «حيث وقع» in the ياءات chapters (vv. 390–440) and on single-place examples: the poem lists exact places
  there, so the note is replaced with Gemini's exact note (or removed). No explanation says «حيث وقع» for these
  (checked in apply_C2).
"""
import json, re, sys, os, difflib
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *
from wafi_ayah_check import span_for, norm
ed, col = load(); dec = decisions(); V = {v['n']: v for v in ed['verses']}
sk = lambda t: re.sub(r'(.)\1+', r'\1', norm(t).replace(' ', ''))
stats = {}
def tally(k): stats[k] = stats.get(k, 0) + 1
NOTE_OK = {'C-170-b-G6', 'C-272-a-G0-2', 'C-385-a-G0-2'}
for f in [x for x in json.load(open(P('content-review/viewer/findings.json'))) if x['track'] == 'C']:
    key = f"{f['id']}~{f['category']}"
    if dec.get(key, {}).get('status') != 'ask': continue
    s, word = span_for(f); n = f['verse']
    if s is None: continue
    if f['category'] == 'wrong-join':
        m = re.findall(r'w\s*[:=]?\s*[«"“]([^»"”]+)[»"”]', f['proposed']) or re.findall(r'linking\s*«([^»]+)»', f['proposed'])
        if not m or 'حذف' in f['proposed']: continue
        w = m[0].strip()
        gs = sorted([x for x in col['verses'][str(n)] if x['k'] == 'g'], key=lambda x: (x['h'], x['s']))
        a = [x for x in gs if x['h'] == 'a']; b = [x for x in gs if x['h'] == 'b']
        if not a or not b: continue
        pair = (a[-1], b[0])
        joined = V[n]['a'][pair[0]['s']:pair[0]['e']] + V[n]['b'][pair[1]['s']:pair[1]['e']]
        if s not in pair: continue
        last_word = lambda t: t.split()[-1] if t.split() else t
        if difflib.SequenceMatcher(None, sk(last_word(V[n]['a'][pair[0]['s']:pair[0]['e']]) + V[n]['b'][pair[1]['s']:pair[1]['e']].split()[0]), sk(w)).ratio() >= 0.8:
            for x in pair: x['w'] = w
            decide(dec, f['id'], f['category'], 'fixed', f'The word split across the two halves is now joined as «{w}», so tapping either piece highlights the whole word.'); tally('join')
        continue
    if f['category'] == 'wrong-note' and 'حيث وقع' in (s.get('note') or ''):
        m = re.search(r'note\s*[:=]\s*["«“]([^"»”]*)["»”]', f['proposed'])
        if not m: continue
        new = m.group(1).strip()
        if 'حيث وقع' in new: continue
        if not (390 <= n <= 440 or f['id'] in NOTE_OK): continue
        if new: s['note'] = new
        else: s.pop('note', None)
        decide(dec, f['id'], f['category'], 'fixed', f"«حيث وقع» removed: the poem names exact places here." + (f" The note is now «{new}»." if new else '')); tally('note')
save(ed, col); save_decisions(dec); print(stats)
