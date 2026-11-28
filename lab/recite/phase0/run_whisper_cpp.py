"""Phase 0: transcribe every sample with whisper.cpp (whisper-cli) for one model.

Usage (repo root):  python3 lab/recite/phase0/run_whisper_cpp.py <name> <model.bin> [--prompt]
--alt skip|change  prompt with the altered bayt instead (honest test of the prompt's pull).
--prompt gives the model the expected bayt as its initial prompt (the app knows which bayt it is).
Writes lab/recite/_out/<name>.jsonl with {file, text, seconds}.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
name, model = sys.argv[1], sys.argv[2]
use_prompt = '--prompt' in sys.argv
# --alt skip|change: prompt with the altered bayt from _samples/tests.json (made by score.ts)
alt = sys.argv[sys.argv.index('--alt') + 1] if '--alt' in sys.argv else None
alt_text = {t['wav']: t[alt] for t in json.loads((LAB / '_samples/tests.json').read_text())} if alt else {}
manifest = json.loads((LAB / '_samples/manifest.json').read_text())

with open(LAB / f'_out/{name}.jsonl', 'w') as out:
    for m in manifest:
        cmd = ['whisper-cli', '-m', model, '-l', 'ar', '-nt', '-np', '-t', '8', '-f', str(LAB / '_samples' / m['wav'])]
        if use_prompt:
            cmd += ['--prompt', alt_text.get(m['wav'], m['expected'])]
        t0 = time.time()
        res = subprocess.run(cmd, capture_output=True, text=True)
        text = ' '.join(res.stdout.split())
        out.write(json.dumps({'file': m['wav'], 'text': text, 'seconds': round(time.time() - t0, 2)},
                             ensure_ascii=False) + '\n')
        print(m['wav'], text[:70], flush=True)
