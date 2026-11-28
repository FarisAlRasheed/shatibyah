"""Apply the user's own verdicts from the review page (collection «verdicts»), 2026-11-28.
These override Claude's outcome for the same finding."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fixlib import *
ed, col = load(); dec = decisions()
rows = {r['id']: r for r in map(json.loads, open(P('content-review/findings.jsonl'))) if r['track'] == 'A'}
def you(fid, status, note): decide(dec, fid, rows[fid]['category'], status, 'Your decision: ' + note)
edit_half(ed, col, 131, 'ٱلَّـٰٓيِٕ', 'ٱلَّـٰٓىِٕ'); you('A-131-a-1', 'fixed', 'dotless ى, as Gemini proposed.')
edit_half(ed, col, 226, 'سَاكِنٍ اۨخِرٍ', 'سَاكِنٍَۨ اخِرٍ'); you('A-226-a-1', 'fixed', 'the small noon with its fatha now sits between the nun of «سَاكِنٍ» and the alif of «اخِرٍ».')
edit_half(ed, col, 773, 'وَتَأۡمَۨنَا', 'وَتَأۡمَـُۨنَا'); you('A-773-b-1', 'fixed', 'added the damma with the ishmam mark, as Gemini proposed.')
edit_half(ed, col, 800, 'وَأَفۡـِٔدَةࣰ', 'وَأَفۡـِٔـۧدَةࣰ'); you('A-800-b-1', 'dropped', 'kept the small ya (change undone).')
you('A-185-b-1', 'fixed', '«وَالُاولَى» with the alif and no hamza, as you noted.')
save(ed, col); save_decisions(dec); print('ok')
