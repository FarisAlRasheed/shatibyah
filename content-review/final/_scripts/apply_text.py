"""Apply the image-confirmed al-Qasim text fixes (2026-12-10). Dry run unless --write.
Sources: the agents' sure dotless-ى findings (out/text_*.jsonl) plus the items checked by hand (see STATE.md)."""
import json, glob, re, sys
sys.path.insert(0, 'content-review/_scripts')
from fixlib import remap
ED, COL = 'data/editions/qasim/edition.json', 'data/editions/qasim/colors.json'
ed = json.load(open(ED)); col = json.load(open(COL)); V = {v['n']: v for v in ed['verses']}
MK = r'[ً-ٰٟۖ-ࣰۭ-ࣲ]'
def strip(w): return re.sub(MK + '|ـ', '', w)
log, errs = [], []

def edit(n, h, old, new, why):
    t = V[n][h]
    if t.count(old) != 1:
        if new in t: return
        errs.append((n, h, old, t.count(old), why)); return
    after = t.replace(old, new); m = remap(t, after)
    for s in col['verses'].get(str(n), []):
        if s['h'] == h: s['s'], s['e'] = m[s['s']], m[s['e']]
    V[n][h] = after; log.append({'verse': n, 'half': h, 'before': old, 'after': new, 'why': why})

def dotless(n, h, word, why):
    t = V[n][h]
    cands = [m.group() for m in re.finditer(r'\S+', t) if strip(m.group()).rstrip('،.:') .endswith(strip(word).rstrip('،.:')) or strip(word) in strip(m.group())]
    cands = [c for c in cands if re.search('ي' + MK + r'*(ء' + MK + r'*)?[،.:]?$', c)]
    if len(set(cands)) != 1: errs.append((n, h, word, len(set(cands)), why)); return
    w = cands[0]; i = w.rfind('ي'); edit(n, h, w, w[:i] + 'ى' + w[i + 1:], why)

SKIP_V = {965, 985, 1064, 941, 926, 224, 1027, 590, 650}           # handled by hand or unsure
for f in sorted(glob.glob('content-review/final/out/text_*.jsonl')):
    for l in open(f):
        if not l.strip(): continue
        x = json.loads(l)
        if x.get('ok') or not x.get('sure') or x.get('kind') != 'letter': continue
        app, pdf = x.get('app', ''), x.get('pdf', '')
        if x['verse'] in SKIP_V or x.get('half') not in ('a', 'b'): continue
        if strip(app).replace('ي', 'ى') == strip(pdf) or (strip(app)[:-1] == strip(pdf)[:-1] and strip(app)[-1:] == 'ي' and strip(pdf)[-1:] == 'ى') or ('ي' in app and 'ى' in pdf and strip(app).replace('ي','ى')[-3:] == strip(pdf)[-3:]):
            dotless(x['verse'], x['half'], app, f'image: final ya printed dotless ({f[-14:]})')
        elif x['verse'] not in (752, 209, 609):
            errs.append((x['verse'], x.get('half'), app, 'not a ya case', pdf))
# checked by hand on the image
for n, h, w in [(449, 'b', 'هِيَ'), (485, 'a', 'وَأَرۡنِي'), (515, 'a', 'وَفِي'), (650, 'a', 'فِي'), (757, 'b', 'ـبُنَيَّ'), (989, 'a', 'فِي')]:
    dotless(n, h, w, 'checked by hand: dotless in print')
t = V[590]['a']; edit(590, 'a', t, t.replace('فِي', 'فِى'), 'checked by hand: both فى dotless')
edit(926, 'a', 'لَيۡتَنِى', 'لَيۡتَنِي', 'image: ya printed with dots')
edit(941, 'b', 'حُلَا', 'حُلَى', 'checked by hand: printed حُلَى')
edit(984, 'a', 'فَتْحِ', 'فَتْح', 'checked by hand: no kasra in print')
edit(752, 'a', 'وَمَ', 'وَمَا', 'checked by hand: print ends half a with وَمَا')
edit(772, 'a', 'وَيَـٰ أَبَتَ', 'وَيَـٰأَبَتَ', 'checked by hand: one word in print')
edit(533, 'b', 'نَ عَنۡهُ', 'نَ، عَنۡهُ', 'checked by hand: comma in print')
edit(1135, 'a', 'رِبا', 'رِبًا', 'checked by hand: tanwin in print')
edit(1027, 'a', 'تَشۡتَهِي حَقُّ', 'تَشۡتَهِى حَقُّ', 'checked by hand: dotless in print')
edit(209, 'b', 'اُنْزِلاَ', 'أُنْزِلاَ', 'checked by hand: hamza in print')
# colour spans checked by hand
def span(n, h, text_from, fn, why):
    for s in col['verses'][str(n)]:
        if s['h'] == h and V[n][h][s['s']:s['e']] == text_from:
            old = V[n][h][s['s']:s['e']]; fn(s); log.append({'verse': n, 'half': h, 'span': old + ' → ' + V[n][h][s['s']:s['e']], 'why': why}); return
    errs.append((n, h, text_from, 'span not found', why))
span(50, 'b', 'ذَ', lambda s: s.update(e=s['e'] + 1), 'colour covers ذَا')
span(137, 'b', 'ذَ', lambda s: s.update(e=s['e'] + 1), 'colour covers ذَا')
span(264, 'a', 'ذَ', lambda s: s.update(e=s['e'] + 1), 'colour covers ذَا')
span(327, 'b', 'بَارِئۡكُمُ', lambda s: s.update(e=s['e'] + 1), 'small waw is green')
span(1157, 'a', 'رَاءٌ', lambda s: s.update(s=s['s'] - 2), 'the وَ is green too')
print('changes', len(log)); print('problems', len(errs))
for e in errs: print('  ', e)
if '--write' in sys.argv:
    open(ED, 'w').write(json.dumps(ed, ensure_ascii=False, indent=2))
    open(COL, 'w').write(json.dumps(col, ensure_ascii=False, separators=(',', ':')))
    json.dump(log, open('content-review/final/text_applied.json', 'w'), ensure_ascii=False, indent=1)
