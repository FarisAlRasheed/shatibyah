"""Track F: verse audio boundaries. Each new time was checked to sit inside a measured silence
(_ref/audio_pauses.json) and confirmed by transcribing the boundary with whisper (2026-11-27)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *
RJ = P('data/reciters/mahmud-haleem/reciter.json')
rec = json.load(open(RJ)); R = {v['n']: v for v in rec['verses']}
dec = decisions()
NOTE = {'includes-title': 'The clip no longer includes the spoken section title. The new time sits in the silence after (or before) the title.',
        'cut-end': 'The clip now runs to the end of the verse. It used to stop at a short breath inside the verse.',
        'cut-start': 'The clip now starts at the beginning of the verse. It used to start a word late.',
        'bleed-prev': 'The clip now starts after the previous verse ends. It used to begin with its last words.',
        'bleed-next': 'The clip now ends before the next verse begins.'}
for r in map(json.loads, open(P('content-review/findings.jsonl'))):
    if r['track'] != 'F': continue
    v = R[r['verse']]
    c = [float(t) for t in re.findall(r'\d+\.\d+|\d+', r['current'])][:2]
    p = [float(t) for t in re.findall(r'\d+\.\d+|\d+', r['proposed'])][:2]
    if abs(v['start'] - c[0]) < 0.02 and abs(v['end'] - c[1]) < 0.02:
        v['start'], v['end'] = p[0], p[1]
    elif not (abs(v['start'] - p[0]) < 0.02 and abs(v['end'] - p[1]) < 0.02):
        decide(dec, r['id'], r['category'], 'ask', 'The stored timing has changed since the review. Please check.'); continue
    decide(dec, r['id'], r['category'], 'fixed', f"{NOTE.get(r['category'], 'Timing fixed.')} Now {p[0]}s → {p[1]}s (was {c[0]}s → {c[1]}s).")
# No clip may overlap the next one in the same file.
for a, b in zip(rec['verses'], rec['verses'][1:]):
    if a['file'] == b['file'] and a['end'] > b['start'] + 0.01: print('OVERLAP', a['n'], a['end'], b['n'], b['start'])
with open(RJ, 'w') as f: f.write(json.dumps(rec, ensure_ascii=False, indent=2))
save_decisions(dec); print('ok')
