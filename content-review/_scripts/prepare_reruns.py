#!/usr/bin/env python3
"""Prepare compact <36KB packs and tasks for Phase 3 audit re-runs (C-c11, D-c01..c03, E-all)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHUNKS = {c['id']: c for c in json.loads((ROOT / 'content-review/chunks.json').read_text(encoding='utf-8'))['chunks']}
PACK_DIR = ROOT / 'content-review/pack'
REF_DIR = ROOT / 'content-review/_ref'
OUT_ROOT = ROOT / 'content-review/out'
RERUN_PACK = PACK_DIR / 'rerun'


def split_text_parts(text: str, out_dir: Path, prefix: str, split_re: str, max_bytes: int = 36000):
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob(f"{prefix}_part*.md"):
        old.unlink()
    segments = re.split(split_re, text, flags=re.M)
    hdr = segments[0].rstrip() + '\n\n'
    items = segments[1:]
    written = []
    cur = hdr
    idx = 1
    for seg in items:
        if cur != hdr and len((cur + seg).encode('utf-8')) > max_bytes:
            p = out_dir / f"{prefix}_part{idx}.md"
            p.write_text(cur.rstrip() + '\n', encoding='utf-8')
            written.append(str(p))
            idx += 1
            cur = f"# {prefix} (Part {idx})\n\n" + seg
        else:
            cur += seg
    if cur:
        p = out_dir / f"{prefix}_part{idx}.md"
        p.write_text(cur.rstrip() + '\n', encoding='utf-8')
        written.append(str(p))
    return written


def extract_cov_ids(cov_path: Path):
    ids = []
    for ln in cov_path.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(\S+)\s+[✓✗✔✘]', ln.strip())
        if m:
            ids.append(m.group(1))
    return ids


def main():
    RERUN_PACK.mkdir(parents=True, exist_ok=True)
    pack_parts = json.loads((REF_DIR / 'pack_parts.json').read_text(encoding='utf-8'))
    tasks = []

    # 1. C-c11 rerun (missed 998a G0 span-extent)
    ch = CHUNKS['c11']
    c_parts = pack_parts['C']['c11']
    pages = [f"{REF_DIR}/pages/p{p:03d}.png" for p in ch['pdfPages']]
    mid = (len(pages) + 1) // 2
    out_c = OUT_ROOT / 'C/c11/rerun'
    out_c.mkdir(parents=True, exist_ok=True)
    tasks.append({
        'key': 'C-c11-rerun',
        'track': 'C',
        'chunk': 'c11',
        'role': 'Phase 3 Rerun C-c11 (945-1058)',
        'out_dir': str(out_c),
        'prompt': f"""# YOUR TASK: Phase 3 Audit Re-Run — Track C Chunk `c11` (Verses {ch['start']}–{ch['end']})

An independent 5% audit caught a missed `span-extent` bug in Track C `c11` (verse 998a `G0`: PDF p.149 colors only «تَرَىٰ» green, not «مَاذَا تَرَىٰ»). Per §7.3, re-review **ALL** verses `{ch['start']}–{ch['end']}` and ALL 286 green spans independently against `sources/qasim.pdf` PNGs, Uthmani Mushaf, and embedded Wafi Compact — do NOT copy old `out/C/c11/run1` or `run2`!

## Files to Read (Batch cleanly into 2 read turns!)
- **Turn 1:** Call `read_file` in parallel on ALL pack parts + weak-spots + Turn 1 PNGs:
{chr(10).join(f'- `{p}`' for p in c_parts)}
- `{PACK_DIR}/weak-spots/c11.md`
{chr(10).join(f'- `{p}`' for p in pages[:mid])}
- **Turn 2:** Call `read_file` in parallel on Turn 2 PNGs:
{chr(10).join(f'- `{p}`' for p in pages[mid:])}
(Pay special scrutiny to exact green ink boundaries `span-extent` on EVERY verse `{ch['start']}–{ch['end']}`, plus ayah/surah/`حيث وقع`/places.)

## Output (write BOTH files ONLY inside `{out_c}/`)
1. `{out_c}/findings.jsonl` — same Track C JSON schema (`"track":"C","chunk":"c11","run":"rerun"`). Allowed categories: `missing-span`, `extra-span`, `span-extent`, `wrong-ayah`, `wrong-surah`, `ambiguous-ayah`, `wrong-note`, `missing-places`, `wrong-join`.
2. `{out_c}/coverage.md` — `{ch['start']} ✓` or `✗ <cnt>` through `{ch['end']}`, ending with `reached {ch['end']} of {ch['end']}`.
Then call `finish` with a concise summary.
""",
    })

    # 2. D-c01, D-c02, D-c03 reruns (missed fidelity-source OCR/truncation errors on blocks marked ✓)
    for cid in ('c01', 'c02', 'c03'):
        ch = CHUNKS[cid]
        d_parts = split_text_parts(
            (PACK_DIR / f'D/{cid}.md').read_text(encoding='utf-8'),
            RERUN_PACK,
            f'D_{cid}',
            r'(?=^### Block )',
            36000,
        )
        bids = extract_cov_ids(OUT_ROOT / f'D/{cid}/run1/coverage.md')
        mid_d = (len(d_parts) + 1) // 2
        out_d = OUT_ROOT / f'D/{cid}/rerun'
        out_d.mkdir(parents=True, exist_ok=True)
        tasks.append({
            'key': f'D-{cid}-rerun',
            'track': 'D',
            'chunk': cid,
            'role': f'Phase 3 Rerun D-{cid} ({len(bids)} blocks)',
            'out_dir': str(out_d),
            'prompt': f"""# YOUR TASK: Phase 3 Audit Re-Run — Track D Chunk `{cid}` ({len(bids)} blocks: `{bids[0]}`..`{bids[-1]}`)

