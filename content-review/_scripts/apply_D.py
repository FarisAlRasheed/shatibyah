"""Track D (al-Wafi commentary): structural clean-up agreed with the user on 2026-11-27.

Piece numbering never changes, so highlights saved in the app stay anchored. What it does:
- removes the stray Shamela '*' marks (everywhere);
- removes paragraph breaks Gemini flagged, but only where the piece before doesn't end a sentence;
- removes stray sentence-final periods Gemini flagged where the next piece continues the sentence;
- removes leaked Mushaf ayah numbers like (١٢) where the block has no footnote with that mark;
- moves pieces between verses (parts) where Gemini gives one clear assignment inside the block.
Text typos are handled in apply_D_text.py.
"""
import json, glob, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *

FILES = sorted(glob.glob(P('data/commentaries/wafi/s*.json')))
books = {f: json.load(open(f)) for f in FILES}
B = {b['id']: b for d in books.values() for b in d['blocks']}
dec = decisions()
items = [x for x in json.load(open(P('content-review/viewer/findings.json'))) if x['track'] == 'D']
AR = '٠١٢٣٤٥٦٧٨٩'
def block_of(f): return B.get(f['id'].split('-')[1])
stats = {}
def tally(k): stats[k] = stats.get(k, 0) + 1

# 1. Stray '*' everywhere.
star = 0
for b in B.values():
    for i, t in enumerate(b['text']):
        if '*' in t:
            star += t.count('*')
            t = re.sub(r'\s*\*', '', t)
            b['text'][i] = re.sub(r'  +', ' ', t)
print('removed *', star)

ENDS = ('.', '؟', '!', '»', '.)', '."')
def sentence_ends(t): return t.rstrip().endswith(ENDS)

for f in items:
    key = f"{f['id']}~{f['category']}"
    if key in dec: continue
    b = block_of(f); g = f['group'] or ''; cat = f['category']
    blob = (f['current'] or '') + ' ' + (f['proposed'] or '')
    if g == 'GRP-D-SHAMELA-ASTERISK-ARTIFACTS' or ('*' in (f['current'] or '') and ('النجم' in f['proposed'] or '*' in f['proposed'] and 'حذف' in f['proposed'])):
        if g == 'GRP-D-SHAMELA-ASTERISK-ARTIFACTS':
            decide(dec, f['id'], cat, 'fixed', 'Removed the stray * marks (all of them, across the whole commentary).'); tally('star'); continue
    if b is None:
        continue
    if cat == 'garbage' and g not in ('GRP-D-INLINE-AYAH-NUMBERS', 'GRP-D-FOOTNOTE-MISATTRIBUTED-BLOCK'):
        ks = sorted({int(k) for k in re.findall(r'P(\d+)', blob)})
        brk = b.setdefault('breaks', [])
        periods, removed, kept = [], [], []
        if re.search(r'النقطة|period', f['proposed'], re.I):
            words = [w.strip().rstrip('.').strip() for w in re.findall(r'(?:بعد|after)\s*«([^»]+)»', f['proposed'])]
            def target(k):
                t = b['text'][k].rstrip()
                if not t.endswith('.') or t.endswith('..'): return False
                if words: return any(w and t[:-1].rstrip().endswith(w) for w in words)
                return len(ks) == 2 and ks[1] == ks[0] + 1 and k == ks[0]
            for k in ks:
                if k + 1 < len(b['text']) and k + 1 in ks and target(k):
                    b['text'][k] = b['text'][k].rstrip()[:-1]; periods.append(k)
                    if k + 1 in brk: brk.remove(k + 1)
        for k in ks:
            if k > 0 and k - 1 in ks and k in brk:
                if not sentence_ends(b['text'][k - 1]): brk.remove(k); removed.append(k)
                else: kept.append(k)
        if periods or removed:
            msg = []
            if periods: msg.append(f"Removed the stray period at the end of P{', P'.join(map(str, periods))}.")
            if removed: msg.append(f"Removed the false paragraph break before P{', P'.join(map(str, removed))}: the text runs on.")
            if kept: msg.append(f"Kept the break before P{', P'.join(map(str, kept))}, where the sentence ends.")
            decide(dec, f['id'], cat, 'fixed', ' '.join(msg)); tally('break')
        elif ks and not kept and not any(k in brk for k in ks if k - 1 in ks):
            decide(dec, f['id'], cat, 'already', 'There is no paragraph break between these pieces, so they already read as one paragraph. Piece numbering is kept so saved highlights stay in place.'); tally('break-none')
        else:
            decide(dec, f['id'], cat, 'ask', 'Gemini wants to merge or split pieces here, but the sentence looks complete or the place is unclear. Please check.'); tally('break-ask')
        continue
    if g == 'GRP-D-INLINE-AYAH-NUMBERS':
        marks = {n['mark'] for n in (b.get('notes') or [])}
        hit = False
        for i, t in enumerate(b['text']):
            for m in re.findall(rf'\s?\(([{AR}]+)\)', t):
                if m not in marks and f'({m})' in (f['current'] or '') and f'({m})' not in (f['proposed'] or ''):
                    b['text'][i] = re.sub(rf'\s?\({m}\)', '', t, count=1); t = b['text'][i]; hit = True
        decide(dec, f['id'], cat, 'fixed' if hit else 'ask',
               'Removed the leaked Mushaf ayah number, which isn\'t a footnote in this block.' if hit else 'This number may be a footnote mark. Please check.')
        tally('ayahnum' if hit else 'ayahnum-ask'); continue
    if cat == 'wrong-parts':
        m = re.findall(r'(?:Assign|Tag)\s+P(\d+)\s+(?:to|as)\s*\[([^\]]+)\]', f['proposed'])
        un = re.findall(r'P(\d+)\s+as\s+UNASSIGNED', f['proposed'])
        parts = b.get('parts')
        if parts and (len(m) == 1 and not un or (un and not m and len(un) == 1)):
            if m:
                k = int(m[0][0]); vs = [int(x) for x in re.findall(r'\d+', m[0][1])]
                if not all(b['from'] <= v <= b['to'] for v in vs) or k >= len(b['text']):
                    decide(dec, f['id'], cat, 'ask', 'The proposed verses fall outside this block. Please check.'); tally('parts-ask'); continue
            else:
                k = int(un[0]); vs = []
            for v, lst in parts.items():
                if k in lst: lst.remove(k)
            for v in vs:
                lst = parts.setdefault(str(v), []); lst.append(k); lst.sort()
            decide(dec, f['id'], cat, 'fixed', f"P{k} now belongs to {'verses ' + ', '.join(map(str, vs)) if vs else 'no single verse (general explanation)'}."); tally('parts')
        else:
            decide(dec, f['id'], cat, 'ask', 'Gemini proposes a larger re-alignment of this block\'s pieces. Please check.'); tally('parts-ask')
        continue

for f, d in books.items():
    with open(f, 'w') as fh: fh.write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
save_decisions(dec)
print(stats)
