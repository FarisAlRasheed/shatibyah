"""Second pass on the Qur'an-place and note findings still waiting on the user, using three explanations:
al-Wafi, إبراز المعاني (Abu Shama) and سراج القارئ (Ibn al-Qasih).

The rule is unchanged. A place is set only when one of these books quotes words found only in that
ayah, or quotes them and names the surah, or names the surah where the word occurs once. A place
Gemini would remove stays if any book quotes it. «حيث وقع» changes only where a book says so about
this word.
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
src = open(os.path.join(os.path.dirname(__file__), 'apply_C.py')).read()
exec(src.split('ed, col = load(); dec = decisions()')[0])  # helpers: evidence, quoted, ctx, refs, span_for, ...
import commentaries as CM
import difflib

ed, col = load(); dec = decisions()
V = {v['n']: v for v in ed['verses']}
items = [x for x in json.load(open(P('content-review/viewer/findings.json'))) if x['track'] == 'C']
PLACE = {'missing-places', 'wrong-surah', 'wrong-ayah', 'ambiguous-ayah'}
HAYTH = re.compile('حيث وقع|حيث جاء|كيف وقع|كيف جاء|حيث ورد|حيث وردت|جميع القران|القران كله|في كل القران|اين وقع|كيف اتي|حيث اتي|حيث كان')
stats = {}
def tally(k): stats[k] = stats.get(k, 0) + 1
def note_in(prop):
    m = re.search(r'note\s*[:=]\s*["«“]([^"»”]+)["»”]', prop)
    return m.group(1).strip() if m else None

def sources(n):
    out = {'al-Wafi': wafi_for(n)}
    for b in CM.BOOKS:
        if os.path.isdir(P(CM.BOOKS[b])):
            w = CM.window(b, n)
            if w.strip(): out[b] = w
    return out

def word_in_ayah(word, ref):
    a = Q.get(ref); ws = norm(word).split()
    if not a or not ws: return False
    t = strip_pre(max(ws, key=len))
    return any(difflib.SequenceMatcher(None, t, strip_pre(w)).ratio() >= 0.8 for w in a)

def ev_any(word, ref, S, n=None):
    for b in CM.BOOKS:
        if n is not None and ref in CM.cited_refs(b, n) and word_in_ayah(word, ref):
            return f"{b} cites [{NAMES[ref[0]-1]}: {ref[1]}]"
    for name, text in S.items():
        e = evidence(word, ref, text)
        if e: return f"{name}: {e.replace('al-Wafi ', '')}"
    return None

fmt = lambda rs: ', '.join(f'{a}:{b}' for a, b in rs) or 'none'
for f in items:
    key = f"{f['id']}~{f['category']}"
    d = dec.get(key)
    if not d or d['status'] != 'ask': continue
    cat = f['category']; n = f['verse']
    if cat not in PLACE and cat != 'wrong-note': continue
    s, word = span_for(f)
    if s is None: continue
    S = sources(n)
    cur = [tuple(x) for x in (s.get('q') or [])]
    prop = list(dict.fromkeys(refs(f['proposed'])))
    if prop and set(prop) == set(cur):
        decide(dec, f['id'], cat, 'fixed', 'Already set by another finding on the same word.'); tally('dup'); continue
    new_note = note_in(f['proposed'])
    if prop and (cat in PLACE or prop != cur):
        ev = {r: ev_any(word, r, S, n) for r in prop}
        removed = [r for r in cur if r not in prop]
        kept_by = [r for r in removed if any(quoted(word, r, t)[0] for t in S.values()) or any(r in CM.cited_refs(b, n) and word_in_ayah(word, r) for b in CM.BOOKS)]
        if all(ev.values()) and not kept_by:
            s['q'] = [list(r) for r in prop]
            s['x'] = ' · '.join(ctx(r, word) for r in prop)
            if cat == 'wrong-note' and new_note and 'حيث وقع' not in new_note: s['note'] = new_note
            decide(dec, f['id'], cat, 'fixed', 'Places set from the explanations. ' + '; '.join(f'{a}:{b}: {e}' for (a, b), e in ev.items()) + '.')
            tally('place-fixed'); continue
        if kept_by and not any(ev.values()):
            decide(dec, f['id'], cat, 'dropped', f"The explanations quote {fmt(kept_by)}, which Gemini would remove, and none of them names its new places. The stored places are kept.")
            tally('place-dropped'); continue
        miss = [r for r, e in ev.items() if not e]
        decide(dec, f['id'], cat, 'ask', f"None of the three explanations (al-Wafi, Abu Shama, Ibn al-Qasih) clearly names {fmt(miss)}."
               + (f" They do quote {fmt(kept_by)}, which Gemini would remove." if kept_by else '') + f" Gemini: {fmt(prop)}. Now: {fmt(cur)}.")
        tally('place-ask'); continue
    if cat == 'wrong-note':
        key_w = strip_pre(max(norm(word).split() or [''], key=len))
        says = []
        for name, text in S.items():
            for sent in re.split(r'[.،؛]', text):
                if HAYTH.search(sent) and key_w and len(key_w) >= 2 and key_w in sent: says.append(name); break
        cur_note = s.get('note') or ''
        if new_note == 'حيث وقع' and 'حيث وقع' not in cur_note and says:
            s['note'] = 'حيث وقع'; decide(dec, f['id'], cat, 'fixed', f"{says[0]} says the ruling applies wherever this word occurs. The note is now «حيث وقع»."); tally('note-fixed'); continue
        if 'حيث وقع' in cur_note and new_note is not None and 'حيث وقع' not in new_note and says:
            decide(dec, f['id'], cat, 'dropped', f"{says[0]} says the ruling applies wherever this word occurs, so «حيث وقع» stays."); tally('note-dropped'); continue
        tally('note-ask')

save(ed, col); save_decisions(dec)
print(stats)
