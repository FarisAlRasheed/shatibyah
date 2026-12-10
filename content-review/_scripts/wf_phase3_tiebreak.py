import asyncio
import json
from pathlib import Path

ROOT = Path(WORKSPACES[0])
TASKS = json.loads((ROOT / 'content-review/_ref/tiebreak_tasks.json').read_text(encoding='utf-8'))
batch_size = int(args.get('batch_size', 6))
preferred_model = args.get('model', 'flash')


def is_done(t):
    vp = Path(t['out_dir']) / 'verdicts.jsonl'
    cp = Path(t['out_dir']) / 'coverage.md'
    if not (vp.exists() and cp.exists()):
        return False
    lines = [l for l in vp.read_text(encoding='utf-8').splitlines() if l.strip()]
    return len(lines) >= t['count']


todo = [t for t in TASKS if not is_done(t)]
phase(f"Phase 3 Tie-Break ({len(todo)}/{len(TASKS)} slices, batch={batch_size}, model={preferred_model})")


def make_prompt(t):
    pages_str = '\n'.join(f"- `{p}`" for p in t['pages']) or "- *(legend only)*"
    keys_str = '\n'.join(f"- `{k['key']}` (chunk `{k['chunk']}`, verse `{k['verse']}`, item `{k['item']}`)" for k in t['keys'])
    out_dir = t['out_dir']
    return f"""# YOUR TASK: Phase 3 Tie-Break Judge (`{t['id']}` — Track {t['track']}, {t['count']} cases)

You are an independent, authoritative tie-break judge for the Shatibiyyah reader app («حرز الأماني ووجه التهاني»).
Below are {t['count']} items where two independent reviewers (`run1` and `run2`) disagreed (or only one flagged an issue, or their proposed fixes differed).

## Authorities (Strict Order)
1. `sources/qasim.pdf` rendered PNG page images (listed in the pack & below) — PDF ink/text overrides everything.
2. Uthmani Mushaf (`content-review/_ref/quran-uthmani.txt` / `quran-simple-clean.txt`) — use `grep`/`python3` read-only if checking an alternate/general ayah place.
3. «الوافي في شرح الشاطبية» (`Wafi Compact` printed in each case). Contested choices: الوافي first, then إبراز المعاني / فتح الوصيد.
4. Legend & poem rules (vv. 45–66): `content-review/pack/legend.md` (read only if Track B or legend doubt).

## Files to Read (Batched cleanly in 1–2 parallel turns!)
- **Turn 1:** Call `read_file` on `{t['pack_path']}` AND the PDF PNG pages below (batch all PNGs cleanly across Turn 1 / Turn 2):
{pages_str}
- Also check `content-review/pack/legend.md` if Track B.

## Cases to Adjudicate (EXACTLY {t['count']} verdicts required — one JSON line per case below):
{keys_str}

## Verdict Schema & Rules
Write BOTH files inside `{out_dir}/` (and NEVER modify anything outside `{out_dir}/`):
1. `{out_dir}/verdicts.jsonl` — ONE valid JSON object per case in order:
```json
{{"key":"<exact key from list above>","track":"{t['track']}","chunk":"<chunk>","verse":108,"item":"G3","verdict":"real","preferred_run":"both","category":"ambiguous-ayah","severity":"medium","current":"...","proposed":"...","reason":"Concrete 1-2 sentence explanation citing PDF page / Mushaf surah:ayah / Wafi."}}
```
- `verdict` MUST be one of:
  - `"real"`: an actual defect/discrepancy exists in the app data (`colors.json`/`edition.json`/`legend`). Specify the canonical best `category`, `severity`, `current`, and settled `proposed` (and set `preferred_run` to `"run1"`, `"run2"`, `"both"`, or `"settled"`).
  - `"not-real"`: after checking the PDF page, Wafi, and Mushaf, the app data is actually right (the flagging reviewer erred or misread). Set `preferred_run` to `"neither"` (or whichever run marked OK).
  - `"can't-tell"`: genuinely ambiguous between authorities/printings even after checking PDF, Wafi, and Mushaf; explain clearly what would settle it.
- Keep `verse` as integer verse number (or `"-"` for `legend:*`).
2. `{out_dir}/coverage.md` — one line per case `<key> ✓ (<verdict>)`, ending with `reached {t['count']} of {t['count']}`.

Then call `finish` with a concise summary.
"""


async def run_one(t):
    models_to_try = [preferred_model, 'pro', 'flash_lite'] if preferred_model == 'flash' else [preferred_model, 'flash', 'flash_lite']
    last_err = None
    for attempt, mdl in enumerate(models_to_try):
        try:
            res = await agent(
                prompt=make_prompt(t),
                schema={'type': 'string'},
                role=f"Tie-break {t['id']} ({t['count']} cases)",
                type_name='reviewer',
                model=mdl,
                workspace='inherit',
            )
            log(f"DONE {t['id']} ({mdl}): {str(res)[:140]}")
            return {'id': t['id'], 'status': 'ok', 'model': mdl}
        except Exception as e:
            last_err = str(e)
            if is_done(t):
                log(f"RECOVERED {t['id']} from disk")
                return {'id': t['id'], 'status': 'ok_recovered', 'model': mdl}
            if ('429' in last_err or 'RESOURCE_EXHAUSTED' in last_err) and attempt < len(models_to_try) - 1:
                await asyncio.sleep(10 * (attempt + 1))
                continue
            log(f"ERR {t['id']}: {last_err}")
            return {'id': t['id'], 'status': 'error', 'error': last_err}
    return {'id': t['id'], 'status': 'error', 'error': last_err}


results = []
for i in range(0, len(todo), batch_size):
    batch = todo[i:i + batch_size]
    log(f"Launching tiebreak batch {i // batch_size + 1}: {[t['id'] for t in batch]}")
    results.extend(await parallel(batch, run_one))

out_log = ROOT / 'content-review/out/_wf_phase3_tiebreak.json'
out_log.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8')
ok_cnt = sum(1 for r in results if r['status'] in ('ok', 'ok_recovered'))
print(f"Tie-break complete: ok={ok_cnt}/{len(results)}")
