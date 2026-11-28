"""The explanation of each poem verse in two more Shatibiyyah commentaries downloaded from Turath:
- إبراز المعاني (Abu Shama, Turath 5486), in sources/turath-5486
- سراج القارئ (Ibn al-Qasih, Turath 95577), in sources/turath-95577

window(book, n) returns the normalized text from verse n's quotation up to the next verse's
(footnotes on those pages included), or '' if the verse wasn't found.
"""
import json, glob, re, os, sys, difflib
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import P, ED
from wafi_ayah_check import norm

BOOKS = {'Abu Shama': 'sources/turath-5486', 'Ibn al-Qasih': 'sources/turath-95577'}
AR = '٠١٢٣٤٥٦٧٨٩'
ed = {v['n']: v for v in json.load(open(ED))['verses']}
VKEY = {n: norm(v['a']).split()[:4] for n, v in ed.items()}

def _lines(folder):
    out = []
    for f in sorted(glob.glob(P(folder, 'p*.json'))):
        t = json.load(open(f))['text']
        out += [l for l in t.split('\n') if l.strip()]
    return out

_cache = {}
def _clean(s): return norm(re.sub(r'["ـ]', '', s))

def _index(book):
    """Line index of each poem verse's quotation, found by the book's verse-number markers and
    checked against our verse text (the books' numbering drifts by a verse or two)."""
    if book in _cache: return _cache[book]
    L = _lines(BOOKS[book])
    tr = str.maketrans(AR, '0123456789')
    pos = {}
    nxt = 1
    for i, l in enumerate(L):
        m = re.match(rf'^\s*([{AR}]+)\s*-\s*(.*)$', l)
        if m:
            k = int(m.group(1).translate(tr))
            verse = m.group(2) if len(m.group(2).strip()) > 10 else (L[i + 1] if i + 1 < len(L) else '')
        elif ' ... ' in l and len(l) < 140:
            k, verse = nxt, l      # a quoted verse with no number (Ibn al-Qasih)
        else:
            continue
        cv = _clean(verse)[:45]
        best, bn = 0, None
        for n in range(k - 4, k + 5):
            if n not in ed or n in pos: continue
            r = difflib.SequenceMatcher(None, cv, norm(ed[n]['a'])[:45]).ratio()
            if r > best: best, bn = r, n
        if bn and best >= 0.6: pos[bn] = i; nxt = bn + 1
    _cache[book] = (L, pos)
    return _cache[book]

def window(book, n):
    L, pos = _index(book)
    if n not in pos: return ''
    i = pos[n] + (1 if ' ... ' in L[pos[n]] else 2)  # skip the quoted verse itself
    nxt = min([p for m, p in pos.items() if m > n] or [len(L)])
    nxt = max(nxt, i + 2)
    return ' ' + norm(' '.join(L[i:min(nxt, i + 120)])) + ' '

if __name__ == '__main__':
    for b in BOOKS:
        L, pos = _index(b)
        print(b, 'lines', len(L), 'verses found', len(pos), 'of', len(ed))


SURAH = None
def cited_refs(book, n):
    """Ayah references the book's editor gives in brackets, e.g. [المجادلة: ٢٢], inside verse n's explanation."""
    global SURAH
    if SURAH is None:
        from apply_C_names import NAMES, ALIAS
        SURAH = {}
        for i, nm in enumerate(NAMES, 1): SURAH[norm(nm)] = i
        for i, al in ALIAS.items():
            for a in al: SURAH[norm(a)] = i
    L, pos = _index(book)
    if n not in pos: return set()
    i = pos[n]; nxt = min([p for m, p in pos.items() if m > n] or [len(L)])
    out = set()
    tr = str.maketrans(AR, '0123456789')
    for l in L[i:min(nxt, i + 120)]:
        for name, num in re.findall(rf'\[([^\]:]+?):\s*([{AR}0-9]+)\]', l):
            s = SURAH.get(norm(name).replace('سوره ', ''))
            if s: out.add((s, int(num.translate(tr))))
    return out
