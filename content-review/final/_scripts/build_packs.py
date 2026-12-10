"""Build the inputs for the final review (2026-12-10).
text/pNNN.md  : app text of each PDF page (verses, headings, red/green words) for the image check
cards/vNNNN.md: every green card of a verse that no editor's [surah: ayah] reference confirms,
                with al-Wafi (Turath + printed OCR page), Abu Shama and Ibn al-Qasih text
cards_auto.json: cards confirmed by an editor reference (kept as they are)"""
import json, os, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'content-review/_scripts'))
import commentaries as C
import re
SURAHS = re.findall(r"'([^']+)'", re.search(r'export const SURAHS = \[(.*?)\]', open(os.path.join(ROOT, 'src/colors.tsx')).read(), re.S).group(1))
assert len(SURAHS) == 114
OUT = os.path.join(ROOT, 'content-review/final')
ed = json.load(open(f'{ROOT}/data/editions/qasim/edition.json'))
col = json.load(open(f'{ROOT}/data/editions/qasim/colors.json'))
pages = json.load(open(f'{ROOT}/data/editions/qasim/pages.json'))['pages']
V = {v['n']: v for v in ed['verses']}
Q = {}
for l in open(f'{ROOT}/content-review/_ref/quran-uthmani.txt'):
    if l.count('|') < 2: continue
    s, a, t = l.rstrip('\n').split('|', 2); Q[(int(s), int(a))] = t
wafi = {}
for f in glob.glob(f'{ROOT}/data/commentaries/wafi/s*.json'):
    for b in json.load(open(f))['blocks']:
        if 'from' not in b: continue
        for n in range(b['from'], b['to'] + 1): wafi.setdefault(n, []).append(b)

def cid(n, s): return f"{n}{s['h']}{s['s']}"

# ---- text pack
os.makedirs(f'{OUT}/text', exist_ok=True)
for p in pages:
    L = [f"# PDF page {p['pdf']} (printed {p['page']}) — verses {p['from']}–{p['to']}",
         f"Images: content-review/final/img/p{p['pdf']:03d}_top.png and _bot.png (they overlap a little)", '']
    for s in ed['sections']:
        if p['from'] <= s['start'] <= p['to'] or (s['start'] == p['to'] + 1 and False):
            L.append(f"Heading before verse {s['start']}: {s['title']}")
    L.append('')
    for n in range(p['from'], p['to'] + 1):
        v = V[n]; L.append(f"## {n}")
        for h in 'ab':
            L.append(f"{h}: {v[h]}")
            sp = sorted([s for s in col['verses'].get(str(n), []) if s['h'] == h], key=lambda s: s['s'])
            red = [v[h][s['s']:s['e']] for s in sp if s['k'] == 'r']
            gr = [v[h][s['s']:s['e']] for s in sp if s['k'] == 'g']
            if red: L.append('   red: ' + ' | '.join(red))
            if gr: L.append('   green: ' + ' | '.join(gr))
        L.append('')
    open(f"{OUT}/text/p{p['pdf']:03d}.md", 'w').write('\n'.join(L))

# ---- cards pack (grouped by al-Wafi block so each explanation appears once)
os.makedirs(f'{OUT}/cards', exist_ok=True)
for f in glob.glob(f'{OUT}/cards/*.md'): os.remove(f)
auto, todo, groups = {}, [], {}
def first_block(n):
    bs = wafi.get(n, [])
    return bs[0]['id'] if bs else f'none{n}'
for k, sp in sorted(col['verses'].items(), key=lambda kv: int(kv[0])):
    n = int(k)
    refs = set()
    for b in C.BOOKS: refs |= C.cited_refs(b, n)
    mine = []
    for s in sp:
        if s['k'] != 'g': continue
        qs = {tuple(x) for x in s.get('q', [])}
        if qs and qs <= refs: auto[cid(n, s)] = sorted(qs); continue
        mine.append(s)
    if mine:
        todo.append((n, len(mine)))
        groups.setdefault(first_block(n), []).append((n, mine, refs, sp))
CAP = 1500
for gi, (bid, items) in enumerate(groups.items(), 1):
    L = []
    pgs, seen = set(), set()
    for n, mine, refs, sp in items:
        v = V[n]
        L += [f"# Verse {n}", f"a: {v['a']}", f"b: {v['b']}",
              'Section: ' + ' / '.join(x['title'] for x in ed['sections'] if x['start'] <= n <= x['end']), '', '## Cards to judge']
        for s in mine:
            L.append(f"- id `{cid(n, s)}` word «{v[s['h']][s['s']:s['e']]}» (half {s['h']})")
            if s.get('q'):
                for (su, a) in s['q']:
                    L.append(f"    place: {SURAHS[su-1]} {su}:{a} — Mushaf: {Q.get((su, a), '?')}")
            else:
                L.append("    place: none (shown as «حرف», a letter, not a Qur'an word)")
            if s.get('x'): L.append(f"    quoted ayah text on card: ﴿{s['x']}﴾")
            if s.get('note'): L.append(f"    note on card: {s['note']}")
        others = [s for s in sp if s['k'] == 'g' and s not in mine]
        if others:
            L.append('(Other green words here, already confirmed by an editor reference: ' +
                     ', '.join(f"«{v[s['h']][s['s']:s['e']]}» {s['q']}" for s in others) + ')')
        L += ['', 'Editor [surah: ayah] references (Abu Shama / Ibn al-Qasih) for this verse: ' +
              (', '.join(f"{SURAHS[a-1]} {a}:{b}" for a, b in sorted(refs)) or 'none')]
        for b in C.BOOKS:
            w = C.window(b, n).strip()
            L += [f'{"إبراز المعاني (Abu Shama)" if b == "Abu Shama" else "سراج القارئ (Ibn al-Qasih)"} on verse {n}: ' + ((w[:CAP] + ' …') if len(w) > CAP else w or '(not found)')]
        L.append('')
        for b in wafi.get(n, []):
            if b['id'] in seen: continue
            seen.add(b['id']); pgs.add(b['page'])
            L += [f"## al-Wafi (Turath text) block {b['id']}, verses {b['from']}–{b['to']}, printed page {b['page']}"] + b['text'] + ['']
    L.append('Printed al-Wafi OCR (noisy, but keeps the print): ' + ', '.join(f'sources/wafi-print-ocr/p{p:03d}.txt' for p in sorted(pgs)))
    open(f'{OUT}/cards/g{gi:03d}_v{items[0][0]:04d}.md', 'w').write('\n'.join(L))
json.dump(auto, open(f'{OUT}/cards_auto.json', 'w'), ensure_ascii=False)
json.dump(todo, open(f'{OUT}/cards_todo.json', 'w'))
print('pages', len(pages), 'card verses', len(todo), 'cards to judge', sum(c for _, c in todo), 'auto-confirmed', len(auto))
