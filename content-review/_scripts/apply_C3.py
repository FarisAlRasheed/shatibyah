"""Third pass on Qur'an places still waiting on the user: Ibn al-Qasih's explicit ayah references.

The editor of سراج القارئ gives bracketed references such as [الكهف: ٤٢] under each verse. Gemini's
places are applied when every one of them is among those references (for an ayah that contains this
word) and no stored place being removed is among them.
"""
import json, sys, os, difflib
sys.path.insert(0, os.path.dirname(__file__))
src = open(os.path.join(os.path.dirname(__file__), 'apply_C.py')).read()
exec(src.split('ed, col = load(); dec = decisions()')[0])
import commentaries as CM

def word_in_ayah(word, ref):
    a = Q.get(ref); ws = norm(word).split()
    if not a or not ws: return False
    t = strip_pre(max(ws, key=len))
    return any(difflib.SequenceMatcher(None, t, strip_pre(w)).ratio() >= 0.8 for w in a)

ed, col = load(); dec = decisions(); stats = {}
fmt = lambda rs: ', '.join(f'{a}:{b}' for a, b in rs)
for f in [x for x in json.load(open(P('content-review/viewer/findings.json'))) if x['track'] == 'C']:
    key = f"{f['id']}~{f['category']}"
    if dec.get(key, {}).get('status') != 'ask' or f['category'] not in ('missing-places', 'wrong-surah', 'wrong-ayah', 'ambiguous-ayah', 'wrong-note'): continue
    s, word = span_for(f)
    if s is None: continue
    n = f['verse']
    cited = {r for b in CM.BOOKS for r in CM.cited_refs(b, n) if word_in_ayah(word, r)}
    cur = [tuple(x) for x in (s.get('q') or [])]
    prop = list(dict.fromkeys(refs(f['proposed'])))
    if not prop or not cited: continue
    if set(prop) == set(cur):
        decide(dec, f['id'], f['category'], 'fixed', 'Already set by another finding on the same word.'); stats['dup'] = stats.get('dup', 0) + 1; continue
    removed = [r for r in cur if r not in prop]
    if set(prop) <= cited and not any(r in cited for r in removed):
        s['q'] = [list(r) for r in prop]
        s['x'] = ' · '.join(ctx(r, word) for r in prop)
        decide(dec, f['id'], f['category'], 'fixed', f"Places set from Ibn al-Qasih's references for this verse: {fmt(prop)}.")
        stats['fixed'] = stats.get('fixed', 0) + 1
save(ed, col); save_decisions(dec); print(stats)
