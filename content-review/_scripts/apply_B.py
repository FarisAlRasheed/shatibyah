"""Track B (red codes) and the codes legend: apply fixes checked against qasim.pdf and al-Wafi on 2026-11-27."""
import json, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from fixlib import *

ed, col = load()
dec = decisions()
rows = {}
for r in map(json.loads, open(P('content-review/findings.jsonl'))):
    if r['track'] in 'BE': rows.setdefault(r['id'], r)
V = {v['n']: v for v in ed['verses']}
codes = col['codes']

def spans(n): return col['verses'].setdefault(str(n), [])
def find(n, h, text, c=None):
    out = [s for s in spans(n) if s['k'] == 'r' and s['h'] == h and V[n][h][s['s']:s['e']] == text and (c is None or s.get('c') == c)]
    return out

# New keys for the readers who share a name with someone else.
codes.setdefault('أبوبكرعاصم', {'kind': 'name', 'label': 'عاصم', 'note': 'أبو بكر: كنية عاصم بن أبي النجود'})
codes.setdefault('حفصالدوري', {'kind': 'name', 'label': 'الدوري', 'note': 'حفص بن عمر الدوري، راوي الكسائي'})
codes.setdefault('دوريالكسائي', {'kind': 'name', 'label': 'الدوري', 'note': 'راوي الكسائي (وهو أيضًا راوي أبي عمرو)'})

for s in find(35, 'a', 'أَبُو بَكْرٍ'): s['c'] = 'أبوبكرعاصم'
for s in find(40, 'b', 'حَفْصٌ'): s['c'] = 'حفصالدوري'
for s in find(305, 'a', 'حَفْصِ'): s['c'] = 'حفصالدوري'
for s in find(40, 'b', 'الدُّورِي'): s['c'] = 'دوريالكسائي'
codes['دمشقي'] = {'kind': 'name', 'label': 'ابن عامر', 'note': 'الدمشقي'}
codes['المكين'] = {'kind': 'name', 'label': 'القراء المكيون', 'note': 'ابن كثير وراوياه البزي وقنبل'}
for s in find(621, 'b', 'ابْنِ العَلَا'):
    if s.get('c') == 'ابنالعل': s['c'] = 'ابنالعلا'
codes.pop('ابنالعل', None); codes.pop('ولدالعل', None)

# v.392: the PDF colours دَ of «دَوَاءٌ» (ابن كثير), not the دَ inside «جَادَ».
b = V[392]['b']
for s in find(392, 'b', 'دَ', 'د'):
    if s['s'] != 0: s['s'], s['e'] = 0, 2
# v.777: the PDF colours لِ of «لِسَانٌ» (هشام), and only دَ of «دَلَا».
if not find(777, 'b', 'لِ', 'ل') or all(s['s'] != 0 for s in find(777, 'b', 'لِ', 'ل')):
    spans(777).append({'h': 'b', 's': 0, 'e': 2, 'k': 'r', 'c': 'ل'})
for s in find(777, 'b', 'دَلَا'): s['e'] = s['s'] + 2
for n in (392, 777): col['verses'][str(n)].sort(key=lambda s: (s['h'], s['s']))

def cat(fid): return rows[fid]['category']
W = 'Matches al-Wafi:'
fixed = {
    'B-35-a-R0': f'{W} «عاصم … وكنيته أبو بكر». It now shows as عاصم.',
    'B-40-b-R2': f'{W} «وأما الدوري: فهو حفص بن عمر الدوري … روى عن أبي عمرو وعن الكسائي». It now shows as الدوري، راوي الكسائي.',
    'B-40-b-R3': 'In v.40 الدوري is al-Kisāʾī\'s rāwī. It now has its own key; elsewhere it stays Abu ʿAmr\'s.',
    'B-305-a-R2': f'{W} «حفص الدوري عن الكسائي».',
    'B-187-b-R3': f'{W} «وابن عامر الدمشقي».',
    'B-legend-دمشقي': f'{W} «وابن عامر الدمشقي».',
    'E-code-دمشقي---legend': f'{W} «وابن عامر الدمشقي».',
    'B-392-b--': 'PDF colours دَ of «دَوَاءٌ» red.',
    'B-777-b--': 'PDF colours لِ of «لِسَانٌ» red.',
    'B-777-b-R4': 'PDF colours only دَ in «دَلَا».',
    'B-621-b-R2': 'Span now covers «ابْنِ العَلَا» and uses the full key ابنالعلا.',
    'E-all-003': 'The truncated key ابنالعل is merged into ابنالعلا.',
    'E-code-ابنالعل---legend': 'The truncated key ابنالعل is merged into ابنالعلا.',
    'E-all-004': 'Removed the unused key ولدالعل.',
    'E-code-ولدالعل---legend': 'Removed the unused key ولدالعل.',
    'E-all-002': f'{W} «يروى عن القراء المكيين». The label is now القراء المكيون.',
    'E-code-المكين---legend': f'{W} «يروى عن القراء المكيين». The label is now القراء المكيون.',
    'E-all-005': 'Solved with a separate key for v.40 instead of a longer note.',
    'E-code-دوري---legend': 'Solved with a separate key for v.40 instead of a longer note.',
}
for fid, note in fixed.items():
    for r in [x for x in map(json.loads, open(P('content-review/findings.jsonl'))) if x['id'] == fid]:
        decide(dec, fid, r['category'], 'fixed', note)
dropped = {
    'B-102-a-R0': 'PDF prints كَ in red. Following the PDF, as you asked, even though al-Wafi says this verse has no code.',
    'B-102-a-R1': 'PDF prints حُ in red. Following the PDF.',
    'B-102-b-R2': 'PDF prints جِ in red. Following the PDF.',
    'B-102-a-R0-extent': 'PDF colours only كَـ, as stored.',
    'B-1046-b-R4': 'PDF prints حُ of «حُمَّلَا» in red. Following the PDF.',
    'B-480-b-R1': 'لا is one joined glyph. The app can\'t colour half of it, and the PDF colours the glyph.',
    'B-1067-b-R5': 'لا is one joined glyph. The app can\'t colour half of it, and the PDF colours the glyph.',
}
for fid, note in dropped.items():
    for r in [x for x in map(json.loads, open(P('content-review/findings.jsonl'))) if x['id'] == fid]:
        decide(dec, fid, r['category'], 'dropped', note)
for r in map(json.loads, open(P('content-review/findings.jsonl'))):
    if r['id'] == 'B-392-b-R5': decide(dec, r['id'], r['category'], 'fixed', 'PDF colours only جَ of «جَادَ». The span on its دَ has been moved to «دَوَاءٌ».')
save(ed, col); save_decisions(dec)
print('ok')
