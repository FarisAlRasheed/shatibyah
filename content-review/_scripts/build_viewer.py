"""Build data for content-review/viewer/index.html: merged findings, Claude spot-check verdicts,
PDF page images and before/after audio snippets."""
import json, glob, re, subprocess, os, collections
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
OUT = 'content-review/viewer'
rows = [json.loads(l) for l in open('content-review/findings.jsonl')]
ed = {v['n']: v for v in json.load(open('data/editions/qasim/edition.json'))['verses']}
col = json.load(open('data/editions/qasim/colors.json'))
vp = json.load(open('content-review/_ref/verse-pages.json'))['verses']
rec = {v['n']: v for v in json.load(open('data/reciters/mahmud-haleem/reciter.json'))['verses']}
blocks = {}
for f in glob.glob('data/commentaries/wafi/s*.json'):
    for b in json.load(open(f))['blocks']: blocks[b['id']] = b

# Claude's spot-check verdicts (2026-11-27)
CL = {}
def mark(ids, v, why):
    for i in ids: CL[i] = {'v': v, 'why': why}
mark(['A-545-b-1','A-859-a-1','A-219-a-1','A-846-b-1'], 'wrong', 'Checked the PDF page: the word is printed with a dotless ى, as the project rule for Qur\'an words says. The finding misreads the PDF.')
mark(['A-933-a-1'], 'wrong', 'Checked the PDF page: it prints حِمَى without tanwin. The finding misquotes the PDF.')
REV = ['A-185-b-2','A-545-a-1','A-545-b-2','A-586-b-1','A-605-b-1','A-611-b-1','A-631-a-1','A-855-b-2','A-870-a-1','A-870-a-2','A-871-b-1','A-886-a-1','A-886-a-2','A-892-b-1','A-931-b-1','A-931-b-2','A-944-a-1','A-944-a-2','A-944-b-1']
mark(REV, 'likely-wrong', 'Same pattern as the ones checked on the PDF: it turns a dotless ى in a Qur\'an word into a dotted ي. The PDF prints these dotless. Not opened one by one.')
mark(['A-788-a-1','A-486-b-1','A-950-a--','A-315-b--','A-1073-b--'], 'right', 'Checked: the fix is correct.')
mark(['B-35-a-R0','B-187-b-R3','B-legend-دمشقي','B-40-b-R2','B-392-b-R5','B-777-b-R4','B-621-b-R2'], 'right', 'Checked: the fix is correct.')
mark(['B-1067-b-R5'], 'debatable', 'The red covers the whole لا ligature in the PDF too. Trimming it to ل is defensible but cosmetic.')
for i in ['C-433-a-G0','C-272-a-G0','C-778-b-G2','C-613-a-G0','C-198-a-G0','C-785-a-G2','C-304-a-G0','C-417-a-G1','C-859-a-G2','C-855-b-G3','C-804-b-G2','C-203-a-G0','C-797-b-G3','C-807-a-G0']:
    CL[i] = {'v': 'right', 'why': 'Checked against the Mushaf and the poem: the fix is correct.'}
CL['C-797-b-G3']['why'] = 'Correct that the ruling covers An-Nur 24:45, but the poem names An-Nur in the next verse (798), so adding it here is a choice.'
for i in ['D-b247---P1','D-b46---P3','D-b146---breaks','D-b42---breaks','D-b374---P7','D-b1053---P16','D-b91---P8','D-b177---b177-garbage','D-b253---b253','D-b98---b98-breaks','D-b359---P16','D-b81---P2','D-b393---P2','D-b192---P11']:
    CL[i] = {'v': 'right', 'why': 'Checked against the stored text, the poem and the Turath source: the fix is correct.'}
for i in ['E-ui---src/sheets.tsx:295','E-all-010','E-code-ابنالعل---legend','E-all-001','E-all-008','E-all-009','E-all-011']:
    CL[i] = {'v': 'right', 'why': 'Checked in the source code: the problem is real.'}
CL['E-all-007'] = {'v': 'debatable', 'why': '«التلاوة» for a recited poem is a style choice, not an error.'}
for i in ['F-652-a--','F-968---','F-625-b--','F-1115---','F-476-a--','F-475-b--','F-829---','F-1121---']:
    CL[i] = {'v': 'right', 'why': 'Checked with speech recognition and the measured silences: the new time sits in the real pause between verses.'}

