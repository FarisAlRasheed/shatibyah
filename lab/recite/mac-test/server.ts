// Recitation check: live test page for the Mac (RECITE-PLAN.md, lab only, not part of the app).
// Run (repo root):  node lab/recite/mac-test/server.ts      then open http://localhost:5190
//
// The page streams the mic as 16 kHz audio. About twice a second it sends everything said so far;
// this server passes it to a whisper.cpp server (model kept loaded, the bayt given as the prompt)
// and lines the text up with match.ts in live mode. When the reciter stops, the last pass is saved
// to lab/recite/_samples/owner/ (audio + .json), so every attempt is also part of the test set.
import { createServer } from 'node:http'
import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync } from 'node:fs'
import { spawn, type ChildProcess } from 'node:child_process'
import { homedir } from 'node:os'
import { match } from '../src/match.ts'

const PORT = 5190
const lab = new URL('../', import.meta.url)
const root = new URL('../../../', import.meta.url)
const ownerDir = new URL('_samples/owner/', lab)
mkdirSync(ownerDir, { recursive: true })

const edition = JSON.parse(readFileSync(new URL('data/editions/qasim/edition.json', root), 'utf8'))
const verses = new Map<number, { n: number; a: string; b: string }>(edition.verses.map((v: any) => [v.n, v]))
const sections: { title: string; start: number; end: number }[] = edition.sections

const MODELS: Record<string, string> = {
  base: new URL('_models/ggml-base.bin', lab).pathname,
  small: new URL('_models/ggml-small.bin', lab).pathname,
  tiny: new URL('_models/ggml-tiny.bin', lab).pathname,
  turbo: `${homedir()}/.cache/whisper/ggml-large-v3-turbo.bin`,
}
const available = Object.keys(MODELS).filter(k => existsSync(MODELS[k]))

// One whisper.cpp server per model, started the first time that model is used and kept loaded.
// Live passes ask for no temperature fallback (temperature_inc=0): on short audio the fallback wanders
// off and takes seconds, and a live check would rather get a quick rough answer and try again. The
// final pass keeps the fallback: without it whisper drops a part it is unsure of instead of retrying.
const engines = new Map<string, { port: number; ready: Promise<void>; proc: ChildProcess }>()
function engine(model: string) {
  let e = engines.get(model)
  if (!e) {
    const port = 8091 + available.indexOf(model)
    const proc = spawn('whisper-server', ['-m', MODELS[model], '-l', 'ar', '-nt', '-t', '8',
      '--host', '127.0.0.1', '--port', String(port)], { stdio: 'ignore' })
    const ready = (async () => {
      for (let k = 0; k < 120; k++) {
        try { await fetch(`http://127.0.0.1:${port}/`); break } catch { await new Promise(r => setTimeout(r, 250)) }
        if (k === 119) throw new Error('whisper-server did not start for ' + model)
      }
      // Warm-up: the first pass of a fresh server is slow (GPU setup), so spend it on a second of silence.
      const silence = Buffer.alloc(44 + 32000)
      silence.write('RIFF', 0); silence.writeUInt32LE(36 + 32000, 4); silence.write('WAVEfmt ', 8)
      silence.writeUInt32LE(16, 16); silence.writeUInt16LE(1, 20); silence.writeUInt16LE(1, 22)
      silence.writeUInt32LE(16000, 24); silence.writeUInt32LE(32000, 28); silence.writeUInt16LE(2, 32)
      silence.writeUInt16LE(16, 34); silence.write('data', 36); silence.writeUInt32LE(32000, 40)
      const form = new FormData()
      form.append('file', new Blob([silence], { type: 'audio/wav' }), 'w.wav')
      await fetch(`http://127.0.0.1:${port}/inference`, { method: 'POST', body: form }).catch(() => {})
    })()
    e = { port, ready, proc }
    engines.set(model, e)
  }
  return e
}
process.on('exit', () => engines.forEach(e => e.proc.kill()))
process.on('SIGINT', () => process.exit())
process.on('SIGTERM', () => process.exit())

