"""Re-apply Track C place and note fixes that were decided but never written (found 2026-11-28).

apply_C.py, apply_C2.py, apply_C3.py and apply_C4.py changed spans returned by span_for(), which come
from wafi_ayah_check's own copy of colors.json, then saved a different copy. The decisions were
recorded but the data kept the old places. This replays them in the original order on the saved
copy: apply_C, then C2, then C3, then the C4 note removals. Run apply_final.py after it.
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
src = open(os.path.join(os.path.dirname(__file__), 'apply_C.py')).read()
exec(src.split('ed, col = load(); dec = decisions()')[0])
import wafi_ayah_check as WA
def note_in(prop):
    m = re.search(r'note\s*[:=]\s*["«“]([^"»”]+)["»”]', prop)
    return m.group(1).strip() if m else None
ed, col = load(); WA.col = col['verses']; dec = decisions()
F = [x for x in json.load(open(P('content-review/viewer/findings.json'))) if x['track'] == 'C']
STAGES = [('Places set from al-Wafi', True), ('Places set from the explanations', True),
          ("Places set from Ibn al-Qasih's references", False)]
n_place = n_note = 0
for prefix, note_too in STAGES:
    for f in F:
        d = dec.get(f"{f['id']}~{f['category']}")
        if not d or d['status'] != 'fixed' or not d['note'].startswith(prefix): continue
        s, word = span_for(f); prop = list(dict.fromkeys(refs(f['proposed'])))
        if s is None or not prop: continue
        s['q'] = [list(r) for r in prop]; s['x'] = ' · '.join(ctx(r, word) for r in prop); n_place += 1
        nn = note_in(f['proposed'])
        if note_too and f['category'] == 'wrong-note' and nn and 'حيث وقع' not in nn: s['note'] = nn
for f in F:
    d = dec.get(f"{f['id']}~{f['category']}")
    if not d or d['status'] != 'fixed': continue
    s, word = span_for(f)
    if s is None: continue
    if 'says the ruling applies wherever' in d['note'] and 'حيث وقع' in d['note']:
        s['note'] = 'حيث وقع'; n_note += 1
    elif d['note'].startswith('«حيث وقع» removed'):
        m = re.search(r'The note is now «([^»]*)»', d['note'])
        if m: s['note'] = m.group(1)
        else: s.pop('note', None)
        n_note += 1
save(ed, col); print('places', n_place, 'notes', n_note)
