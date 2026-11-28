"""Last pass (2026-11-28): the user asked me to settle the remaining items myself.

Qur'an places: set from al-Wafi's own wording for the verse (it names the surahs or quotes the
ayah), read by hand where the automatic matcher was too strict. al-Wafi wording: checked against
the printed book (sources/wafi-print.pdf).
"""
import json, glob, sys, os, difflib
sys.path.insert(0, os.path.dirname(__file__))
src = open(os.path.join(os.path.dirname(__file__), 'apply_C.py')).read()
exec(src.split('ed, col = load(); dec = decisions()')[0])

KEEP = object()
W = 'al-Wafi'
# key: (status, places or KEEP, note or KEEP, reason)
C = {
 'C-129-a-G0~ambiguous-ayah': ('dropped', KEEP, KEEP, 'The poem\'s example is «هو ومن», which is 16:76 «هو ومن يأمر بالعدل». 2:249 is «هو والذين».'),
 'C-153-a-G0~wrong-surah': ('fixed', [(3,129),(5,18),(5,40),(29,21),(48,14)], KEEP, f'{W} names the five places: Al Imran, two in al-Ma\'ida, al-Fath and al-\'Ankabut; 2:284 is the jussive one, not this rule.'),
 'C-153-a-G0~wrong-ayah': ('fixed', [(3,129),(5,18),(5,40),(29,21),(48,14)], KEEP, f'{W} names the five places.'),
 'C-154-b-G1~wrong-ayah': ('fixed', [(3,191)], KEEP, f'2:17 is «نارا», not this word. {W}\'s example is «فقنا عذاب النار ربنا» (3:191), not Gemini\'s 2:39.'),
 'C-157-b-G3~wrong-surah': ('fixed', [(19,29)], None, f'{W}\'s example is «في المهد صبيا» (19:29); in 3:46 there is no idgham.'),
 'C-157-b-G3-2~wrong-note': ('fixed', KEEP, None, 'A single example, so «حيث وقع» is removed.'),
 'C-157-b-G4~wrong-ayah': ('fixed', [(41,28)], None, f'{W}\'s example is «دار الخلد جزاء» (41:28).'),
 'C-172-a-G0~wrong-ayah': ('fixed', [(2,285)], KEEP, f'2:8 is «آمنا». {W}\'s example is «آمن الرسول» (2:285).'),
 'C-172-b-G2~wrong-surah': ('fixed', [(21,99)], None, f'{W} quotes «لو كان هؤلاء آلهة ما وردوها» (21:99).'),
 'C-172-b-G2-3~wrong-note': ('fixed', KEEP, None, 'A single quoted phrase, so «حيث وقع» is removed.'),
 'C-172-b-G5~wrong-surah': ('fixed', [(3,193)], KEEP, f'{W} quotes «ينادي للإيمان» (3:193).'),
 'C-218-b-G3~wrong-surah': ('fixed', [(7,111),(26,36)], KEEP, f'{W}: «أرجئه بالأعراف والشعراء».'),
 'C-218-b-G3-2~missing-places': ('fixed', [(7,111),(26,36)], KEEP, f'{W}: «أرجئه بالأعراف والشعراء».'),
 'C-222-a-G1~wrong-ayah': ('dropped', KEEP, KEEP, f'{W} says «بئس حيث جاء»; the stored 2:102 «لبئس ما» is one of the places, so it stands as the example.'),
 'C-228-a-G1~wrong-ayah': ('fixed', [(2,48)], KEEP, '2:20 is «شيء»; the word here is «شيئا», first at 2:48.'),
 'C-229-a-G1~wrong-ayah': ('fixed', [(2,48)], KEEP, '2:20 is «شيء»; the word here is «شيئا», first at 2:48.'),
 'C-273-b-G3-2~wrong-note': ('fixed', [(13,16)], None, 'The poem says «وفي الرعد هل»: the one place is «هل تستوي الظلمات» (13:16), so the place is set and «حيث وقع» removed.'),
 'C-279-b-G4~missing-places': ('fixed', [(7,43),(43,72)], KEEP, f'{W}: «أورثتموها في الأعراف والزخرف».'),
 'C-279-b-G4~wrong-note': ('fixed', [(7,43),(43,72)], KEEP, f'{W} names both places; they are now set.'),
 'C-282-a-G2~wrong-surah': ('fixed', [(19,1)], KEEP, f'{W}: «كهيعص أول مريم».'),
 'C-293-a-G0~wrong-ayah': ('fixed', [(2,143)], KEEP, f'{W} lists هدى among the verbs; 2:2 is the noun «هدى». The first verb is «هدى الله» (2:143).'),
 'C-304-a-G0~missing-places': ('fixed', [(79,29),(79,46),(91,1)], KEEP, 'ضحاها occurs in three places, two already set; 79:46 is added.'),
 'C-317-a-G1~wrong-ayah': ('fixed', [(2,259)], KEEP, f'2:30 is «إني». {W}\'s example is «أنى يحيي هذه الله» (2:259).'),
 'C-322-a-G1~wrong-ayah': ('fixed', [(13,22)], KEEP, f'In 2:94 «الدار» is not with kasra. {W}\'s example is «عقبى الدار» (13:22).'),
 'C-323-a-G0~wrong-ayah': ('fixed', [(3,100)], KEEP, 'The word here is the indefinite «كافرين»; 2:34 is «الكافرين». Its first place is 3:100.'),
 'C-325-b-G2~wrong-ayah': ('fixed', [(14,48)], KEEP, '6:18 is «القاهر». The rule needs «القهار» with kasra; its first place is 14:48 (12:39 has a damma).'),
 'C-386-a-G3~wrong-note': ('dropped', KEEP, KEEP, '«لم» occurs in many places (the first is 2:91, not 3:65); the stored 61:2 is a valid example, and «بم» 27:35 is right.'),
 'C-394-b-G4~wrong-surah': ('fixed', [(18,102)], None, f'{W}: «من دوني أولياء بالكهف» (18:102).'),
 'C-417-a-G1~missing-places': ('fixed', [(14,22),(38,69)], KEEP, f'{W}: «وما كان لي عليكم بإبراهيم، ما كان لي من علم بص».'),
 'C-438-b-G5~missing-places': ('fixed', [(22,44),(34,45),(35,26),(67,18)], None, f'{W}: «فكيف كان نكير في الحج وسبأ وفاطر والملك».'),
 'C-460-a-G0~missing-places': ('fixed', [(2,62),(22,17)], KEEP, f'{W}: «والصابئين في البقرة والحج».'),
 'C-460-a-G1~wrong-surah': ('fixed', [(5,69)], KEEP, f'{W}: «والصابئون في العقود» (al-Ma\'ida).'),
 'C-468-a-G1-2~wrong-note': ('fixed', [(4,153)], 'حيث وقع', f'{W} makes it general and gives «أن تنزل عليهم» (4:153) as the example; 17:93 is one of the exceptions.'),
 'C-476-b-G1~missing-places': ('fixed', [(2,117),(3,47),(19,35),(40,68)], KEEP, f'{W} names al-Baqara, the first in Al Imran, Maryam and Ghafir for this verse; al-Nahl and Ya-Sin come in the next verse.'),
 'C-496-b-G6~wrong-surah': ('fixed', [(17,21)], KEEP, f'{W}: «محظورا انظر في الإسراء».'),
 'C-572-b-G3-2~wrong-note': ('fixed', [(18,18)], None, '«رعبا» occurs only in al-Kahf 18:18; 3:151 is «الرعب».'),
 'C-574-a-G2~wrong-surah': ('fixed', [(19,23)], KEEP, '3:144 is «مات». «مت» first occurs at 19:23; al-Wafi says wherever it occurs.'),
 'C-582-b-G3~wrong-ayah': ('fixed', [(3,184)], KEEP, f'{W}: «وبالزبر وبالكتاب» is 3:184.'),
 'C-609-a-G0~wrong-ayah': ('fixed', [(4,135)], KEEP, '4:6 is «وابتلوا»; «تلووا» is 4:135.'),
 'C-614-a-G0~missing-places': ('fixed', [(5,2),(5,8)], KEEP, f'{W}: «شنآن قوم في الموضعين».'),
 'C-636-a-G2~missing-places': ('fixed', [(6,32),(7,169),(12,109),(36,68)], KEEP, f'{W} names Ya-Sin «أفلا يعقلون وما علمناه الشعر» (36:68) with the others.'),
 'C-659-a-G0~missing-places': ('fixed', [(6,109),(45,6)], KEEP, f'{W}: «تؤمنون في الشريعة» (al-Jathiya 45:6).'),
 'C-696-b-G2~wrong-ayah': ('fixed', [(7,141)], KEEP, 'Ibn Amir\'s «أنجاكم» is 7:141; 7:165 is «أنجينا».'),
 'C-700-a-G0~wrong-ayah': ('fixed', [(7,149)], KEEP, f'{W} quotes «لئن لم ترحمنا ربنا وتغفر لنا» (7:149).'),
 'C-701-a-G1~missing-places': ('fixed', [(7,150),(20,94)], KEEP, f'{W}: «قال ابن أم هنا، قال يا بن أم في طه».'),
 'C-708-a-G0~wrong-ayah': ('fixed', [(7,172),(7,173)], KEEP, f'{W} quotes «أن يقولوا يوم القيامة … أو يقولوا إنما أشرك».'),
 'C-720-a-G0~missing-places': ('fixed', [(8,59),(24,57)], KEEP, f'{W} names al-Anfal and al-Nur «لا يحسبن الذين كفروا معجزين».'),
 'C-738-b-G4~missing-places': ('fixed', [(20,1),(26,1),(27,1),(28,1)], KEEP, f'{W}: «طه، طسم أول الشعراء والقصص، طس النمل».'),
 'C-738-b-G5~wrong-surah': ('fixed', [(36,1)], KEEP, f'{W}: for this group «ألف يا من يس»; the يا of كهيعص belongs to another verse.'),
 'C-764-a-G0~missing-places': ('fixed', [(11,69),(51,25)], KEEP, 'The poem says «وفوق الطور»: al-Dhariyat, «قال سلام» 51:25.'),
 'C-773-a-G0~missing-places': ('fixed', [(12,10),(12,15)], KEEP, 'The poem says «في الحرفين», and «غيابت» occurs only at 12:10 and 12:15.'),
 'C-782-a-G0~missing-places': ('fixed', [(12,87),(13,31)], KEEP, 'The poem says «معا»: «لا ييأس» 12:87 and «أفلم ييأس» 13:31.'),
 'C-783-a-G0~missing-places': ('fixed', [(12,109),(16,43),(21,7)], KEEP, f'{W}: here, in al-Nahl, and the first in al-Anbiya.'),
 'C-783-b-G2~wrong-surah': ('fixed', [(21,25)], KEEP, f'{W}: «إلا نوحي إليه» is the second place in al-Anbiya (21:25).'),
 'C-797-a-G2~missing-places': ('fixed', [(14,19),(24,45)], KEEP, f'{W}: «خلق السماوات» here and «والله خلق كل دابة» in al-Nur.'),
 'C-797-b-G3~missing-places': ('fixed', [(14,19),(24,45)], KEEP, f'{W}: here and in al-Nur.'),
 'C-810-b-G3~missing-places': ('fixed', [(16,48),(16,79)], KEEP, f'{W}: «أولم تروا إلى ما خلق الله» and the last, «ألم تروا إلى الطير».'),
 'C-825-b-G4~wrong-ayah': ('fixed', [(17,68)], KEEP, f'{W} quotes «أو يرسل عليكم حاصبا» (17:68).'),
 'C-825-b-G5~wrong-ayah': ('fixed', [(17,69)], KEEP, f'{W} quotes «فيرسل عليكم قاصفا» (17:69).'),
 'C-895-a-G0~missing-places': ('fixed', [(22,23),(35,33)], KEEP, f'{W}: «في هذه السورة وفي سورة فاطر».'),
 'C-901-a-G0~missing-places': ('fixed', [(22,51),(34,5),(34,38)], KEEP, 'The poem says «وفي سبأ حرفان معها»: 22:51 with 34:5 and 34:38.'),
 'C-956-b-G1~wrong-ayah': ('fixed', [(29,58)], KEEP, '«لنبوئنهم من الجنة غرفا» is 29:58.'),
 'C-972-b-G4~wrong-surah': ('fixed', [(33,31)], KEEP, f'{W}: «ويعمل صالحا ويؤتها» is al-Ahzab 33:31.'),
 'C-1009-b-G3-1~wrong-ayah': ('fixed', [(39,11),(39,13)], KEEP, f'{W}\'s ya\'at of al-Zumar: «إني أمرت» and «إني أخاف».'),
 'C-1080-a-G0~wrong-surah': ('fixed', [(69,42)], KEEP, f'{W}: «قليلا ما يذكرون» in al-Haqqa (69:42).'),
 'C-1108-b-G5~wrong-surah': ('fixed', [(88,11)], KEEP, '«لا تسمع فيها لاغية» is al-Ghashiya 88:11.'),
 'C-1116-a-G2~missing-places': ('fixed', [(98,6),(98,7)], KEEP, f'{W}: «شر البرية … خير البرية».'),
}
ed, col = load(); dec = decisions()
import wafi_ayah_check as WA; WA.col = col['verses']  # span_for must hand back spans from the copy that gets saved
F = {f"{x['id']}~{x['category']}": x for x in json.load(open(P('content-review/viewer/findings.json')))}
for key, (st, q, note, why) in C.items():
    f = F[key]; s, word = span_for(f)
    if st == 'fixed':
        if q is not KEEP:
            s['q'] = [list(r) for r in q]
            s['x'] = ' · '.join(ctx(r, word) for r in q)
            for r in q:
                if r not in Q: print('MISSING ayah', key, r)
        if note is not KEEP:
            if note: s['note'] = note
            else: s.pop('note', None)
    decide(dec, f['id'], f['category'], st, why)
