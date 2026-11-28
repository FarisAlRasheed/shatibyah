"""Track C leftovers: where Gemini's places aren't backed but an explanation backs the stored place, keep it (drop the finding)."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
src = open(os.path.join(os.path.dirname(__file__), 'apply_C2.py')).read()
pre, body = src.rsplit('ed, col = load(); dec = decisions()', 1)
exec(pre)
ed, col = load(); dec = decisions()
exec(body.split('fmt = lambda')[0])  # helpers (sources, ev_any, ...) defined before apply_C2's loop
stats = {}
for f in [x for x in json.load(open(P('content-review/viewer/findings.json'))) if x['track'] == 'C']:
    key = f"{f['id']}~{f['category']}"
    if dec.get(key, {}).get('status') != 'ask' or not dec[key]['note'].startswith('None of the three'): continue
    s, word = span_for(f)
    if s is None: continue
    n = f['verse']; S = sources(n)
    cur = [tuple(x) for x in (s.get('q') or [])]
    if not cur: continue
    ev = {r: ev_any(word, r, S, n) for r in cur}
    if all(ev.values()):
        decide(dec, f['id'], f['category'], 'dropped', 'The explanations back the stored place, not Gemini\'s: ' + '; '.join(f'{a}:{b}: {e}' for (a, b), e in ev.items()) + '.')
        stats['kept'] = stats.get('kept', 0) + 1
    else: stats['ask'] = stats.get('ask', 0) + 1
save_decisions(dec); print(stats)
