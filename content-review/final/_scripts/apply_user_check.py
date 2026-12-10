"""Apply the owner's answers from the check page (artifact d6a40d5a…, collection 'verdicts'), 2026-12-10."""
import json, sys
sys.path.insert(0, 'content-review/_scripts')
from fixlib import load, save, edit_half
ed, col = load(); V = {v['n']: v for v in ed['verses']}
LOG = 'content-review/final/text_applied.json'; log = json.load(open(LOG))
log = [x for x in log if not (x.get('verse') in (209, 926) and 'before' in x)]   # my two changes were wrong
def ed_(n, old, new, why):
    if edit_half(ed, col, n, old, new) is None: print('already', n); return
    log.append({'verse': n, 'before': old, 'after': new, 'why': 'owner checked on the page: ' + why})
ed_(209, 'أُنْزِلاَ', 'اُنْزِلاَ', 'no hamza in print (my change undone)')
ed_(926, 'لَيۡتَنِي', 'لَيۡتَنِى', 'ya dotless in print (my change undone)')
ed_(224, 'ٱلنَّسِيٓءُ', 'ٱلنَّسِىٓءُ', 'ya dotless in print')
ed_(985, 'ٱلسَّيِّيِٕ', 'ٱلسَّيِّىِٕ', 'last ya dotless in print')
ed_(1064, 'غَنِيُّ', 'غَنِىُّ', 'ya dotless in print')
ed_(892, 'مَسَّنِي', 'مَسَّنِى', 'ya dotless in print')
ed_(1008, 'النَّبَأ', 'النَّبَأِ', 'kasra on the hamza')
ed_(779, 'حَٰشَ', 'حَٰشَٰ', 'small alif after the shin')
for s in col['verses']['779']:
    if s['h'] == 'a' and V[779]['a'][s['s']:s['e']] == 'حَٰشَ': s['e'] += 1      # keep the small alif green
for s in col['verses']['480']:
    if s['h'] == 'b' and V[480]['b'][s['s']:s['e']] == 'لَا': s['e'] -= 1; log.append({'verse': 480, 'span': 'لَا → لَ', 'why': 'owner: only the lam is red'})
save(ed, col); json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1); print('ok', len(log))
