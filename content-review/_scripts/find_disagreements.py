#!/usr/bin/env python3
"""Compare Track B and Track C run1 vs run2 findings item-by-item and build <36KB tie-break packs."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHUNKS = json.loads((ROOT / 'content-review/chunks.json').read_text(encoding='utf-8'))['chunks']
VP = json.loads((ROOT / 'content-review/_ref/verse-pages.json').read_text(encoding='utf-8'))['verses']
OUT_ROOT = ROOT / 'content-review/out'
PACK_ROOT = ROOT / 'content-review/pack'
TB_PACK = PACK_ROOT / 'tiebreak'
REF_DIR = ROOT / 'content-review/_ref'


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


def norm_val(s):
    return re.sub(r'\s+', ' ', str(s or '').strip())


def core_signature_c(obj: dict):
    cat = obj.get('category', '')
    prop = str(obj.get('proposed', ''))
    if cat in ('span-extent', 'wrong-join', 'missing-span', 'extra-span'):
        return (cat, norm_val(prop))
    refs = tuple(re.findall(r'\b\d{1,3}:\d{1,3}\b', prop))
    if not refs:
        return (cat, norm_val(prop))
    has_hayth = ('حيث وقع' in prop)
    has_harf = ('حرف' in prop and 'باب' in prop)
    return (cat, refs, has_hayth, has_harf)


def compact_verse_snippet(pack_text: str, vn: int, target_item: str) -> str:
    m = re.search(rf'^### Verse {vn}\b.*?(?=^### Verse |\n## PDF Page |\Z)', pack_text, re.M | re.S)
    if not m:
        return ''
    sec = m.group(0).strip()
    lines = sec.splitlines()
    # Keep heading, - `a`:, - `b`:, Wafi Compact, and ONLY target span (or all if missing-span)
    keep = []
    keep_children = False
    is_span = target_item.startswith(('R', 'G')) and target_item[1:].isdigit()
    for ln in lines:
        if ln.startswith(('### Verse ', '- `a`:', '- `b`:', '- **Wafi Compact**', '- *(no ')):
            keep.append(ln)
            keep_children = False
        elif ln.startswith('- `R') or ln.startswith('- `G'):
            if not is_span or ln.startswith(f'- `{target_item}`'):
                keep.append(ln)
                keep_children = True
            else:
                keep_children = False
        elif keep_children and ln.startswith('  '):
            keep.append(ln)
        else:
            keep_children = False
    return '\n'.join(keep)


def main():
    TB_PACK.mkdir(parents=True, exist_ok=True)
    for old in TB_PACK.glob('*.md'):
        old.unlink()

    summary = {'B': {'agreed': 0, 'disagreed': 0}, 'C': {'agreed': 0, 'disagreed': 0}}
    agreed_keys = {'B': [], 'C': []}
    tasks = []

    pack_cache = {}
    for tr in ('B', 'C'):
        for ch in CHUNKS:
            pack_cache[(tr, ch['id'])] = (PACK_ROOT / tr / f"{ch['id']}.md").read_text(encoding='utf-8')

    for track in ('B', 'C'):
        chunk_cases = []
        for ch in CHUNKS:
            cid = ch['id']
            f1 = load_jsonl(OUT_ROOT / track / cid / 'run1/findings.jsonl')
            f2 = load_jsonl(OUT_ROOT / track / cid / 'run2/findings.jsonl')
            m1, m2 = {}, {}
            for o in f1:
                m1.setdefault(item_key(o), []).append(o)
            for o in f2:
                m2.setdefault(item_key(o), []).append(o)

            for k in sorted(set(m1) | set(m2)):
                l1 = m1.get(k, [])
                l2 = m2.get(k, [])
                if l1 and l2:
                    if track == 'C':
                        s1 = {core_signature_c(o) for o in l1}
                        s2 = {core_signature_c(o) for o in l2}
                        if s1 == s2:
                            summary[track]['agreed'] += 1
                            agreed_keys[track].append(k)
                            continue
                    else:
                        c1 = {(o.get('category'), norm_val(o.get('proposed'))) for o in l1}
                        c2 = {(o.get('category'), norm_val(o.get('proposed'))) for o in l2}
                        if c1 == c2:
                            summary[track]['agreed'] += 1
                            agreed_keys[track].append(k)
                            continue

                summary[track]['disagreed'] += 1
                v_part = k.split(':')[0]
                vn = int(v_part) if v_part.isdigit() else None
                it = k.split(':')[1] if ':' in k else '-'
                if k.startswith('legend:'):
                    it = k.split(':', 1)[1]
                pdf_pg = VP[str(vn)]['pdf'] if vn else None
                snippet = compact_verse_snippet(pack_cache[(track, cid)], vn, it) if vn else f"Legend key `{it}` (check `content-review/pack/legend.md`)"
                case_md = [
                    f"## Case: key=`{k}` (chunk `{cid}`, verse `{vn or '-'}`, item `{it}`)",
                    f"- PDF Page Image: `content-review/_ref/pages/p{pdf_pg:03d}.png`" if pdf_pg else "- Ref: `content-review/pack/legend.md`",
                    snippet,
                    '',
                    '### Run 1 Finding(s)',
                    '\n'.join(json.dumps(x, ensure_ascii=False) for x in l1) if l1 else '*(none — run1 marked OK)*',
                    '### Run 2 Finding(s)',
                    '\n'.join(json.dumps(x, ensure_ascii=False) for x in l2) if l2 else '*(none — run2 marked OK)*',
                    '',
                ]
                chunk_cases.append({
                    'key': k,
                    'track': track,
                    'chunk': cid,
                    'verse': vn or '-',
                    'item': it,
                    'pdf_pg': pdf_pg,
                    'md': '\n'.join(case_md),
                })

        # Partition cases cleanly into <38 KB slices (up to 35 cases each)
        slices = []
        cur_slice = []
        cur_bytes = 0
        for c in chunk_cases:
            b = len(c['md'].encode('utf-8'))
            if cur_slice and (cur_bytes + b > 37000 or len(cur_slice) >= 35):
                slices.append(cur_slice)
                cur_slice = []
                cur_bytes = 0
            cur_slice.append(c)
            cur_bytes += b
        if cur_slice:
            slices.append(cur_slice)

        for idx, sl in enumerate(slices, 1):
            sid = f"{track}_tb{idx:02d}"
            pages = sorted({f"content-review/_ref/pages/p{c['pdf_pg']:03d}.png" for c in sl if c['pdf_pg']})
            hdr = [
                f"# Tie-Break Pack `{sid}` — Track {track} ({len(sl)} disagreements)",
                '',
                "PDF pages needed (batch-read all in Turn 1/2):",
                *[f"- `{p}`" for p in pages],
                '',
            ]
            pack_path = TB_PACK / f"{sid}.md"
            pack_path.write_text('\n'.join(hdr + [c['md'] for c in sl]), encoding='utf-8')
            out_dir = OUT_ROOT / 'tiebreak' / sid
            out_dir.mkdir(parents=True, exist_ok=True)
            tasks.append({
                'id': sid,
                'track': track,
                'count': len(sl),
                'pack_path': str(pack_path),
                'out_dir': str(out_dir),
                'pages': pages,
                'keys': [{'key': c['key'], 'chunk': c['chunk'], 'verse': c['verse'], 'item': c['item']} for c in sl],
            })

    (TB_PACK / 'manifest.json').write_text(
        json.dumps({'summary': summary, 'agreed': agreed_keys, 'slices': tasks}, ensure_ascii=False, indent=2),
        encoding='utf-8',
    )
    (REF_DIR / 'tiebreak_tasks.json').write_text(json.dumps(tasks, ensure_ascii=False, indent=2), encoding='utf-8')
    print('Disagreement summary:', summary)
    print(f'Wrote {len(tasks)} compact tie-break packs (<36KB each).')


if __name__ == '__main__':
    main()
