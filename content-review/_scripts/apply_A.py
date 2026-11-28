"""Track A (poem text): apply fixes checked against qasim.pdf page images on 2026-11-27."""
import json, re, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from fixlib import *

ed, col = load()
dec = decisions()
rows = {r['id']: r for r in map(json.loads, open(P('content-review/findings.jsonl'))) if r['track'] == 'A'}
PDF = 'Matches qasim.pdf.'

# (finding id, old, new, note). Where the PDF differs from Gemini's proposal, the PDF wins.
FIX = [
    ('A-125-a-1', 'مَالِي', 'مَالِى', 'PDF prints a dotless ى.'),
    ('A-185-b-1', 'وَالُولَى', 'وَالُاولَى', 'PDF prints «وَالُاولَى» (with the alif). Gemini proposed وَالأُولَى, which the PDF does not have.'),
    ('A-315-b--', 'مَاهَا', 'مَا هَا', 'PDF has a space.'),
    ('A-484-a-1', 'وَوَجْهَانِۦ فِيهِ', 'وَوَجْهَانِ فِيهِۦ', 'PDF puts the small ya on فيه.'),
    ('A-486-b-1', 'أَوۡصَيٰ', 'أَوۡصَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-486-b-2', 'وَصَّيٰ', 'وَصَّىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-506-b-1', 'وَحَتَّيٰ', 'وَحَتَّىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-529-b-1', 'تَلَظَّيٰ', 'تَلَظَّىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-530-b-1', 'وَبَعْدَلَا', 'وَبَعْدَ لَا', 'PDF has a space (لا is green on its own).'),
    ('A-533-b-1', 'تَلَهَّيٰ', 'تَلَهَّىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-572-b-1', 'وَتَغۡشَيٰ', 'وَتَغۡشَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-586-b-2', 'المِلّاَ', 'المِلَا', 'PDF has no shadda.'),
    ('A-589-a-1', 'وَيُوصَيٰ', 'وَيُوصَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-741-b-1', 'هَايَا', 'هَا يَا', 'PDF has a space.'),
    ('A-747-b-1', 'تَبۡلُو ', 'تَبۡلُواْ ', 'PDF prints the alif after the waw.'),
    ('A-788-a-1', 'يُسۡقَيٰ', 'يُسۡقَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-810-a-1', 'يُهۡدَيٰ', 'يُهۡدَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-830-b-1', 'عِوَجࣰا', 'عِوَجَا', 'PDF prints عِوَجَا without tanwin.'),
    ('A-872-a-1', 'طُوࣰي', 'طُوࣰى', 'PDF prints a dotless ى. The tanwin stays, as printed.'),
    ('A-926-a-1', 'وَلَيۡتَنِيَ', 'وَلَيۡتَنِى', 'PDF prints وَلَيۡتَنِى (no fatha, dotless ى).'),
    ('A-948-b--', 'مُوسَيٰ', 'مُوسَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-950-a--', 'وَيُجۡبَيٰ', 'وَيُجۡبَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-984-a--', 'وَيُجۡزَيٰ', 'وَيُجۡزَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-1007-a--', 'قَضَيٰ', 'قَضَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-1008-b--', 'النَّبَا', 'النَّبَأ', 'PDF prints the hamza.'),
    ('A-1009-b--', 'يَٰ عِبَادِي', 'يَٰعِبَادِى', 'PDF prints يَٰعِبَادِى as one word with a dotless ى.'),
    ('A-1018-a--', 'وَيُوحَيٰ', 'وَيُوحَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-1047-a--', 'وَمَاَۜ', 'وَمَا', 'PDF prints plain وَمَا. Stray marks removed.'),
    ('A-1079-a-1', 'وَيَخۡفَيٰ', 'وَيَخۡفَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-1079-a-2', 'مَاهِيَهۡ', 'مَا هِيَهۡ', 'PDF has a space.'),
    ('A-1092-b--', 'يُمۡنَيٰ', 'يُمۡنَىٰ', 'Dotless ى with the dagger alif, as printed.'),
    ('A-1125-a--', 'إِلَّا فْتِتَاحُهُ', 'إِلَّا افْتِتَاحُهُ', 'PDF prints the alif.'),
    ('A-936-a-1', 'بِ«لَ»ا', 'بِ«لَا»', 'PDF prints بِـ«لَا»: the closing quote goes after the alif.'),
]
# Long runs of tatweel left over from the PDF's line justification.
TATWEEL = [('A-409-b--', 409), ('A-773-b-2', 773), ('A-1047-b--', 1047), ('A-1068-a--', 1068), ('A-1084-a--', 1084)]

ALREADY = ['A-621-b-1', 'A-854-a-1', 'A-1073-b--', 'A-1087-b--', 'A-1105-b--', 'A-1119-b--']

