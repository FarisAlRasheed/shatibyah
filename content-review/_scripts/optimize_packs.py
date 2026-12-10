#!/usr/bin/env python3
"""Optimize remaining Phase 2 packs (B, C, F) and fix 3 Track B legend `verse: null` rows."""
import array
import glob
import json
import math
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHUNKS = json.loads((ROOT / 'content-review/chunks.json').read_text(encoding='utf-8'))['chunks']
EDITION = json.loads((ROOT / 'data/editions/qasim/edition.json').read_text(encoding='utf-8'))
COLORS = json.loads((ROOT / 'data/editions/qasim/colors.json').read_text(encoding='utf-8'))
PACK_DIR = ROOT / 'content-review/pack'
REF_DIR = ROOT / 'content-review/_ref'
OUT_ROOT = ROOT / 'content-review/out'


def fix_invalid_legend_verses():
    fixed = 0
    for path_str in (
        'content-review/out/B/c03/run1/findings.jsonl',
        'content-review/out/B/c01/run2/findings.jsonl',
        'content-review/out/B/c03/run2/findings.jsonl',
    ):
        p = ROOT / path_str
        if not p.exists():
            continue
        out_lines = []
        changed = False
        for raw in p.read_text(encoding='utf-8').splitlines():
            if not raw.strip():
                continue
            obj = json.loads(raw)
            if obj.get('category') == 'legend' and obj.get('verse') is None:
                obj['verse'] = '-'
                changed = True
                fixed += 1
            out_lines.append(json.dumps(obj, ensure_ascii=False))
        if changed:
            p.write_text('\n'.join(out_lines) + '\n', encoding='utf-8')
    print(f'Fixed {fixed} invalid legend findings (verse: null -> "-").')


def load_wafi_by_verse():
    by_verse = {}
    intros_before = {}
    by_sec = {}
    for p in sorted(glob.glob(str(ROOT / 'data/commentaries/wafi/s*.json'))):
        d = json.loads(Path(p).read_text(encoding='utf-8'))
        by_sec[d['section']] = d['blocks']
        for b in d['blocks']:
            if b.get('intro'):
                bef = b.get('before')
                txt = ' '.join(x.strip() for x in b.get('text', []) if x.strip())
                intros_before.setdefault(bef, []).append((b['id'], b['page'], txt))
                continue
            v0, v1 = int(b['from']), int(b['to'])
            parts = b.get('parts') or {}
            b_texts = b.get('text', [])
            full_txt = ' '.join(x.strip() for x in b_texts if x.strip())
            for v in range(v0, v1 + 1):
                idxs = parts.get(str(v))
                if idxs:
                    v_txt = ' '.join(b_texts[i].strip() for i in idxs if 0 <= i < len(b_texts) and b_texts[i].strip())
                    if not v_txt:
                        v_txt = full_txt
                else:
                    v_txt = full_txt
                by_verse.setdefault(v, []).append((b['id'], b['page'], f"{v0}-{v1}" if v0 != v1 else str(v0), v_txt))
    return by_verse, intros_before


