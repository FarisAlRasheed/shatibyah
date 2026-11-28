"""Phase 0: transcribe every sample with Tarteel's Qur'an-tuned Whisper base (Hugging Face format).

Usage (repo root):  lab/recite/_models/venv/bin/python lab/recite/phase0/run_tarteel.py
--prompt gives the expected bayt as the prompt.
Writes lab/recite/_out/tarteel[-prompt].jsonl with {file, text, seconds}.
"""
import json
import sys
import time
from pathlib import Path

import soundfile as sf
import torch
from transformers import WhisperForConditionalGeneration, WhisperProcessor

LAB = Path(__file__).resolve().parents[1]
MODEL = LAB / '_models/tarteel'
torch.set_num_threads(8)
processor = WhisperProcessor.from_pretrained(MODEL)
model = WhisperForConditionalGeneration.from_pretrained(MODEL).eval()
use_prompt = '--prompt' in sys.argv
manifest = json.loads((LAB / '_samples/manifest.json').read_text())

with open(LAB / f"_out/tarteel{'-prompt' if use_prompt else ''}.jsonl", 'w') as out:
    for m in manifest:
        audio, rate = sf.read(LAB / '_samples' / m['wav'])
        t0 = time.time()
        feats = processor(audio, sampling_rate=rate, return_tensors='pt').input_features
        with torch.no_grad():
            extra = {'prompt_ids': processor.get_prompt_ids(m['expected'], return_tensors='pt')} if use_prompt else {}
            ids = model.generate(feats, language='ar', task='transcribe', max_new_tokens=200, **extra)
        text = processor.batch_decode(ids, skip_special_tokens=True)[0].strip()
        if use_prompt and text.startswith(m['expected'].strip()):
            text = text[len(m['expected'].strip()):].strip()  # some versions echo the prompt back
        out.write(json.dumps({'file': m['wav'], 'text': text, 'seconds': round(time.time() - t0, 2)},
                             ensure_ascii=False) + '\n')
        print(m['wav'], text[:70], flush=True)