# merge duplicates (run1/run2/agreed) on the same item and category
groups = collections.OrderedDict()
for r in rows:
    key = (r['track'], r['verse'], r['half'], r['item'], r['category']) if r['track'] in 'BC' else (r['id'], r['run'])
    groups.setdefault(key, []).append(r)

def spans(n):
    v = ed.get(n)
    if not v: return None
    out = {}
    for h in 'ab':
        out[h] = {'t': v[h], 's': [[s['s'], s['e'], s['k']] for s in col['verses'].get(str(n), []) if s['h'] == h]}
    return out

items = []; pages = set(); audio_jobs = []
for key, rs in groups.items():
    if all(r['tiebreak'] == 'not-real' for r in rs): continue
    r = next((x for x in rs if x['tiebreak'] != 'not-real'), rs[0])
    t = r['track']; n = r['verse'] if isinstance(r['verse'], int) else None
    it = {k: r[k] for k in ('id','track','verse','half','item','category','severity','confidence','current','proposed','evidence','reasoning','group')}
    it['tb'] = r['tiebreak']
    alts = []
    for x in rs:
        if x is r: continue
        if x['proposed'] != r['proposed'] or x['current'] != r['current']:
            alts.append({'run': x['run'], 'current': x['current'], 'proposed': x['proposed'], 'reasoning': x['reasoning'], 'tb': x['tiebreak']})
    if alts: it['alts'] = alts
    it['runs'] = sorted({x['run'] for x in rs})
    if r['id'] in CL: it['claude'] = CL[r['id']]
    if t in 'ABC' and n and n in ed:
        it['verseText'] = spans(n)
        p = vp.get(str(n))
        if p: it['page'] = p['pdf']; it['printed'] = p['printed']; pages.add(p['pdf'])
    if t == 'D':
        bid = r['id'].split('-')[1]
        b = blocks.get(bid)
        if b:
            m = re.match(r'P(\d+)$', r['item'] or '')
            it['block'] = {'id': bid, 'from': b.get('from'), 'to': b.get('to'), 'page': b.get('page')}
            if m and int(m.group(1)) < len(b['text']):
                i = int(m.group(1))
                it['block']['pieces'] = [[j, b['text'][j]] for j in range(max(0, i-1), min(len(b['text']), i+2))]
                it['block']['focus'] = i
    if t == 'F' and n in rec:
        v = rec[n]
        nums = lambda s: [float(x) for x in re.findall(r'\d+\.\d+|\d+', s or '')]
        c, p = nums(r['current']), nums(r['proposed'])
        if len(c) >= 2 and len(p) >= 2:
            safe = re.sub(r'[^A-Za-z0-9]', '_', r['id'])
            it['audio'] = {'file': v['file'], 'cur': c[:2], 'new': p[:2], 'a': f'audio/{safe}_cur.mp3', 'b': f'audio/{safe}_new.mp3'}
            audio_jobs.append((v['file'], c[:2], f"{OUT}/audio/{safe}_cur.mp3"))
            audio_jobs.append((v['file'], p[:2], f"{OUT}/audio/{safe}_new.mp3"))
    items.append(it)

DEC = json.load(open('content-review/decisions.json')) if os.path.exists('content-review/decisions.json') else {}
for it in items:
    d = DEC.get(f"{it['id']}~{it['category']}")
    if d: it['outcome'] = d
SEV = {'high': 0, 'medium': 1, 'low': 2}
items.sort(key=lambda x: ('ABCDEF'.index(x['track']), x['verse'] if isinstance(x['verse'], int) else 99999, SEV.get(x['severity'], 3)))
with open(f'{OUT}/findings.json', 'w') as f:
    f.write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in items) + '\n]\n')
print('items', len(items), collections.Counter(x['track'] for x in items), 'pages', len(pages), 'audio', len(audio_jobs))
for p in sorted(pages):
    dst = f'{OUT}/pages/p{p:03d}.jpg'
    if not os.path.exists(dst):
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '55', '--resampleWidth', '900',
                        f'content-review/_ref/pages/p{p:03d}.png', '--out', dst], capture_output=True)
for file, (s, e), dst in audio_jobs:
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(s), '-to', str(e), '-i',
                    f'data/reciters/mahmud-haleem/audio/{file}.mp3', '-ac', '1', '-b:a', '48k', dst])