DROP = {
    'A-108-b-2': 'PDF prints the small س above the ص, as stored (U+06DC).',
    'A-131-a-1': 'PDF prints a dotted ي here, as stored.',
    'A-223-b-1': 'PDF has no hamza: وَالِابْدَالُ. The stored form is kept.',
    'A-557-b-1': 'PDF prints أَنِّي with a fatha, as stored.',
    'A-564-b-1': 'PDF prints ءَاتَيۡنَٰ with the dagger alif, as stored.',
    'A-571-a-1': 'PDF prints وَقَٰتَلَ with the dagger alif, as stored.',
    'A-585-a-1': 'PDF prints قَٰتَلُواْ with the dagger alif, as stored.',
    'A-623-a-1': 'PDF prints واخْفِضِ with no fatha on the waw, as stored.',
    'A-635-b--': 'PDF prints وَٱلَاخِرَةُ, as stored.',
    'A-750-a-1': 'PDF prints سَبَأً with fathatan, as stored.',
    'A-772-a-1': 'PDF prints وَيَٰأَبَتَ with the dagger alif, not يَا.',
    'A-828-a-1': 'PDF prints سَبَأً with fathatan, as stored.',
    'A-855-b-1': 'PDF prints ٱءۡتُونِى, as stored.',
    'A-862-b-1': 'PDF prints عُلَى with a damma (the red code ع), as stored.',
    'A-866-b-1': 'PDF prints رِءۡيًا with tanwin, as stored.',
    'A-866-b-2': 'PDF prints اَبْدِلْ with a fatha on the alif, as stored.',
    'A-873-b-1': 'PDF prints واضْمُمْ with no fatha on the waw, as stored.',
    'A-874-b-1': 'PDF prints واضْمُمْ with no fatha on the waw, as stored.',
    'A-877-a-1': 'PDF writes the ya small (هَٰذَۦنِ), not a full ي.',
    'A-898-b-1': 'PDF prints أَذِنَ with a fatha, as stored.',
    'A-933-a-1': 'PDF prints حِمَى without tanwin, as stored.',
}
YA_REVERSED = ['A-185-b-2', 'A-219-a-1', 'A-545-a-1', 'A-545-b-1', 'A-545-b-2', 'A-586-b-1', 'A-605-b-1',
               'A-611-b-1', 'A-631-a-1', 'A-846-b-1', 'A-855-b-2', 'A-859-a-1', 'A-870-a-1', 'A-870-a-2',
               'A-871-b-1', 'A-886-a-1', 'A-886-a-2', 'A-892-b-1', 'A-931-b-1', 'A-931-b-2', 'A-944-a-1',
               'A-944-a-2', 'A-944-b-1']
ASK = {
    'A-108-b-1': 'In the PDF the black لِ stands apart from the red قُنْبُلَا because the colour changes. As one word it would be لِقُنْبُلَا. Should the space go?',
    'A-226-a-1': 'PDF: «سَاكِنٍ اخِرٍ», with a small نَ (with a fatha) above the tanwin of ساكنٍ. The stored text has the small noon after the alif and no fatha. Keep it, or move or add the fatha?',
    'A-800-b-1': 'Gemini says to remove the small ya in وَأَفۡـِٔـۧدَةࣰ. I can\'t clearly see it in the PDF. Please look at the page.',
    'A-773-b-1': 'PDF shows a small mark above the م of وَتَأۡمَنَّا (the ishmam sign). Gemini wants a damma added. I removed only the extra tatweel. Add the damma?',
}

def cat(fid): return rows[fid]['category']

for fid, old, new, note in FIX:
    edit_half(ed, col, rows[fid]['verse'], old, new)
    decide(dec, fid, cat(fid), 'fixed', note)

for fid, n in TATWEEL:
    v = next(x for x in ed['verses'] if x['n'] == n)
    for h in 'ab':
        if re.search('ـ{2,}', v[h]):
            edit_half(ed, col, n, v[h], re.sub('ـ{2,}', '', v[h]))
    decide(dec, fid, cat(fid), 'fixed', 'Removed the long tatweel runs, which come from the PDF\'s line justification. Letters and marks are unchanged.')

for fid in ALREADY: decide(dec, fid, cat(fid), 'already', 'Already fixed in the app before this review was applied.')
for fid, note in DROP.items(): decide(dec, fid, cat(fid), 'dropped', note)
for fid in YA_REVERSED:
    decide(dec, fid, cat(fid), 'dropped', 'The PDF prints final ya in Qur\'an words dotless (ى). Gemini\'s change to a dotted ي goes against the PDF.')
for fid, q in ASK.items(): decide(dec, fid, cat(fid), 'ask', q)

missing = [i for i in rows if f"{i}~{rows[i]['category']}" not in dec]
print('A decided', sum(1 for k in dec if k.startswith('A-')), 'missing', missing)
save(ed, col); save_decisions(dec)
