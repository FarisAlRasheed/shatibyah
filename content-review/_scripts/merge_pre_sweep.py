#!/usr/bin/env python3
"""Merge all validated Phase 2 + Phase 3 audit/rerun + tie-break outputs and build Phase 4 sweep digest."""
import glob
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHUNKS = json.loads((ROOT / 'content-review/chunks.json').read_text(encoding='utf-8'))['chunks']
OUT_ROOT = ROOT / 'content-review/out'
TB_MANIFEST = json.loads((ROOT / 'content-review/pack/tiebreak/manifest.json').read_text(encoding='utf-8'))
SWEEP_PACK = ROOT / 'content-review/pack/sweep'


def load_jsonl(p: Path):
    if not p.exists():
        return []
    out = []
    for raw in p.read_text(encoding='utf-8').splitlines():
        raw = raw.strip()
        if raw:
            out.append(json.loads(raw))
    return out


def item_key(obj: dict):
    v = obj.get('verse')
    h = obj.get('half', '-')
    it = str(obj.get('item', '-'))
    cat = obj.get('category', '')
    if it != '-' and (it.startswith(('R', 'G')) and it[1:].isdigit()):
        return f"{v}:{it}"
    if cat == 'legend':
        return f"legend:{it}"
    return f"{v}:{h}:{cat}:{it}"


