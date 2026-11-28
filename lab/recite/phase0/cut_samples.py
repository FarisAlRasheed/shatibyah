"""Phase 0: cut ~50 baits from the reciter audio into 16 kHz mono WAV files (RECITE-PLAN.md).

Picks verses spread evenly over the whole poem (usul and farsh), skipping ones whose timing
confidence is low, and writes lab/recite/_samples/manifest.json with the expected text.
Run from the repo root:  python3 lab/recite/phase0/cut_samples.py
"""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'lab/recite/_samples'
RECITER = ROOT / 'data/reciters/mahmud-haleem'
COUNT = 50
MIN_CONF = 0.85
PAD_BEFORE, PAD_AFTER = 0.15, 0.25

edition = json.loads((ROOT / 'data/editions/qasim/edition.json').read_text())
text = {v['n']: v for v in edition['verses']}
reciter = json.loads((RECITER / 'reciter.json').read_text())
timings = reciter['verses']
by_n = {t['n']: t for t in timings}
paths = {f['id']: RECITER / f['path'] for f in reciter['files']}

total = len(timings)
step = total / COUNT
picked = []
for i in range(COUNT):
    n = int(i * step + step / 2) + 1
    # walk forward to the next verse with a confident timing
    while by_n[n]['confidence'] < MIN_CONF and n < total:
        n += 1
    if n not in picked:
        picked.append(n)

OUT.mkdir(parents=True, exist_ok=True)
manifest = []
for n in picked:
    t = by_n[n]
    prev, nxt = by_n.get(n - 1), by_n.get(n + 1)
    start = t['start'] - PAD_BEFORE
    end = t['end'] + PAD_AFTER
    # never take audio from a neighbouring verse in the same file
    if prev and prev['file'] == t['file']:
        start = max(start, (prev['end'] + t['start']) / 2)
    if nxt and nxt['file'] == t['file']:
        end = min(end, (t['end'] + nxt['start']) / 2)
    start = max(start, 0)
    wav = OUT / f'v{n:04d}.wav'
    subprocess.run(
        ['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{start:.2f}', '-to', f'{end:.2f}',
         '-i', str(paths[t['file']]), '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', str(wav)],
        check=True,
    )
    v = text[n]
    manifest.append({
        'n': n,
        'part': 'usul' if n <= 444 else 'farsh',
        'wav': wav.name,
        'seconds': round(end - start, 2),
        'expected': f"{v['a']} {v['b']}",
    })

(OUT / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
print(len(manifest), 'samples;', sum(m['part'] == 'usul' for m in manifest), 'usul,',
      sum(m['part'] == 'farsh' for m in manifest), 'farsh;',
      round(sum(m['seconds'] for m in manifest)), 's of audio')
