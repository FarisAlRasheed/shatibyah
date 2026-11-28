"""Last al-Wafi pass (2026-11-28): small punctuation slips, sentence-splitting breaks, and verse assignments.
Pieces are never split or merged (saved highlights stay anchored). Where Gemini wanted a piece split between
two verses, the piece is linked to both."""
import json, glob, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *
FILES = sorted(glob.glob(P('data/commentaries/wafi/s*.json'))); books = {f: json.load(open(f)) for f in FILES}
blocks = [b for d in books.values() for b in d['blocks']]; B = {b['id']: b for b in blocks}
dec = decisions(); rows = [json.loads(l) for l in open(P('content-review/findings.jsonl'))]
def mark(fid, st, note):
    for r in rows:
        if r['id'] == fid and dec.get(f"{r['id']}~{r['category']}", {}).get('status') == 'ask': decide(dec, fid, r['category'], st, note)
def rep(bid, old, new):
    for i, t in enumerate(B[bid]['text']):
        if t.count(old) == 1: B[bid]['text'][i] = t.replace(old, new); return True
    return False
def unbreak(bid, *ks):
    br = B[bid].setdefault('breaks', []); done = [k for k in ks if k in br]
    for k in done: br.remove(k)
    return done
def assign(bid, piece, verses, add=False):
    b = B[bid]; parts = b.setdefault('parts', {})
    vs = [v for v in verses if b['from'] <= v <= b['to']]
    if not vs: return False
    if not add:
        for v, l in parts.items():
            if piece in l: l.remove(piece)
    for v in vs:
        l = parts.setdefault(str(v), [])
        if piece not in l: l.append(piece); l.sort()
    return True
def block_with(n, snippet):
    for b in blocks:
        if b.get('from') and b['from'] - 2 <= n <= (b.get('to') or b['from']) + 2:
            for i, t in enumerate(b['text']):
                if snippet in t: return b['id'], i
    return None, None
PUNCT = 'Fixed a small punctuation slip from the Turath text.'
if rep('b262', '(الضير) الضر ..', '(الضير) الضر.'): mark('D-b262---P16', 'fixed', PUNCT)
if rep('b274', 'عقله؟.', 'عقله؟'): mark('D-b274---P21', 'fixed', PUNCT)
if rep('b295', 'عن واو پ لأنه', 'عن واو؛ لأنه'): mark('D-b295---P17', 'fixed', 'Replaced a stray «پ» with «؛».')
if rep('b343', 'من ترقيق: الراء حرف', 'من ترقيق الراء: حرف'): mark('D-b343---P40', 'fixed', PUNCT)
BRK = 'Removed a paragraph break that cut a sentence or list in two. The text now runs on as in the printed book.'
for fid, bid, ks in [('D-b41---breaks', 'b41', [3]), ('D-b48---breaks', 'b48', [7]), ('D-b64---P6', 'b64', [6]), ('D-b158---breaks', 'b158', [1]),
                     ('D-b361---b361', 'b361', [10]), ('D-b321---b321', 'b321', [2, 11, 26])]:
    if unbreak(bid, *ks): mark(fid, 'fixed', BRK)
    else: mark(fid, 'already', 'There is no paragraph break here now.')
t = B['b131']['text']
if t[1].rstrip().endswith('والقصر.'): t[1] = t[1].rstrip()[:-1] + '،'
unbreak('b131', 2); mark('D-b131---P2', 'fixed', BRK); mark('D-b131---breaks', 'fixed', BRK)
mark('D-b139---breaks', 'dropped', 'The break is at a real sentence end («وما عدا هذا الموضع …» starts a new sentence). Kept.')
PARTS = 'Pieces now point to the verses they explain.'
BOTH = 'Gemini wanted to split this piece between two verses. To keep saved highlights in place the piece isn\'t split; it is linked to both verses instead.'
for fid, bid, piece, vs, add, note in [
    ('D-b100---P22', 'b100', 22, [101], False, PARTS), ('D-b179---P0', 'b179', 0, [179, 180], False, PARTS),
    ('D-b209---P31', 'b209', 31, [212], True, BOTH), ('D-b255---P10', 'b255', 10, [257, 258], False, PARTS),
    ('D-b259---P15', 'b259', 15, [260, 261], False, PARTS), ('D-b447---P8', 'b447', 8, [447], False, PARTS),
    ('D-b526---P40', 'b526', 40, [527, 528, 529, 530, 533], False, PARTS), ('D-b641---P4', 'b641', 4, [642], True, BOTH),
    ('D-b830---P2-parts', 'b830', 2, [830, 831], False, BOTH), ('D-b893---P4-parts', 'b893', 4, [893, 894], False, BOTH)]:
    if bid in B and piece < len(B[bid]['text']) and assign(bid, piece, vs, add): mark(fid, 'fixed', note)
if 'b179' in B: assign('b179', 17, [180, 181]); assign('b179', 18, [180, 181])
if 'b166' in B:
    for k in range(4, 10):
        if k < len(B['b166']['text']): assign('b166', k, [166, 167])
    mark('D-b166---b166-parts', 'fixed', PARTS)
if 'b339' in B:
    for v, l in B['b339'].get('parts', {}).items():
        if 67 in l: l.remove(67)
    mark('D-b339---P67', 'fixed', 'P67 is part of the four-part summary (P64–P67), now all unassigned like the rest of it.')
for fid, n, snip, vs in [('D-425---P4', 424, 'ذلِكَ ما كُنَّا نَبْغِ', [424, 425]), ('D-754---P8', 754, 'و(علا) جمع عليا تمييز', [753]),
                          ('D-790---P23', 790, 'غير أن نافعا خالف أصله في النمل والعنكبوت', [790, 791, 792]), ('D-790---P27', 790, 'الأول: النمل فاستفهم فيها في الأول', [790])]:
    bid, i = block_with(n, snip)
    if bid and assign(bid, i, vs): mark(fid, 'fixed', PARTS)
for fid in ['D-b623---P4', 'D-b841---P3-parts', 'D-b854---P2-parts', 'D-b858---P3-parts', 'D-b912---P3-parts', 'D-b920---P2-parts']:
    mark(fid, 'dropped', 'These pieces already point to both verses. Splitting them would move saved highlights, so they stay as they are.')
mark('D-740---P9', 'dropped', 'Only moves «وقوله:» to the next piece. It reads the same in the app.')
for fn, d in books.items(): open(fn, 'w').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
save_decisions(dec)
left = [x['id'] for x in json.load(open(P('content-review/viewer/findings.json'))) if x['track'] == 'D' and dec[f"{x['id']}~{x['category']}"]['status'] == 'ask']
print(len(left), left)