def main():
    # 1. Load tie-break verdicts and agreed keys
    agreed_b = set(TB_MANIFEST['agreed']['B'])
    agreed_c = set(TB_MANIFEST['agreed']['C'])
    verdicts = {}  # (track, key) -> verdict obj
    tb_tasks = json.loads((ROOT / 'content-review/_ref/tiebreak_tasks.json').read_text(encoding='utf-8'))
    for t in tb_tasks:
        for o in load_jsonl(Path(t['out_dir']) / 'verdicts.jsonl'):
            verdicts[(t['track'], o['key'])] = o

    # 2. Collect all Phase 2 findings
    all_findings = []
    seen_p2_signatures = set()  # (track, chunk, verse, item_str, cat) for deduping audit/rerun additions

    # Single-run tracks A, D, E, F
    for track in ('A', 'D', 'E', 'F'):
        cids = ['all'] if track == 'E' else [c['id'] for c in CHUNKS]
        for cid in cids:
            for o in load_jsonl(OUT_ROOT / track / cid / 'run1/findings.jsonl'):
                o = dict(o)
                o['tiebreak'] = None
                o['group'] = None
                all_findings.append(o)
                seen_p2_signatures.add((track, cid, str(o.get('verse')), str(o.get('item')), o.get('category')))

    # Double-run tracks B, C
    for track in ('B', 'C'):
        agreed_set = agreed_b if track == 'B' else agreed_c
        for ch in CHUNKS:
            cid = ch['id']
            for run in ('run1', 'run2'):
                for o in load_jsonl(OUT_ROOT / track / cid / run / 'findings.jsonl'):
                    o = dict(o)
                    k = item_key(o)
                    if k in agreed_set:
                        o['tiebreak'] = 'agreed'
                    elif (track, k) in verdicts:
                        vobj = verdicts[(track, k)]
                        o['tiebreak'] = vobj['verdict']
                        if vobj['verdict'] == 'real' and vobj.get('proposed'):
                            o['tiebreak_settled_proposed'] = vobj['proposed']
                        o['tiebreak_reason'] = vobj.get('reason', '')
                    else:
                        o['tiebreak'] = 'unknown'
                    o['group'] = None
                    all_findings.append(o)
                    seen_p2_signatures.add((track, cid, str(o.get('verse')), str(o.get('item'))))

    # 3. Collect newly discovered findings from Phase 3 Audit and Reruns (without duplicating items already in run1/run2)
    added_rerun = Counter()
    added_audit = Counter()

    # Track C c11 rerun
    for o in load_jsonl(OUT_ROOT / 'C/c11/rerun/findings.jsonl'):
        sig = ('C', 'c11', str(o.get('verse')), str(o.get('item')))
        if sig not in seen_p2_signatures:
            o = dict(o)
            o['run'] = 'rerun'
            o['tiebreak'] = 'audit-rerun'
            o['group'] = None
            all_findings.append(o)
            seen_p2_signatures.add(sig)
            added_rerun['C-c11'] += 1

    # Track D c01, c02, c03 reruns
    for cid in ('c01', 'c02', 'c03'):
        for o in load_jsonl(OUT_ROOT / f'D/{cid}/rerun/findings.jsonl'):
            sig = ('D', cid, str(o.get('verse')), str(o.get('item')), o.get('category'))
            if sig not in seen_p2_signatures:
                o = dict(o)
                o['run'] = 'rerun'
                o['tiebreak'] = None
                o['group'] = None
                all_findings.append(o)
                seen_p2_signatures.add(sig)
                added_rerun[f'D-{cid}'] += 1

    # Track E rerun
    for o in load_jsonl(OUT_ROOT / 'E/all/rerun/findings.jsonl'):
        sig = ('E', 'all', str(o.get('verse')), str(o.get('item')), o.get('category'))
        if sig not in seen_p2_signatures:
            o = dict(o)
            o['run'] = 'rerun'
            o['tiebreak'] = None
            o['group'] = None
            all_findings.append(o)
            seen_p2_signatures.add(sig)
            added_rerun['E-all'] += 1

    # Any audit findings not yet captured by reruns
    for tr in ('A', 'B', 'C', 'D', 'E', 'F'):
        for o in load_jsonl(OUT_ROOT / f'audit/{tr}/findings.jsonl'):
            cid = o.get('chunk', 'all')
            if tr == 'E' and cid.startswith('ui-'):
                cid = 'all'
            if tr in ('B', 'C'):
                sig = (tr, cid, str(o.get('verse')), str(o.get('item')))
            else:
                sig = (tr, cid, str(o.get('verse')), str(o.get('item')), o.get('category'))
            if sig not in seen_p2_signatures:
                o = dict(o)
                o['chunk'] = cid
                o['run'] = 'audit'
                o['tiebreak'] = None
                o['group'] = None
                all_findings.append(o)
                seen_p2_signatures.add(sig)
                added_audit[tr] += 1

    # Write pre_sweep_findings.jsonl
    pre_path = OUT_ROOT / 'pre_sweep_findings.jsonl'
    pre_path.write_text('\n'.join(json.dumps(x, ensure_ascii=False) for x in all_findings) + '\n', encoding='utf-8')

    # Save merged tiebreak map too for REPORT.md
    tb_out = {
        'summary': TB_MANIFEST['summary'],
        'verdict_counts': dict(Counter(v['verdict'] for v in verdicts.values())),
        'verdicts': [dict(v, key=k[1], track=k[0]) for k, v in sorted(verdicts.items())],
    }
    (OUT_ROOT / 'tiebreak_merged.json').write_text(json.dumps(tb_out, ensure_ascii=False, indent=2), encoding='utf-8')

    # 4. Build compact digest for Phase 4 Sweep Agent (active findings only: tiebreak != 'not-real', deduped across run1/run2 for readability)
    SWEEP_PACK.mkdir(parents=True, exist_ok=True)
    for old in SWEEP_PACK.glob('digest_part*.md'):
        old.unlink()

    digest_lines = []
    seen_digest = set()
    for o in all_findings:
        if o.get('tiebreak') == 'not-real':
            continue
        tr, cid = o['track'], o['chunk']
        dkey = (tr, str(o.get('verse')), str(o.get('item')), o.get('category')) if tr in ('B', 'C') else (tr, cid, o['id'], o.get('verse'), o.get('item'))
        if tr in ('B', 'C') and dkey in seen_digest:
            continue
        seen_digest.add(dkey)
        cur = str(o.get('current', '')).replace('\n', ' ')[:110]
        prop = str(o.get('tiebreak_settled_proposed') or o.get('proposed', '')).replace('\n', ' ')[:110]
        rsn = str(o.get('reasoning', '')).replace('\n', ' ')[:120]
        digest_lines.append(
            f"- `{o['id']}` [{tr}/{cid}/{o['run']}|tb={o['tiebreak']}] v.{o.get('verse')}{o.get('half','-')} `{o.get('item')}` ({o['category']}, {o['severity']}): `{cur}` -> `{prop}` | {rsn}"
        )

    part_paths = []
    buf = []
    cur_b = 0
    idx = 1
    for ln in digest_lines:
        b = len((ln + '\n').encode('utf-8'))
        if buf and cur_b + b > 37000:
            p = SWEEP_PACK / f'digest_part{idx}.md'
            p.write_text(f"# Pre-Sweep Findings Digest (Part {idx})\n\n" + '\n'.join(buf) + '\n', encoding='utf-8')
            part_paths.append(str(p))
            idx += 1
            buf = []
            cur_b = 0
        buf.append(ln)
        cur_b += b
    if buf:
        p = SWEEP_PACK / f'digest_part{idx}.md'
        p.write_text(f"# Pre-Sweep Findings Digest (Part {idx})\n\n" + '\n'.join(buf) + '\n', encoding='utf-8')
        part_paths.append(str(p))

    (SWEEP_PACK / 'manifest.json').write_text(json.dumps({
        'total_merged_findings': len(all_findings),
        'active_unique_digest_items': len(digest_lines),
        'added_from_rerun': dict(added_rerun),
        'added_from_audit': dict(added_audit),
        'digest_parts': part_paths,
    }, ensure_ascii=False, indent=2), encoding='utf-8')

    print(f"Merged {len(all_findings)} findings -> {pre_path}")
    print(f"Added from reruns: {dict(added_rerun)}, added from audit: {dict(added_audit)}")
    print(f"Active unique items in sweep digest: {len(digest_lines)} across {len(part_paths)} <38KB part files.")


if __name__ == '__main__':
    main()