save(ed, col)

# al-Wafi wording (D)
FILES = sorted(glob.glob(P('data/commentaries/wafi/s*.json'))); books = {f: json.load(open(f)) for f in FILES}
B = {b['id']: b for d in books.values() for b in d['blocks']}
def sub(bid, i, old, new):
    t = B[bid]['text'][i]
    if new in t and old not in t: return  # already applied
    assert old in t, (bid, i, old); B[bid]['text'][i] = t.replace(old, new, 1)
sub('b63', 3, 'في وَيُؤْثِرُونَ', 'في يُؤْثِرُونَ')
sub('b98', 15, 'والمقال', 'والمظلل')
sub('b168', 34, 'المرموز لها بالباء', 'المرموز لهما بالباء')
# i202 (the chapter summary) sits at the end of chapter 13 in the print (p. 90), after verse 201.
s13 = P('data/commentaries/wafi/s13.json'); s14 = P('data/commentaries/wafi/s14.json')
blk = next((b for b in books[s14]['blocks'] if b['id'] == 'i202'), None)
if blk:
    books[s14]['blocks'].remove(blk); blk['before'] = 200; books[s13]['blocks'].append(blk)
for fn, d in books.items():
    with open(fn, 'w') as fh: fh.write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
D = {
 'D-b63---P3~fidelity-source': ('fixed', 'The printed page (p. 29) has «يؤثرون» without the و; Gemini\'s «تؤثرون» is not what the book says.'),
 'D-b98---P15~fidelity-source': ('fixed', 'The printed word (p. 43) is damaged, but the book defines «المظلل» two lines above and the poem says «باسقا ومظللا». Now «والمظلل».'),
 'D-b168---P34~fidelity-source': ('fixed', 'The printed page (p. 74) has «المرموز لهما». Only that word changed.'),
 'D-i202---i202~wrong-intro': ('fixed', 'In the print (p. 90) the summary closes chapter 13, after verse 201. It now sits in chapter 13 and opens with verses 200–201.'),
 'D-803---P3~contradiction-opinion': ('dropped', 'The printed page (p. 303) has «وقرأ حفص: ما ننزل», as we do. We follow the print.'),
 'D-819---P3~fidelity-source': ('dropped', 'The printed page (p. 308) has «والباقين بكسر الخاء وسكون الطاء», as we do.'),
 'D-b244---P32~fidelity-source': ('dropped', 'The print (p. 119) has «الأوليان بالمائدة» with no gloss; Gemini\'s addition isn\'t in the book.'),
 'D-b259---P8~contradiction-opinion': ('dropped', 'The print (p. 130) has «قوله جلا تتمة البيت», as we do.'),
 'D-b385---b385~fidelity-source': ('dropped', 'The printed page (p. 183) has no explanation of «واد النمل» either, so nothing is added.'),
}
for key, (st, why) in D.items():
    i, cat = key.split('~'); decide(dec, i, cat, st, why)
