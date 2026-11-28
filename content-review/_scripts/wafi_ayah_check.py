"""For each Track C finding that changes Qur'an places (q), check whether al-Wafi quotes each proposed ayah.

An ayah counts as quoted when a two-word phrase around the span's word in that ayah appears in the
al-Wafi text for the verse (the blocks covering it, plus one verse either side). Output:
content-review/out/c_wafi_check.json
"""
import json, glob, re, difflib, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import P

DIAC = re.compile('[ؐ-ًؚ-ٰٟۖ-ۭ࣓-ࣿـ*]')
def norm(s):
    s = DIAC.sub('', s or '')
    s = re.sub('[أإآٱ]', 'ا', s).replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', '')
    s = re.sub('[^ء-ي ]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

Q = {}
for line in open(P('content-review/_ref/quran-simple-clean.txt')):
    p = line.rstrip('\n').split('|')
    if len(p) == 3: Q[(int(p[0]), int(p[1]))] = norm(p[2]).split()

blocks = []
for f in glob.glob(P('data/commentaries/wafi/s*.json')):
    for b in json.load(open(f))['blocks']:
        if b.get('from'): blocks.append(b)
def wafi_for(n):
    t = ' '.join(' '.join(b['text']) for b in blocks if b['from'] - 1 <= n <= (b.get('to') or b['from']) + 1)
    return ' ' + norm(t) + ' '

ed = {v['n']: v for v in json.load(open(P('data/editions/qasim/edition.json')))['verses']}
col = json.load(open(P('data/editions/qasim/colors.json')))['verses']

def strip_pre(w):
    for p in ('وال', 'فال', 'بال', 'كال', 'لل', 'ال', 'و', 'ف', 'ب', 'ل'):
        if w.startswith(p) and len(w) - len(p) >= 2: return w[len(p):]
    return w

def locate(word, ayah):
    """Index of the ayah word that best matches the span word."""
    t = strip_pre(word); best, bi = 0, None
    for i, w in enumerate(ayah):
        r = difflib.SequenceMatcher(None, t, strip_pre(w)).ratio()
        if t and (t in w or strip_pre(w) in t) and len(strip_pre(w)) >= 2: r = max(r, 0.9)
        if r > best: best, bi = r, i
    return bi if best >= 0.6 else None

def quoted(word, ref, wafi):
    a = Q.get(ref)
    if not a: return False, None
    ws = norm(word).split()
    if not ws: return False, None
    i = locate(max(ws, key=len), a)
    if i is None: return False, None
    for j, k in ((i - 1, i + 1), (i, i + 2), (i - 2, i + 1), (i - 1, i + 2)):
        if j < 0 or k > len(a) or k - j < 2: continue
        ph = ' '.join(a[j:k])
        if f' {ph} ' in wafi or f' و{ph} ' in wafi or f' ف{ph} ' in wafi: return True, ph
    return False, ' '.join(a[max(0, i - 1):i + 2])

def refs(s): return [tuple(map(int, m)) for m in re.findall(r'(\d{1,3})\s*:\s*(\d{1,3})', s or '')]

PACK_G = json.load(open(P('content-review/out/pack_G.json')))

def span_for(f, verses=None):
    """The current green span a finding refers to, using the G numbering of the review pack."""
    n = f['verse']; m = re.match(r'G(\d+)', f['item'] or '')
    if not m: return None, None
    g = PACK_G.get(f'{n}:{m.group(1)}')
    if not g: return None, None
    h, s0, e0, text = g
    V = verses or ed
    bare = lambda t: re.sub('[\u0640 ]', '', t)
    cands = [s for s in col.get(str(n), []) if s['k'] == 'g' and s['h'] == h]
    exact = [s for s in cands if bare(V[n][h][s['s']:s['e']]) == bare(text)]
    pool = exact or [s for s in cands if s['s'] < e0 + 3 and s['e'] > s0 - 3]
    if not pool: return None, None
    s = min(pool, key=lambda s: abs(s['s'] - s0))
    return s, V[n][h][s['s']:s['e']]

if __name__ == '__main__':
    items = [x for x in json.load(open(P('content-review/viewer/findings.json'))) if x['track'] == 'C']
    out = []
    for f in items:
        s, word = span_for(f)
        cur = [tuple(x) for x in (s.get('q') or [])] if s else []
        prop = refs(f['proposed'])
        wafi = wafi_for(f['verse'])
        ev = {f'{a}:{b}': quoted(word or '', (a, b), wafi) for (a, b) in dict.fromkeys(prop + cur)}
        out.append({'id': f['id'], 'category': f['category'], 'verse': f['verse'], 'item': f['item'], 'word': word,
                    'cur': [f'{a}:{b}' for a, b in cur], 'prop': [f'{a}:{b}' for a, b in prop],
                    'note_cur': s.get('note') if s else None, 'ev': {k: [v[0], v[1]] for k, v in ev.items()}})
    json.dump(out, open(P('content-review/out/c_wafi_check.json'), 'w'), ensure_ascii=False, indent=1)
    import collections
    st = collections.Counter()
    for o in out:
        add = [r for r in o['prop'] if r not in o['cur']]
        if not o['prop']: st[(o['category'], 'no-refs')] += 1
        elif all(o['ev'][r][0] for r in add) and add: st[(o['category'], 'added-all-quoted')] += 1
        elif not add: st[(o['category'], 'nothing-added')] += 1
        else: st[(o['category'], 'some-not-quoted')] += 1
    for k, v in sorted(st.items()): print(k, v)
