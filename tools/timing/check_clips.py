#!/usr/bin/env python3
"""Usage: python3 tools/timing/check_clips.py <reciter_dir> <out.jsonl> [model.bin]
Independent check of a reciter's timings: cuts every verse from the APP's audio files with its timing, has a
different model (default whisper small, no prompt) transcribe it, and writes {n, text} per verse.
Score the result with:  node tools/timing/check_clips_score.ts <reciter_dir> <out.jsonl>
Needs whisper-server (whisper.cpp) and ffmpeg."""
import sys, os, json, subprocess, time, urllib.request, uuid

RD, OUT = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL = sys.argv[3] if len(sys.argv) > 3 else f'{ROOT}/lab/recite/_models/ggml-small.bin'
PORT = 8097
rec = json.load(open(f'{RD}/reciter.json'))
paths = {f['id']: f'{RD}/{f["path"]}' for f in rec['files']}

srv = subprocess.Popen(['whisper-server', '-m', MODEL, '-l', 'ar', '-nt', '-t', '8', '--host', '127.0.0.1',
                        '--port', str(PORT)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(120):
        try: urllib.request.urlopen(f'http://127.0.0.1:{PORT}/'); break
        except Exception: time.sleep(0.25)
    done = set()
    if os.path.exists(OUT):
        done = {json.loads(l)['n'] for l in open(OUT) if l.strip()}
    with open(OUT, 'a') as out:
        for v in rec['verses']:
            if v['n'] in done: continue
            wav = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', f"{v['start']:.2f}", '-to', f"{v['end']:.2f}",
                                           '-i', paths[v['file']], '-ac', '1', '-ar', '16000', '-f', 'wav', '-'])
            b = uuid.uuid4().hex
            body = (f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n'
                    ).encode() + wav + (f'\r\n--{b}\r\nContent-Disposition: form-data; name="response_format"\r\n\r\njson'
                                         f'\r\n--{b}--\r\n').encode()
            req = urllib.request.Request(f'http://127.0.0.1:{PORT}/inference', data=body,
                                         headers={'Content-Type': f'multipart/form-data; boundary={b}'})
            text = json.loads(urllib.request.urlopen(req).read())['text'].strip()
            out.write(json.dumps({'n': v['n'], 'text': text}, ensure_ascii=False) + '\n'); out.flush()
finally:
    srv.kill()
print('done')