save_decisions(dec)
print('asks left:', sum(1 for v in dec.values() if v['status'] == 'ask'))

# Hand fixes: context snippets the automatic picker got wrong, and the other half of words split
# across the two halves of a verse (both halves carry the same places).
ed, col = load(); V = col['verses']
def setx(n, i, q=None, x=None, note=KEEP):
    s = V[str(n)][i]
    if q is not None: s['q'] = [list(r) for r in q]
    if x is not None: s['x'] = x
    if note is not KEEP:
        if note: s['note'] = note
        else: s.pop('note', None)
def find(n, h, q0):
    return next(i for i, s in enumerate(V[str(n)]) if s['k'] == 'g' and s['h'] == h and [tuple(r) for r in s.get('q') or []][:1] == [q0])
setx(172, 1, [(21, 99)], 'لو كان هؤلاء آلهة', None)    # هؤلا|ء: one word over both halves
setx(172, 2, x='لو كان هؤلاء آلهة')
setx(172, 3, [(21, 99)], 'هؤلاء آلهة ما وردوها', None)  # al-Wafi's example is «هؤلاء آلهة»
setx(901, 1, [(22, 51), (34, 5), (34, 38)], 'آياتنا معاجزين أولئك · آياتنا معاجزين أولئك · آياتنا معاجزين أولئك')
setx(956, 0, x='لنبوئنهم من الجنة'); setx(956, 1, x='لنبوئنهم من الجنة')
setx(1116, 2, x='شر البرية · خير البرية'); setx(1116, 3, [(98, 6), (98, 7)], 'شر البرية · خير البرية')
FIXX = {273: ('b', (13, 16), 'أم هل تستوي الظلمات'), 282: ('a', (19, 1), 'كهيعص'),
        476: ('b', (2, 117), 'كن فيكون · كن فيكون · كن فيكون · كن فيكون'), 609: ('a', (4, 135), 'وإن تلووا أو'),
        700: ('a', (7, 149), 'لئن لم يرحمنا ربنا'), 782: ('a', (12, 87), 'إنه لا ييأس · أفلم ييأس الذين'),
        825: ('b', (17, 69), 'فيرسل عليكم قاصفا'), 1080: ('a', (69, 42), 'قليلا ما تذكرون')}
for n, (h, q0, x) in FIXX.items(): setx(n, find(n, h, q0), x=x)
i = find(738, 'b', (20, 1)); setx(738, i, x='طه · طسم · طس · طسم')
i = find(738, 'b', (36, 1)); setx(738, i, x='يس')
i = find(636, 'a', (6, 32)); setx(636, i, x='أفلا تعقلون · أفلا تعقلون · أفلا تعقلون · أفلا يعقلون', note='هنا، وفي الأعراف تحتها، وفي يوسف، وفي يس')
save(ed, col)
# v.157 «من العلم ما لك»: the exact phrase is 2:120 and 13:37; 19:43 is «من العلم ما لم».
ed, col = load(); V = col['verses']
i = next(i for i, s in enumerate(V['157']) if s['k'] == 'g' and s.get('q') and s['q'][0] == [2, 120])
V['157'][i]['q'] = [[2, 120], [13, 37]]; V['157'][i]['x'] = 'من العلم ما لك · من العلم ما لك'
save(ed, col)