def build_wafi_compact(by_verse, intros_before):
    wc_dir = PACK_DIR / 'wafi-compact'
    wc_dir.mkdir(parents=True, exist_ok=True)
    for ch in CHUNKS:
        cid, v0, v1 = ch['id'], ch['start'], ch['end']
        lines = [f"# Compact Wafi — Chunk {cid} (Verses {v0}–{v1})", '']
        for v in range(v0, v1 + 1):
            for bid, pg, txt in intros_before.get(v, []):
                lines.append(f"- **Intro `{bid}`** (before v.{v}, p.{pg}): {txt}")
            entries = by_verse.get(v, [])
            if not entries:
                lines.append(f"- **v.{v}**: *(no block)*")
            else:
                for bid, pg, rng, txt in entries:
                    lines.append(f"- **v.{v}** (`{bid}`, v.{rng}, p.{pg}): {txt}")
        (wc_dir / f'{cid}.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(f'Built {len(CHUNKS)} compact Wafi files under {wc_dir}.')


def load_quran_simple():
    ayahs = []
    for raw in (REF_DIR / 'quran-simple-clean.txt').read_text(encoding='utf-8').splitlines():
        if not raw.strip() or raw.startswith('#'):
            continue
        parts = raw.split('|', 2)
        if len(parts) == 3:
            ss, aa, txt = int(parts[0]), int(parts[1]), parts[2]
            words = txt.split()
            ayahs.append((ss, aa, txt, words))
    return ayahs


def strip_diacritics_simple(s: str) -> str:
    # Remove tashkeel/annotation marks if any
    return re.sub(r'[\u064B-\u065F\u0670\u06D6-\u06ED\u0640]', '', s).strip()


def norm_ar(s: str) -> str:
    s = strip_diacritics_simple(s)
    s = s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ٱ', 'ا')
    s = s.replace('ى', 'ي').replace('ة', 'ه')
    return s


def precompute_c_stats(ayahs):
    sec_of = {}
    for s in EDITION['sections']:
        for v in range(s['start'], s['end'] + 1):
            sec_of[v] = s
    surah_titles = {i: s for i, s in enumerate([''] + [None] * 114)}  # unused directly

    # Map normalized token -> list of (ss, aa)
    word_index = {}
    norm_index = {}
    for ss, aa, txt, words in ayahs:
        seen_w = set()
        seen_nw = set()
        for w in words:
            if w not in seen_w:
                word_index.setdefault(w, []).append((ss, aa))
                seen_w.add(w)
            nw = norm_ar(w)
            if nw not in seen_nw:
                norm_index.setdefault(nw, []).append((ss, aa))
                seen_nw.add(nw)

    stats = {}  # (v_str, g_idx) -> info string
    for v_str, spans in COLORS['verses'].items():
        vn = int(v_str)
        sec = sec_of.get(vn, {})
        sec_title = strip_diacritics_simple(sec.get('title', ''))
        is_surah_sec = sec.get('kind') == 'surah'
        for idx, sp in enumerate(spans):
            if sp['k'] != 'g':
                continue
            q = sp.get('q', [])
            x = strip_diacritics_simple(sp.get('x', ''))
            note = sp.get('note', '')
            if not q:
                stats[(v_str, idx)] = f"q_len=0 | sec=`{sec_title}` | x=`{x}`"
                continue
            q0s, q0a = q[0][0], q[0][1]
            # Search exact phrase or single word in simple clean
            x_words = x.split()
            if len(x_words) <= 1 and x:
                exact_hits = word_index.get(x, [])
                norm_hits = norm_index.get(norm_ar(x), [])
            elif x:
                exact_hits = [(ss, aa) for ss, aa, txt, _ in ayahs if x in txt]
                nx = norm_ar(x)
                norm_hits = [(ss, aa) for ss, aa, txt, _ in ayahs if nx in norm_ar(txt)]
            else:
                exact_hits, norm_hits = [], []

            q0_tuple = (q0s, q0a)
            first_exact = exact_hits[0] if exact_hits else None
            first_norm = norm_hits[0] if norm_hits else None
            # Also match bare stem without leading و/ف/ب/ل/ك/ال
            bare = re.sub(r'^(ال|[وفبلك])+', '', norm_ar(x)) if len(x_words) == 1 else ''
            q0_is_first_exact = (q0_tuple == first_exact)
            q0_is_first_norm = (q0_tuple == first_norm)
            sample_surahs = sorted({ss for ss, _ in (exact_hits or norm_hits)[:15]})[:6]
            s_info = (
                f"q_len={len(q)}, q[0]={q0s}:{q0a} | sec_kind={sec.get('kind')}`{sec_title}` | "
                f"simple_exact={len(exact_hits)} (first={first_exact}), "
                f"norm_hits={len(norm_hits)} (first={first_norm}), "
                f"q0==first_exact:{q0_is_first_exact}, q0==first_norm:{q0_is_first_norm}, "
                f"sample_surahs={sample_surahs}"
            )
            stats[(v_str, idx)] = s_info
    return stats


def split_markdown_by_page(text: str, out_prefix: Path, max_bytes: int = 39000):
    """Split pack/B or pack/C file cleanly at `## PDF Page ` boundaries into <40KB _partK.md files."""
    # Separate header from page blocks
    parts_raw = re.split(r'(?=^## PDF Page )', text, flags=re.M)
    header = parts_raw[0].rstrip() + '\n\n'
    page_blocks = parts_raw[1:]
    if not page_blocks:
        p1 = out_prefix.parent / f"{out_prefix.name}_part1.md"
        p1.write_text(text, encoding='utf-8')
        return [str(p1)]

    written = []
    cur_buf = header
    part_idx = 1
    for blk in page_blocks:
        cand = cur_buf + blk
        if cur_buf != header and len(cand.encode('utf-8')) > max_bytes:
            out_p = out_prefix.parent / f"{out_prefix.name}_part{part_idx}.md"
            out_p.write_text(cur_buf.rstrip() + '\n', encoding='utf-8')
            written.append(str(out_p))
            part_idx += 1
            cur_buf = header.rstrip() + f"\n*(Continued — Part {part_idx})*\n\n" + blk
        else:
            cur_buf = cand
    if cur_buf != header:
        out_p = out_prefix.parent / f"{out_prefix.name}_part{part_idx}.md"
        out_p.write_text(cur_buf.rstrip() + '\n', encoding='utf-8')
        written.append(str(out_p))
    return written


def enrich_pack_b_and_c(by_verse, c_stats):
    part_map = {'B': {}, 'C': {}}
    for ch in CHUNKS:
        cid = ch['id']
        # Clean previously written _part files if re-running
        for tr in ('B', 'C'):
            for old in (PACK_DIR / tr).glob(f'{cid}_part*.md'):
                old.unlink()

        # --- Track B ---
        pb = PACK_DIR / f'B/{cid}.md'
        txt_b = pb.read_text(encoding='utf-8')
        # Remove previous injected Wafi lines if any (idempotent)
        txt_b = re.sub(r'^- \*\*Wafi Compact\*\*.*\n', '', txt_b, flags=re.M)
        lines_b = txt_b.splitlines()
        new_b = []
        cur_v = None
        for i, ln in enumerate(lines_b):
            m = re.match(r'^### Verse (\d+)\b', ln)
            if m:
                if cur_v is not None and (not new_b or new_b[-1] == ''):
                    pass
                cur_v = int(m.group(1))
            if cur_v is not None and ln == '' and (i == len(lines_b) - 1 or lines_b[i + 1].startswith(('### Verse ', '## PDF Page '))):
                for bid, pg, rng, wtxt in by_verse.get(cur_v, []):
                    new_b.append(f"- **Wafi Compact** (`{bid}`, v.{rng}, p.{pg}): {wtxt}")
                cur_v = None
            new_b.append(ln)
        if cur_v is not None:
            for bid, pg, rng, wtxt in by_verse.get(cur_v, []):
                new_b.append(f"- **Wafi Compact** (`{bid}`, v.{rng}, p.{pg}): {wtxt}")
        out_b = '\n'.join(new_b) + '\n'
        pb.write_text(out_b, encoding='utf-8')
        part_map['B'][cid] = split_markdown_by_page(out_b, PACK_DIR / f'B/{cid}')

        # --- Track C ---
        pc = PACK_DIR / f'C/{cid}.md'
        txt_c = pc.read_text(encoding='utf-8')
        txt_c = re.sub(r'^  - Simple-clean precheck:.*\n', '', txt_c, flags=re.M)
        txt_c = re.sub(r'^- \*\*Wafi Compact\*\*.*\n', '', txt_c, flags=re.M)
        lines_c = txt_c.splitlines()
        new_c = []
        cur_v = None
        for i, ln in enumerate(lines_c):
            m = re.match(r'^### Verse (\d+)\b', ln)
            if m:
                cur_v = int(m.group(1))
            new_c.append(ln)
            mg = re.match(r'^- `G(\d+)`\s+\[', ln)
            if mg and cur_v is not None:
                gidx = int(mg.group(1))
                st = c_stats.get((str(cur_v), gidx))
                if st:
                    new_c.append(f"  - Simple-clean precheck: {st}")
            # Before blank line ending verse block, insert Wafi
            if cur_v is not None and i + 1 < len(lines_c) and lines_c[i + 1] == '' and (i + 2 >= len(lines_c) or lines_c[i + 2].startswith(('### Verse ', '## PDF Page '))):
                for bid, pg, rng, wtxt in by_verse.get(cur_v, []):
                    new_c.append(f"- **Wafi Compact** (`{bid}`, v.{rng}, p.{pg}): {wtxt}")
                cur_v = None
        if cur_v is not None:
            for bid, pg, rng, wtxt in by_verse.get(cur_v, []):
                new_c.append(f"- **Wafi Compact** (`{bid}`, v.{rng}, p.{pg}): {wtxt}")
        out_c = '\n'.join(new_c) + '\n'
        pc.write_text(out_c, encoding='utf-8')
        part_map['C'][cid] = split_markdown_by_page(out_c, PACK_DIR / f'C/{cid}')

    print('Enriched and split pack/B and pack/C into <40 KB parts.')
    return part_map


def analyze_clip_acoustics(vn: int):
    clip_path = REF_DIR / f'clips/v{vn:04d}.mp3'
    cmd = ['ffmpeg', '-v', 'error', '-i', str(clip_path), '-ac', '1', '-ar', '16000', '-f', 's16le', '-']
    raw = subprocess.run(cmd, capture_output=True, stdin=subprocess.DEVNULL, check=True).stdout
    samples = array.array('h')
    samples.frombytes(raw[:len(raw) - (len(raw) % 2)])
    n_frame = 320  # 20ms
    n_frames = len(samples) // n_frame
    dbs = []
    for i in range(n_frames):
        base = i * n_frame
        s2 = 0.0
        for j in range(base, base + n_frame):
            v = float(samples[j])
            s2 += v * v
        dbs.append(10.0 * math.log10(s2 / n_frame + 1e-9))
    if not dbs:
        return vn, {'dur_ms': 0, 'head_sil_ms': 0, 'tail_sil_ms': 0, 'first_db': 0, 'last_db': 0, 'med_db': 0, 'pauses': 0, 'auto': 'empty'}
    sorted_dbs = sorted(dbs)
    p5 = sorted_dbs[max(0, int(0.05 * (len(sorted_dbs) - 1)))]
    med = sorted_dbs[len(sorted_dbs) // 2]
    thresh = max(p5 + 10.0, med - 22.0)
    # Leading/trailing silence frames
    head = 0
    while head < len(dbs) and dbs[head] < thresh:
        head += 1
    tail = 0
    while tail < len(dbs) and dbs[len(dbs) - 1 - tail] < thresh:
        tail += 1
    first100 = sum(dbs[:5]) / min(5, len(dbs))
    last100 = sum(dbs[-5:]) / min(5, len(dbs))
    # Internal pauses >= 120ms (excluding head/tail)
    pauses = []
    i = head
    end_idx = len(dbs) - tail
    while i < end_idx:
        if dbs[i] < thresh:
            j = i
            while j < end_idx and dbs[j] < thresh:
                j += 1
            if (j - i) * 20 >= 120:
                pauses.append(((i * 20), (j * 20), (j - i) * 20))
            i = j
        else:
            i += 1
    flags = []
    if head * 20 == 0 and first100 > med - 12:
        flags.append('HOT_START')
    if tail * 20 == 0 and last100 > med - 12:
        flags.append('HOT_END')
    mid_ms = len(dbs) * 20 / 2.0
    has_mid = any(a < mid_ms + 0.25 * len(dbs) * 20 and b > mid_ms - 0.25 * len(dbs) * 20 for a, b, _ in pauses)
    if not has_mid:
        flags.append('NO_MID_PAUSE')
    long_pauses = [d for _, _, d in pauses if d >= 900]
    if long_pauses:
        flags.append(f'LONG_PAUSE({max(long_pauses)}ms)')
    return vn, {
        'dur_ms': len(dbs) * 20,
        'head_sil_ms': head * 20,
        'tail_sil_ms': tail * 20,
        'first_db': round(first100, 1),
        'last_db': round(last100, 1),
        'med_db': round(med, 1),
        'pauses': len(pauses),
        'auto': ','.join(flags) if flags else 'clean',
    }


def enrich_and_split_pack_f():
    diag_path = REF_DIR / 'clip_acoustics.json'
    if diag_path.exists():
        clip_diag = json.loads(diag_path.read_text(encoding='utf-8'))
    else:
        print('Computing acoustic boundary stats for 1,173 MP3 clips...')
        clip_diag = {}
        with ThreadPoolExecutor(max_workers=8) as ex:
            futs = [ex.submit(analyze_clip_acoustics, vn) for vn in range(1, 1174)]
            for fut in as_completed(futs):
                vn, info = fut.result()
                clip_diag[str(vn)] = info
        diag_path.write_text(json.dumps(clip_diag, ensure_ascii=False, indent=1), encoding='utf-8')
        print(f'Wrote {diag_path} ({len(clip_diag)} clips).')

    part_map_f = {}
    for ch in CHUNKS:
        cid, v0, v1 = ch['id'], ch['start'], ch['end']
        for old in (PACK_DIR / 'F').glob(f'{cid}_part*.md'):
            old.unlink()
        pf = PACK_DIR / f'F/{cid}.md'
        txt = pf.read_text(encoding='utf-8')
        # Strip old injected section if re-running
        txt = re.split(r'\n### Clip Acoustic Boundary Diagnostics\b', txt)[0].rstrip() + '\n'

        # Add compact acoustic section using Clip-v{vn} (so `^\| {vn} \|` still matches top table uniquely)
        diag_lines = [
            '',
            '### Clip Acoustic Boundary Diagnostics',
            '| Clip | Dur(ms) | HeadSil(ms) | TailSil(ms) | Edge/Med dB | InternalPauses | AutoFlag |',
            '|---|---|---|---|---|---|---|',
        ]
        for vn in range(v0, v1 + 1):
            d = clip_diag[str(vn)]
            diag_lines.append(
                f"| Clip-v{vn} | {d['dur_ms']} | {d['head_sil_ms']} | {d['tail_sil_ms']} | "
                f"{d['first_db']}/{d['last_db']} (med {d['med_db']}) | {d['pauses']} | {d['auto']} |"
            )
        full_txt = txt + '\n'.join(diag_lines) + '\n'
        pf.write_text(full_txt, encoding='utf-8')

        # Split into <39 KB parts cleanly between sections/lines
        lines = full_txt.splitlines()
        header = lines[0] + '\n\n'
        written = []
        buf = []
        part_idx = 1
        cur_bytes = 0
        for ln in lines:
            b = len((ln + '\n').encode('utf-8'))
            if buf and cur_bytes + b > 38000:
                out_p = PACK_DIR / f'F/{cid}_part{part_idx}.md'
                out_p.write_text('\n'.join(buf) + '\n', encoding='utf-8')
                written.append(str(out_p))
                part_idx += 1
                buf = [f"# Track F — Chunk {cid} (Part {part_idx})", '']
                cur_bytes = len('\n'.join(buf).encode('utf-8'))
            buf.append(ln)
            cur_bytes += b
        if buf:
            out_p = PACK_DIR / f'F/{cid}_part{part_idx}.md'
            out_p.write_text('\n'.join(buf) + '\n', encoding='utf-8')
            written.append(str(out_p))
        part_map_f[cid] = written
    print('Enriched and split pack/F into <39 KB parts.')
    return part_map_f


def main():
    fix_invalid_legend_verses()
    by_verse, intros_before = load_wafi_by_verse()
    build_wafi_compact(by_verse, intros_before)
    ayahs = load_quran_simple()
    c_stats = precompute_c_stats(ayahs)
    part_map_bc = enrich_pack_b_and_c(by_verse, c_stats)
    part_map_f = enrich_and_split_pack_f()
    manifest = {
        'B': part_map_bc['B'],
        'C': part_map_bc['C'],
        'F': part_map_f,
    }
    (REF_DIR / 'pack_parts.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f"Wrote {REF_DIR / 'pack_parts.json'}")


if __name__ == '__main__':
    main()