// Whisper sometimes loops on short audio: «والكاله والكاله والكاله…» or «متهرهرهرهر…». Keep one copy of
// any phrase (1–8 words) repeated back to back, and of any syllable repeated three or more times in a word.
export function collapseRepeats(text: string) {
  let ws = text.replace(/(.{2,8}?)\1{2,}/gu, '$1').split(/\s+/).filter(Boolean)
  for (let size = 1; size <= 8; size++) {
    const out: string[] = []
    for (let k = 0; k < ws.length; k++) {
      const piece = ws.slice(k, k + size).join(' ')
      if (out.length >= size && out.slice(-size).join(' ') === piece && k + size <= ws.length) { k += size - 1; continue }
      out.push(ws[k])
    }
    ws = out
  }
  return ws.join(' ')
}

async function transcribe(wav: Buffer, model: string, prompt: string | null, fallback: boolean) {
  const e = engine(model)
  await e.ready
  const form = new FormData()
  form.append('file', new Blob([wav], { type: 'audio/wav' }), 'a.wav')
  form.append('response_format', 'json')
  form.append('temperature', '0')
  form.append('temperature_inc', fallback ? '0.2' : '0')
  if (prompt) form.append('prompt', prompt)
  const r = await fetch(`http://127.0.0.1:${e.port}/inference`, { method: 'POST', body: form })
  const d: any = await r.json()
  // Keep Arabic only: on silence whisper sometimes writes English or symbols.
  return String(d.text ?? '').replace(/[^؀-ۿ\s]/g, ' ').split(/\s+/).join(' ').trim()
}

function run(cmd: string, args: string[]): Promise<{ err: string; code: number }> {
  return new Promise(resolve => {
    const p = spawn(cmd, args)
    let err = ''
    p.stderr.on('data', d => (err += d))
    p.on('close', code => resolve({ err, code: code ?? 1 }))
  })
}

const sectionOf = (n: number) =>
  sections.filter(s => s.start <= n && n <= s.end).sort((a, b) => b.start - a.start)[0]?.title ?? ''

const EXT: Record<string, string> = { 'audio/webm': 'webm', 'audio/mp4': 'm4a', 'audio/x-m4a': 'm4a',
  'audio/mpeg': 'mp3', 'audio/wav': 'wav', 'audio/x-wav': 'wav', 'audio/ogg': 'ogg', 'audio/aac': 'aac' }

function expectedOf(n: number) {
  const v = verses.get(n)
  if (!v) throw new Error('no such bayt')
  return `${v.a} ${v.b}`
}

/** One pass over the audio so far. final = the reciter stopped: judge every word and save it. */
async function check(n: number, model: string, prompt: boolean, final: boolean, wav: Buffer, source = 'live') {
  if (!available.includes(model)) throw new Error('model not found: ' + model)
  const expected = expectedOf(n)
  const t0 = Date.now()
  const heard = await transcribe(wav, model, prompt ? expected : null, final)
  const seconds = (Date.now() - t0) / 1000
  const audioSeconds = (wav.length - 44) / 32000   // 16 kHz, 16-bit mono
  const result = match(expected, heard, !final, audioSeconds)
  console.log(`${final ? 'final' : 'live '} ${n} ${audioSeconds.toFixed(1)}s audio, ${seconds.toFixed(2)}s: ${heard}`)
  // A final pass with no word right is not a recitation of this bayt (e.g. the tail of the previous
  // one, or a cough after moving on), so it is not saved.
  const saved = final && result.words.some(w => w.mark === 'ok')
  const record = { n, model, prompt, final, saved, expected, heard, seconds, ...result }
  if (saved) {
    const stamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19)
    const base = `${String(n).padStart(4, '0')}-${source}-${stamp}`
    writeFileSync(new URL(`${base}.wav`, ownerDir), wav)
    writeFileSync(new URL(`${base}.json`, ownerDir),
      JSON.stringify({ ...record, audio: `${base}.wav`, at: new Date().toISOString() }, null, 1))
  }
  return record
}

