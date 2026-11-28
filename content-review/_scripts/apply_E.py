"""Track E: section title fix plus decisions for the app wording changes made by hand in src/ (2026-11-27)."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *
ed, col = load(); dec = decisions()
for s in ed['sections']:
    if s['title'] == 'وَمِنْ سُورَةِ النَّبَأ إِلَى سُورَةِ العَلَقِ': s['title'] = 'وَمِنْ سُورَةِ النَّبَأِ إِلَى سُورَةِ العَلَقِ'
save(ed, col)
notes = {
 'E-all-001': 'Added the kasra: النَّبَأِ.', 'E-sec79---title': 'Added the kasra: النَّبَأِ.',
 'AUDIT-E-ui-src-player-ts-249': 'Now: «لا يوجد اتصال وهذا الباب غير منزّل. نزّله من الإعدادات ← الاستماع دون اتصال».',
 'E-all-006': 'Now: «لا يوجد اتصال وهذا الباب غير منزّل. نزّله من الإعدادات ← الاستماع دون اتصال».',
 'E-all-007': '«التلاوة» is now «القراءة الصوتية».',
 'E-all-008': 'Uses the shared counted-noun helper: بيت واحد، بيتان، ٣ أبيات، ١٥ بيتًا.',
 'E-ui---src/App.tsx:571': 'Uses the shared counted-noun helper: بيت واحد، بيتان، ٣ أبيات، ١٥ بيتًا.',
 'E-all-012': 'جلسة واحدة، جلستان محفوظتان، ٣ جلسات، ١١ جلسةً محفوظةً.',
 'E-ui---src/Listener.tsx:39': 'جلسة واحدة، جلستان محفوظتان، ٣ جلسات، ١١ جلسةً محفوظةً.',
 'E-all-009': 'After «آخر»: آخر يوم، آخر يومين، آخر ٣ أيام، آخر ١٥ يومًا.',
 'E-all-013': '٥ ثوانٍ and ١٠ ثوانٍ; ثانية from 15 up.', 'E-ui---src/sheets.tsx:295': '٥ ثوانٍ and ١٠ ثوانٍ; ثانية from 15 up.',
 'E-ui---src/PlanScreen.tsx:195': 'The labels under the numbers now agree with them: يومان متتاليان، بيتان في اليوم، ١٥ يومًا متتاليًا…',
 'E-all-011': 'The labels under the numbers now agree with them: يومان متتاليان، بيتان في اليوم، ١٥ يومًا متتاليًا…',
 'E-ui---src/PlanScreen.tsx:283': 'باب واحد، بابان، ٣ أبواب، ١١ بابًا.', 'E-all-010': 'باب واحد، بابان، ٣ أبواب، ١١ بابًا.',
 'E-all-015': 'Counts of 100, 200 and up now use the right form (١٠٠ بيت) in all three screens.',
 'E-ui---src/Quiz.tsx:154': 'وبيت واحد آخر، وبيتان آخران، و٣ أبيات أخرى، و١٥ بيتًا آخر.',
 'E-all-014': 'وبيت واحد آخر، وبيتان آخران، و٣ أبيات أخرى، و١٥ بيتًا آخر.',
}
for r in map(json.loads, open(P('content-review/findings.jsonl'))):
    if r['track'] == 'E' and r['id'] in notes and f"{r['id']}~{r['category']}" not in dec:
        decide(dec, r['id'], r['category'], 'fixed', notes[r['id']])
left = [r['id'] for r in map(json.loads, open(P('content-review/findings.jsonl'))) if r['track'] == 'E' and f"{r['id']}~{r['category']}" not in dec]
print('E left', left); save_decisions(dec)
