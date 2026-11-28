"""Track C green-ink findings (span extent, extra and missing green), checked against qasim.pdf crops on 2026-11-27."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *

ed, col = load(); dec = decisions()
V = {v['n']: v for v in ed['verses']}
rows = {}
for r in map(json.loads, open(P('content-review/findings.jsonl'))):
    if r['track'] == 'C': rows.setdefault((r['id'], r['category']), r)

def g(n, h, text):
    out = [s for s in col['verses'][str(n)] if s['k'] == 'g' and s['h'] == h and V[n][h][s['s']:s['e']] == text]
    return out[0] if out else None

def grow(n, h, old, new):
    """Widen or narrow the green span reading `old` so that it reads `new` (new contains old, or old contains new)."""
    s = g(n, h, old); t = V[n][h]
    if s is None:
        return bool(g(n, h, new))  # already done
    i = t.find(new, max(0, s['s'] - len(new)))
    while i != -1 and not (i <= s['s'] < i + len(new) or s['s'] <= i < s['e']):
        i = t.find(new, i + 1)
    assert i != -1, (n, old, new)
    s['s'], s['e'] = i, i + len(new)
    return True

done = []
def fix(fid, cat, note):
    decide(dec, fid, cat, 'fixed', note); done.append(fid)

grow(170, 'b', 'مِّهَا', 'أُمِّهَا'); fix('C-170-b-G5-4', 'span-extent', 'PDF prints «أُمِّهَا» fully green.')
grow(391, 'b', 'كُنۡ', 'أَكُنۡ'); fix('C-391-b-G4', 'span-extent', 'PDF prints «أَكُنۡ» fully green.')
s = g(396, 'a', 'رَىٰكُمُ')
if s:
    t = V[396]['a']; i = t.find('أَرَىٰكُمُ'); e = i + len('أَرَىٰكُمُ')
    if t[e:e+1] == 'ۥ': e += 1
    s['s'], s['e'] = i, e
fix('C-396-a-G2-3', 'span-extent', 'PDF prints «أَرَىٰكُمُۥ» fully green.')
grow(423, 'a', 'يَسۡرِ', 'يَسۡرِۦ'); fix('C-423-a-G0', 'span-extent', 'PDF prints the small ya in green too.')
grow(855, 'b', 'ٱءۡتُونِ', 'ٱءۡتُونِى'); fix('C-855-b-G3', 'span-extent', 'PDF prints «ٱءۡتُونِى» fully green.')
grow(897, 'b', 'مَنسِكً', 'مَنسِكًا'); fix('C-897-b-G2', 'span-extent', 'PDF prints «مَنسِكًا» fully green.')
t = V[985]['a']; s = g(985, 'a', 'ٱلسَّيِّ')
if s:
    j = s['e']
    while j < len(t) and t[j] != ' ': j += 1
    s['e'] = j
fix('C-985-a-G0', 'span-extent', 'PDF prints the whole word «ٱلسَّيِّيِٕ» green.')
s = g(692, 'b', 'وَأَ')
if s: s['s'], s['e'] = 2, 2 + len('أَوۡ')
fix('C-692-b-G5', 'span-extent', 'PDF prints «أَوۡ» green and the وَ black.')
# v.398: the green word is «لَعَلِّى» at the start of half b, not «لعُلَى» inside «العُلَى».
s = g(398, 'b', 'لعُلَى')
if s:
    s['s'], s['e'] = 0, len('لَعَلِّى'); assert V[398]['b'][:s['e']] == 'لَعَلِّى'
fix('C-398-b-G10', 'span-extent', 'PDF colours «لَعَلِّى» (start of the half) green, not «لعُلَى». The span is moved, with its place and note.')
fix('C-398-b-G10', 'extra-span', 'The span on «لعُلَى» has been moved to «لَعَلِّى».')
fix('C-398-b--', 'missing-span', '«لَعَلِّى» is now green.')
# v.1040: فْ of «صِفْ» is black in the PDF (صِ is the red code).
col['verses']['1040'] = [x for x in col['verses']['1040'] if not (x['k'] == 'g' and x['h'] == 'b' and V[1040]['b'][x['s']:x['e']] == 'فْ')]
fix('C-1040-b-G6', 'extra-span', 'PDF prints فْ of «صِفْ» black. Removed the green span.')

drops = {
    ('C-188-b-G1', 'span-extent'): 'PDF prints «أَن يُؤۡتَىٰ» green, as stored.',
    ('C-189-b-G0', 'span-extent'): 'PDF prints the small waw green too, as stored.',
    ('C-221-a-G0', 'span-extent'): 'PDF prints the small waw green too, as stored.',
    ('C-244-a-G1', 'span-extent'): 'PDF prints the small waw green too, as stored.',
    ('C-512-a-G1', 'span-extent'): 'PDF prints the small waw green too, as stored.',
    ('C-282-a-G3', 'extra-span'): 'PDF prints «مَن يُرِدۡ» green, as stored.',
    ('C-296-a-G1', 'extra-span'): 'PDF prints «مَا» green, as stored.',
    ('C-408-a-G0', 'span-extent'): 'PDF prints «قُل لِّعِبَادِى» green, as stored.',
    ('C-438-b-G4', 'extra-span'): 'PDF prints «قَالَ» green, as stored.',
    ('C-598-a-G2', 'span-extent'): 'PDF prints «وَسَلۡ» green, as stored.',
    ('C-753-b-G4', 'extra-span'): 'PDF prints «نُنجِ» green, as stored.',
    ('C-794-b-G5', 'extra-span'): 'PDF prints «هَلۡ» green, as stored.',
    ('C-794-b-G6', 'extra-span'): 'PDF prints «يَسۡتَوِي» green, as stored.',
    ('C-963-a-G2', 'extra-span'): 'PDF prints «أُخۡفِى» green, as stored.',
    ('C-998-a-G0', 'span-extent'): 'PDF prints «مَاذَا تَرَىٰ» green, as stored.',
}
for (fid, cat), note in drops.items(): decide(dec, fid, cat, 'dropped', note)
for k in ('C-391-b-G4', 'C-398-b-G10'): pass
for n in ('398', '692', '170'): col['verses'][n].sort(key=lambda s: (s['h'], s['s']))
save(ed, col); save_decisions(dec)
print('fixed', len(done), 'dropped', len(drops))