/** An uploaded voice memo: convert to 16 kHz WAV with ffmpeg, then one final pass. */
async function checkUpload(n: number, model: string, prompt: boolean, type: string, audio: Buffer) {
  const tmp = new URL(`_upload.${EXT[type.split(';')[0]] ?? 'bin'}`, ownerDir).pathname
  const wav = new URL('_upload.16k.wav', ownerDir).pathname
  writeFileSync(tmp, audio)
  const ff = await run('ffmpeg', ['-y', '-loglevel', 'error', '-i', tmp, '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', wav])
  if (ff.code) throw new Error('ffmpeg could not read the audio: ' + ff.err.slice(0, 300))
  return check(n, model, prompt, true, readFileSync(wav), 'upload')
}

function history() {
  return readdirSync(ownerDir).filter(f => f.endsWith('.json') && !f.startsWith('_')).sort().reverse().slice(0, 40)
    .map(f => {
      const r = JSON.parse(readFileSync(new URL(f, ownerDir), 'utf8'))
      return { n: r.n, model: r.model, prompt: r.prompt, seconds: r.seconds, at: r.at,
        marks: r.words.map((w: any) => w.mark) }
    })
}

const json = (res: any, code: number, body: unknown) => {
  res.writeHead(code, { 'content-type': 'application/json; charset=utf-8' })
  res.end(JSON.stringify(body))
}

async function body(req: any) {
  const chunks: Buffer[] = []
  for await (const c of req) chunks.push(c as Buffer)
  return Buffer.concat(chunks)
}

createServer(async (req, res) => {
  const url = new URL(req.url ?? '/', `http://localhost:${PORT}`)
  const q = url.searchParams
  try {
    if (req.method === 'GET' && url.pathname === '/') {
      res.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' })
      return res.end(readFileSync(new URL('index.html', import.meta.url)))
    }
    if (req.method === 'GET' && url.pathname === '/api/verse') {
      const n = Number(q.get('n'))
      const v = verses.get(n)
      return v ? json(res, 200, { ...v, section: sectionOf(n), count: verses.size }) : json(res, 404, { error: 'no such bayt' })
    }
    if (req.method === 'GET' && url.pathname === '/api/models') {
      engine(q.get('warm') ?? 'base')   // start loading the default model before the first recitation
      return json(res, 200, { models: available })
    }
    if (req.method === 'GET' && url.pathname === '/api/history') return json(res, 200, history())
    if (req.method === 'GET' && url.pathname === '/sample') {
      // Reciter samples from phase 0, for testing the live path without a mic (WAV files only).
      const f = (q.get('f') ?? '').replace(/[^\w.-]/g, '')
      const p = new URL(`_samples/${f}`, lab)
      if (!f.endsWith('.wav') || !existsSync(p)) return json(res, 404, { error: 'no such sample' })
      res.writeHead(200, { 'content-type': 'audio/wav' })
      return res.end(readFileSync(p))
    }
    if (req.method === 'POST' && url.pathname === '/api/live') {
      const wav = await body(req)
      if (wav.length < 16000) return json(res, 400, { error: 'too short' })
      return json(res, 200, await check(Number(q.get('n')), q.get('model') ?? 'base', q.get('prompt') === '1',
        q.get('final') === '1', wav))
    }
    if (req.method === 'POST' && url.pathname === '/api/upload') {
      const audio = await body(req)
      if (audio.length < 1000) return json(res, 400, { error: 'the file is empty' })
      return json(res, 200, await checkUpload(Number(q.get('n')), q.get('model') ?? 'base', q.get('prompt') === '1',
        req.headers['content-type'] ?? '', audio))
    }
    json(res, 404, { error: 'not found' })
  } catch (e: any) {
    json(res, 500, { error: String(e?.message ?? e) })
  }
}).listen(PORT, '127.0.0.1', () => console.log(`recite test page: http://localhost:${PORT}  (models: ${available.join(', ')})`))
