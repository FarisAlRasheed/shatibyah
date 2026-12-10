import asyncio
import json
from pathlib import Path

ROOT = Path(WORKSPACES[0])
TASKS = json.loads((ROOT / 'content-review/_ref/rerun_tasks.json').read_text(encoding='utf-8'))
batch_size = int(args.get('batch_size', 5))
preferred_model = args.get('model', 'flash')


def is_done(t):
    cov = Path(t['out_dir']) / 'coverage.md'
    fj = Path(t['out_dir']) / 'findings.jsonl'
    if not (cov.exists() and fj.exists()):
        return False
    lines = [l.strip() for l in cov.read_text(encoding='utf-8').splitlines() if l.strip()]
    return bool(lines and lines[-1].startswith('reached '))


todo = [t for t in TASKS if not is_done(t)]
phase(f"Phase 3 Audit Reruns ({len(todo)}/{len(TASKS)} tasks, batch={batch_size}, model={preferred_model})")


async def run_one(t):
    models_to_try = [preferred_model, 'pro', 'flash_lite'] if preferred_model == 'flash' else [preferred_model, 'flash', 'flash_lite']
    last_err = None
    for attempt, mdl in enumerate(models_to_try):
        try:
            res = await agent(
                prompt=t['prompt'],
                schema={'type': 'string'},
                role=t['role'],
                type_name='reviewer',
                model=mdl,
                workspace='inherit',
            )
            log(f"DONE {t['key']} ({mdl}): {str(res)[:160]}")
            return {'key': t['key'], 'status': 'ok', 'model': mdl, 'summary': str(res)}
        except Exception as e:
            last_err = str(e)
            if is_done(t):
                return {'key': t['key'], 'status': 'ok_recovered', 'model': mdl}
            if ('429' in last_err or 'RESOURCE_EXHAUSTED' in last_err) and attempt < len(models_to_try) - 1:
                await asyncio.sleep(10 * (attempt + 1))
                continue
            log(f"ERR {t['key']}: {last_err}")
            return {'key': t['key'], 'status': 'error', 'error': last_err}
    return {'key': t['key'], 'status': 'error', 'error': last_err}


results = []
for i in range(0, len(todo), batch_size):
    batch = todo[i:i + batch_size]
    log(f"Launching rerun batch: {[t['key'] for t in batch]}")
    results.extend(await parallel(batch, run_one))

out_log = ROOT / 'content-review/out/_wf_phase3_rerun.json'
out_log.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8')
print("Rerun results:", [(r['key'], r['status']) for r in results])
