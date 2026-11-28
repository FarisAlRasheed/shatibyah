"""Move four page-bottom footnotes from the last block on the Turath page to the block that holds the (١) mark."""
import json, glob, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *
FILES = sorted(glob.glob(P('data/commentaries/wafi/s*.json')))
books = {f: json.load(open(f)) for f in FILES}
B = {b['id']: b for d in books.values() for b in d['blocks']}
dec = decisions()
calls = lambda b: any('(١)' in t for t in b['text'])
for src, dst in [('b3', 'b1'), ('b111', 'b108'), ('b255', 'b253'), ('b670', 'b669')]:
    s, d = B[src], B[dst]
    if s.get('notes') and not calls(s) and calls(d) and not d.get('notes'):
        d['notes'] = [n for n in s['notes'] if n['mark'] == '١']
        s['notes'] = [n for n in s['notes'] if n['mark'] != '١']
        if not s['notes']: s.pop('notes')
        print('moved', src, '->', dst, d['notes'][0]['text'][:60])
ids = ['D-b1---P0', 'D-b1---notes', 'D-b3---notes', 'D-b108---P5', 'D-b108---notes', 'D-b111---notes', 'D-b253---P17', 'D-b253---b253', 'D-b255---b255', 'D-b669---b669', 'D-b670---b670']
for r in map(json.loads, open(P('content-review/findings.jsonl'))):
    if r['id'] in ids:
        decide(dec, r['id'], r['category'], 'fixed', 'The footnote (١) now sits with the block whose text holds the (١) mark. It had been attached to the last block on the same Turath page.')
for f, d in books.items():
    with open(f, 'w') as fh: fh.write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
save_decisions(dec)
