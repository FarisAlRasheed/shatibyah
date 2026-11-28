"""Settle al-Wafi wording findings against the printed book.

Sources: sources/wafi-print.pdf (Turath's scan of the printed al-Wafi) and its OCR in
sources/wafi-print-ocr/pNNN.txt (macOS Vision). PDF page = printed page.

For each word Gemini changes, compare «2 words + old + 2 words» with «2 words + new + 2 words»
against the printed text around the block's page:
- new clearly matches print, old doesn't → fixed (applied)
- old clearly matches print → dropped (the stored text matches the printed book)
- otherwise → stays with the user
"""
import json, glob, re, sys, os, difflib
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *
from wafi_ayah_check import norm

OCR = {int(re.search(r'p(\d+)', f).group(1)): norm(open(f).read()).split() for f in glob.glob(P('sources/wafi-print-ocr/p*.txt'))}
FILES = sorted(glob.glob(P('data/commentaries/wafi/s*.json')))
books = {f: json.load(open(f)) for f in FILES}
B = {b['id']: b for d in books.values() for b in d['blocks']}
dec = decisions()
items = [x for x in json.load(open(P('content-review/viewer/findings.json'))) if x['track'] == 'D']
TEXTCATS = {'fidelity-source', 'contradiction-opinion', 'garbage', 'fidelity-ours', 'wrong-intro', 'wrong-block'}

def clean(s):
    s = re.sub(r'\((?:أو|or)\b[^)]*\)', ' ', s or '')
    s = re.sub(r'`?P\d+`?\s*(\[[^\]]*\])?\s*:', ' ', s.replace('*', ''))
    return s.replace('«', ' ').replace('»', ' ').replace('|', ' ').replace('[BREAK]', ' ')

def best(phrase, words):
    k = len(phrase.split()); target = phrase; b = 0.0
    if not k or not words: return 0.0
    for i in range(0, max(1, len(words) - k + 1)):
        r = difflib.SequenceMatcher(None, target, ' '.join(words[i:i + k]), autojunk=False).ratio()
        if r > b: b = r
    return b

def ocr_window(b):
    p = b.get('page') or 0
    w = []
    for q in range(max(1, p - 1), p + 4): w += OCR.get(q, [])
    return w

stats = {}
def tally(k): stats[k] = stats.get(k, 0) + 1
for f in items:
    key = f"{f['id']}~{f['category']}"
    if dec.get(key, {}).get('status') != 'ask' or f['category'] not in TEXTCATS: continue
    if dec[key]['note'].startswith(('Gemini wants to merge', 'This number may be')) or 'BREAK' in (f['current'] or '') + (f['proposed'] or ''): continue
    b = B.get(f['id'].split('-')[1])
    cur, prop = clean(f['current']), clean(f['proposed'])
    if not b or not prop.strip() or re.search(r'[A-Za-z]{5,}', prop):
        tally('skip'); continue
    A, Bw = norm(cur).split(), norm(prop).split()
    ops = [o for o in difflib.SequenceMatcher(None, A, Bw, autojunk=False).get_opcodes() if o[0] != 'equal']
    if not ops or len(ops) > 6: tally('skip'); continue
    W = ocr_window(b); WS = ' ' + ' '.join(W) + ' '
    verdicts = []
    for t, i1, i2, j1, j2 in ops:
        if max(i2 - i1, j2 - j1) > 8: verdicts.append('?'); continue
        v = '?'
        for c in (2, 1):
            old = ' '.join(A[max(0, i1 - c):i2 + c]); new = ' '.join(A[max(0, i1 - c):i1] + Bw[j1:j2] + A[i2:i2 + c])
            eo, en = f' {old} ' in WS, f' {new} ' in WS
            if en and not eo: v = 'new'; break
            if eo and not en: v = 'old'; break
        if v == '?':
            old = ' '.join(A[max(0, i1 - 2):i2 + 2]); new = ' '.join(A[max(0, i1 - 2):i1] + Bw[j1:j2] + A[i2:i2 + 2])
            so, sn = best(old, W), best(new, W)
            v = 'new' if sn >= 0.9 and sn - so >= 0.06 else 'old' if so >= 0.9 and so - sn >= 0.06 else '?'
        verdicts.append(v)
    if all(v == 'new' for v in verdicts):
        # apply on the raw text, word by word with context
        RA, RB = cur.split(), prop.split()
        ok = True
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, RA, RB, autojunk=False).get_opcodes():
            if tag == 'equal': continue
            done = False
            for ctx in (1, 2, 0):
                o = ' '.join(RA[max(0, i1 - ctx):i2 + ctx]); n = ' '.join(RA[max(0, i1 - ctx):i1] + RB[j1:j2] + RA[i2:i2 + ctx])
                if not o.strip(): continue
                where = [k for k, x in enumerate(b['text']) if x.count(o) == 1]
                if len(where) == 1:
                    b['text'][where[0]] = b['text'][where[0]].replace(o, n); done = True; break
                if any(n in x for x in b['text']) and not any(o in x for x in b['text']): done = True; break
            ok = ok and done
        if ok:
            decide(dec, f['id'], f['category'], 'fixed', f"Checked against the printed al-Wafi (p. {b.get('page')}): it reads as Gemini proposes. Fixed."); tally('fixed')
        else:
            decide(dec, f['id'], f['category'], 'ask', f"The printed al-Wafi (p. {b.get('page')}) agrees with Gemini, but the text couldn't be placed automatically. Please apply it."); tally('place-fail')
    elif all(v == 'old' for v in verdicts):
        decide(dec, f['id'], f['category'], 'dropped', f"Checked against the printed al-Wafi (p. {b.get('page')}): it reads as the app already has it. Gemini's change is not in the book."); tally('dropped')
    else:
        tally('unclear')

for fn, d in books.items():
    with open(fn, 'w') as fh: fh.write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
save_decisions(dec)
print(stats)
