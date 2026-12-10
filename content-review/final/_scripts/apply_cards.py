"""Apply the checked card verdicts (2026-12-10) to colors.json and log every change."""
import json, glob, re
COL = 'data/editions/qasim/colors.json'
col = json.load(open(COL))
M = {}
for k, sp in col['verses'].items():
    for s in sp: M[f"{k}{s['h']}{s['s']}"] = s
rows = {}
for f in sorted(glob.glob('content-review/final/out/cards_*.jsonl')):
    for l in open(f):
        if l.strip(): x = json.loads(l); rows[x['id']] = x
# my overrides after checking the evidence myself
KEEP = {'1044b19', '1103b17'}            # quoted phrase occurs once in the Mushaf: the place is certain
FORCE_BLANK = {'157b2', '157b22'}        # placed only by fitting a list by order
NOTE_ONLY = {'794a23': 'ثلاثة مواضع: الرعد (٢) وغافر'}  # places and quote were right, only the note was wrong
SURAH_NOTE = re.compile(r'^(في )?(سورة )?\S+$')       # a note that only repeats a surah name
log = []
for cid, x in rows.items():
    s = M[cid]; before = {k: s.get(k) for k in ('q', 'x', 'note', 'u')}
    v = x['verdict']
    if cid in KEEP or v in ('sure', 'letter_ok'):
        if cid not in FORCE_BLANK: continue
        v = 'blank'
    if cid in NOTE_ONLY:
        s['note'] = NOTE_ONLY[cid]
    elif v == 'blank':
        for k in ('q', 'x', 'note'): s.pop(k, None)
        s['u'] = 1
    elif v == 'fix':
        s['q'] = x['q']
        if x.get('x'): s['x'] = x['x']
        else: s.pop('x', None)
        note = x.get('note')
        if note and not SURAH_NOTE.match(note.replace('في سورة ', '')) : s['note'] = note
        else: s.pop('note', None)
    elif v == 'bad_quote':
        if x.get('x'): s['x'] = x['x']
        else: s.pop('x', None)
    log.append({'id': cid, 'verdict': v, 'before': before, 'after': {k: s.get(k) for k in ('q', 'x', 'note', 'u')}, 'evidence': x.get('evidence')})
open(COL, 'w').write(json.dumps(col, ensure_ascii=False, separators=(',', ':')))
json.dump(log, open('content-review/final/cards_applied.json', 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(Counter(r['verdict'] for r in log))
