import asyncio
import json
from pathlib import Path

ROOT = Path(WORKSPACES[0])
MANIFEST = json.loads((ROOT / 'content-review/pack/audit/manifest.json').read_text(encoding='utf-8'))
ITEMS = MANIFEST['items']
PARTS = MANIFEST['parts']
preferred_model = args.get('model', 'flash')
batch_size = int(args.get('batch_size', 3))

ALLOWED_CATS = {
    'A': 'letter, vowel, shadda, tanwin, word-missing, word-extra, word-order, half-split, numbering',
    'B': 'missing-span, extra-span, span-extent, wrong-label, not-a-code, legend',
    'C': 'missing-span, extra-span, span-extent, wrong-ayah, wrong-surah, ambiguous-ayah, wrong-note, missing-places, wrong-join',
    'D': 'fidelity-ours, fidelity-source, wrong-block, wrong-intro, wrong-parts, garbage, contradiction-opinion',
    'E': 'title, range, legend, surah-name, ui-text',
    'F': 'wrong-verse, cut-start, cut-end, bleed-prev, bleed-next, includes-title, missing-audio',
}


def make_prompt(track):
    parts_str = '\n'.join(f"- `{p}`" for p in PARTS[track])
    items = ITEMS[track]
    out_dir = ROOT / 'content-review/out/audit' / track
    out_dir.mkdir(parents=True, exist_ok=True)
    extra = ''
    if track in ('A', 'B', 'C'):
        extra = "- Read EVERY PDF PNG image (`content-review/_ref/pages/pNNN.png`) listed in your audit pack parts! Also consult `content-review/pack/legend.md` for B."
    elif track == 'E':
        extra = "- Read EVERY PDF PNG (`content-review/_ref/pages/pNNN.png`) referenced by your sampled sections (plus `p177.png`–`p178.png` TOC) and `content-review/pack/legend.md` for codes; verify titles/ranges against PDF, codes against vv. 45–66, surahs against Mushaf order, UI strings for spelling/grammar."
    elif track == 'F':
        extra = "- Listen directly via `read_file` (in parallel batches of 20 clips) to EVERY `content-review/_ref/clips/vNNNN.mp3` listed in your audit pack!"

    return f"""# YOUR TASK: Phase 3 Blind 5% Audit — Track {track} ({len(items)} items previously marked ✓)

**INDEPENDENCE RULE:** Do NOT read anything inside `content-review/out/`! You are auditing a 5% sample of items that Phase 2 reviewers marked clean (`✓`). Your job is to catch any **missed defects** blindly against ground truth.

## Audit Pack Part Files (`<38 KB` each — batch-read ALL in Turn 1):
{parts_str}

## Ground Truth & Rules
1. Follow the strict authority order: `sources/qasim.pdf` PNGs > Uthmani Mushaf (`quran-uthmani.txt` / `quran-simple-clean.txt`) > الوافي (`Wafi Compact`).
2. Ignore pure style differences (sukun on ال lam, ى vs ا at rhyme, Uthmani marks in Qur'an words).
3. {extra}
4. Allowed categories for Track {track}: `{ALLOWED_CATS[track]}`.

## Output Format (write BOTH files ONLY inside `{out_dir}/`)
1. `{out_dir}/findings.jsonl` — one JSON object per **missed** defect discovered (create an empty file if 0 missed defects!):
```json
{{"id":"AUDIT-{track}-<verse_or_block_or_item>","track":"{track}","chunk":"<chunk>","run":"audit","verse":123,"half":"-","item":"-","category":"...","severity":"high|medium|low","confidence":0.9,"current":"...","proposed":"...","evidence":"...","reasoning":"..."}}
```
2. `{out_dir}/coverage.md` — one line per audited item (`<chunk>:<item> ✓` or `<chunk>:<item> ✗ <count>`), ending with `reached {len(items)} of {len(items)}`.

Then call `finish` with a concise summary stating exact `audited_count` and `missed_count` (and list any chunks where a real miss occurred).
"""


tracks = args.get('tracks', ['A', 'B', 'C', 'D', 'E', 'F'])
todo = [tr for tr in tracks if not (ROOT / 'content-review/out/audit' / tr / 'coverage.md').exists()]
phase(f"Phase 3 5% Audit ({len(todo)} tracks, batch={batch_size}, model={preferred_model})")


async def run_one(tr):
    models_to_try = [preferred_model, 'pro', 'flash_lite'] if preferred_model == 'flash' else [preferred_model, 'flash', 'flash_lite']
    last_err = None
    for attempt, mdl in enumerate(models_to_try):
        try:
            res = await agent(
                prompt=make_prompt(tr),
                schema={'type': 'string'},
                role=f"Phase 3 Audit Track {tr}",
                type_name='reviewer',
                model=mdl,
                workspace='inherit',
            )
            log(f"DONE Audit-{tr} ({mdl}): {str(res)[:160]}")
            return {'track': tr, 'status': 'ok', 'model': mdl, 'summary': str(res)}
        except Exception as e:
            last_err = str(e)
            if (ROOT / 'content-review/out/audit' / tr / 'coverage.md').exists():
                return {'track': tr, 'status': 'ok_recovered', 'model': mdl}
            if ('429' in last_err or 'RESOURCE_EXHAUSTED' in last_err) and attempt < len(models_to_try) - 1:
                await asyncio.sleep(10 * (attempt + 1))
                continue
            return {'track': tr, 'status': 'error', 'error': last_err}
    return {'track': tr, 'status': 'error', 'error': last_err}


results = []
for i in range(0, len(todo), batch_size):
    batch = todo[i:i + batch_size]
    log(f"Launching audit batch: {batch}")
    results.extend(await parallel(batch, run_one))

out_log = ROOT / 'content-review/out/_wf_phase3_audit.json'
out_log.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8')
print("Audit results:", [(r['track'], r['status']) for r in results])