An independent 5% audit caught missed `fidelity-source` defects in `✓` blocks (e.g., mid-citation truncation and OCR typos like «وقولوه» or missing hamza in Qur'anic examples inside Turath source text). Per §7.3, re-review **ALL** {len(bids)} blocks in order cleanly and independently (do NOT read `out/D/{cid}/run1/`).

## Files to Read (Batch into 2 read turns!)
- **Turn 1:** Call `read_file` in parallel on `D_{cid}` parts 1..{mid_d} + `{PACK_DIR}/weak-spots/{cid}.md`:
{chr(10).join(f'- `{p}`' for p in d_parts[:mid_d])}
- `{PACK_DIR}/weak-spots/{cid}.md`
- **Turn 2:** Call `read_file` in parallel on `D_{cid}` parts {mid_d + 1}..{len(d_parts)}:
{chr(10).join(f'- `{p}`' for p in d_parts[mid_d:])}
(Also check `content-review/_ref/quran-uthmani.txt` or `quran-simple-clean.txt` via read-only `grep`/`python3` ONLY if verifying doubtful Qur'anic quotations inside Turath.)

## Track D Checklist (check EVERY block `{bids[0]}`..`{bids[-1]}`)
1. `fidelity-ours` / `fidelity-source`: compare `P0..Pn` vs raw Turath text, AND check Turath text itself for OCR typos, dropped letters/hamzas, or mid-sentence/mid-verse truncations!
2. `wrong-block` / `wrong-intro`: block matches verses `from`–`to` / `before`.
3. `wrong-parts`: `parts` assigns each verse's explanation accurately; check `UNASSIGNED`.
4. `garbage`: headers, stray digits, broken markers, mid-phrase splits.
5. `contradiction-opinion`: commentary contradicts poem's رموز.

## Output (write BOTH files ONLY inside `{out_d}/`)
1. `{out_d}/findings.jsonl` — same Track D JSON schema (`"track":"D","chunk":"{cid}","run":"rerun"`). Allowed categories: `fidelity-ours`, `fidelity-source`, `wrong-block`, `wrong-intro`, `wrong-parts`, `garbage`, `contradiction-opinion`.
2. `{out_d}/coverage.md` — one line per block ID (`{bids[0]}` .. `{bids[-1]}`), ending with `reached {bids[-1]} of {bids[-1]}`.
Then call `finish` with a concise summary.
""",
        })

    # 3. E-all rerun (missed ui-src/player.ts:249 wording)
    ui_parts = split_text_parts(
        (PACK_DIR / 'E/ui-strings.md').read_text(encoding='utf-8'),
        RERUN_PACK,
        'E_ui_strings',
        r'(?=^## `)',
        36000,
    )
    out_e = OUT_ROOT / 'E/all/rerun'
    out_e.mkdir(parents=True, exist_ok=True)
    tasks.append({
        'key': 'E-all-rerun',
        'track': 'E',
        'chunk': 'all',
        'role': 'Phase 3 Rerun E-all (UI & Metadata)',
        'out_dir': str(out_e),
        'prompt': f"""# YOUR TASK: Phase 3 Audit Re-Run — Track E (Sections, 92 Legend Codes, 114 Surahs, & Arabic UI Strings)

An independent 5% audit caught a missed `ui-text` bug in `src/player.ts:249` («هذه السورة... نزّلها من زر ⤓» leftover Qur'an terminology and wrong download instruction). Per §7.3, re-review **ALL** Track E items independently (do NOT read `out/E/all/run1/`), paying careful attention to EVERY line of UI Arabic text as well as titles/ranges/legend/surahs.

## Files to Read (Batch cleanly!)
- **Turn 1:** Call `read_file` in parallel on:
  - `{PACK_DIR}/E/titles.md`
  - `{PACK_DIR}/E/surahs.md`
  - `{PACK_DIR}/legend.md`
{chr(10).join(f'  - `{p}`' for p in ui_parts)}
- **Turn 2:** Call `read_file` on TOC PNGs `{REF_DIR}/pages/p177.png`, `{REF_DIR}/pages/p178.png`, `{REF_DIR}/pages/p017.png`, `{REF_DIR}/pages/p174.png`, `{REF_DIR}/pages/p175.png` (and any section heading PNG in `titles.md` you need to double-check).

## Track E Checklist
1. `title` & `range`: all 79 sections vs PDF headings and 1–1173 continuity.
2. `legend`: all 92 codes in `pack/legend.md` vs vv. 45–66.
3. `surah-name`: all 114 surah names in `surahs.md`.
4. `ui-text`: EVERY UI string across ALL `src/*.tsx` and `src/*.ts` files (terminology fit for Shatibiyyah verses/chapters rather than Qur'an surahs, wrong UI navigation hints, spelling, grammar, religious accuracy).

## Output (write BOTH files ONLY inside `{out_e}/`)
1. `{out_e}/findings.jsonl` — same Track E JSON schema (`"track":"E","chunk":"all","run":"rerun"`). Allowed categories: `title`, `range`, `legend`, `surah-name`, `ui-text`.
2. `{out_e}/coverage.md` — `sec5`..`sec83`, `legend-1`..`legend-92`, `surah-1`..`surah-114`, and every UI filename (`ui-src/...`), ending with `reached E-all of E-all`.
Then call `finish` with a concise summary.
""",
    })

    (REF_DIR / 'rerun_tasks.json').write_text(json.dumps(tasks, ensure_ascii=False, indent=2), encoding='utf-8')
    for t in tasks:
        print(f"Prepared rerun task: {t['key']} -> {t['out_dir']}")


if __name__ == '__main__':
    main()
