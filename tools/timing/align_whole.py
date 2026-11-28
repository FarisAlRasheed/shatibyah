#!/usr/bin/env python3
"""Usage: python3 tools/timing/align_whole.py <reciter_dir> <source.mp3> <source_url> [--cut]
Verse timing for a reciter who recorded the whole poem as ONE file (e.g. عبد الغني صادق الفقيه).

Before this: whisper.cpp large-v3-turbo with word timestamps on <reciter_dir>/_source/wh/wav/00.wav
(`whisper-cli ... -ml 1 -sow -ojf -of wh/00`), then `transcribe_fix.py <reciter_dir>/_source/wh 00`
(re-transcribes holes and loops) -> wh/00.words.json = [[t0, t1, text], ...].

Method (same per-section core as align.py, used for د. محمود بن حليم):
 1. Line up the whole transcript with the whole poem (edition.json, all verses, normalized words) with
    difflib; exact word matches become anchors (verse n, word index) -> rough place of every verse.
 2. Each leaf section gets the words from just after the previous section's last verse to its own last
    verse; the words before its first verse are the spoken title.
 3. Inside each section: verse-level DP over the words (word matches minus a length penalty from the
    letter count, seconds-per-letter fitted per section), then each boundary snapped to the silence
    between the last word of one verse and the first word of the next (start = speech onset,
    end = speech offset). Confidence as in align.py.
 4. With --cut: cut the source into one file per leaf section (ffmpeg -c copy, no re-encode) at the
    middle of the longest silence before the section's spoken title, like Haleem's files, and write
    reciter.json (times relative to each file) and timing-report.md.
"""
import sys, os, re, json, wave, difflib, math, subprocess, numpy as np

RD, SRC_MP3, SRC_URL = sys.argv[1:4]
CUT = '--cut' in sys.argv
WH = f'{RD}/_source/wh'
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
edition = json.load(open(f'{ROOT}/data/editions/qasim/edition.json'))
VERSES = {v['n']: f"{v['a']} {v['b']}" for v in edition['verses']}

def norm(t):
    # the dagger alef is said as a full alef, also on alif maqsura («سُكَٰرَىٰ» = سكارا, «ءَاتَىٰكُمۡ» = آتاكم),
    # and hamza + alef is one long alef as whisper writes it («وَءَاتَىٰكُمۡ» = وآتاكم)
    t = t.replace('\u0649\u0670', 'ا').replace('\u0670', 'ا')
    t = re.sub(r'[ً-ٰٟـۖ-ۭ]', '', t)
    t = re.sub('[أإآٱ]', 'ا', t).replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي')
    return re.sub(r'[^ء-ي]', '', t).replace('ءا', 'ا')

def toks(n): return [t for t in (norm(x) for x in VERSES[n].split()) if t]

def loose(w):
    """Whisper spells tanween out («وصحبتن» for «وَصُحْبَةٌ»): final تن = ة, a final tanween ن or alef is optional"""
    w = re.sub('تن$', 'ه', w)
    return re.sub('[نا]$', '', w) if len(w) > 3 else w

_sim = {}
def similar(a, b):
    if a == b: return True
    la, lb = loose(a), loose(b)
    if la == lb and len(la) >= 3: return True
    # a final alef and ya are the same sound here («إِلَىٰ» = الا, whisper writes «إلى» = الي)
    if len(a) >= 3 and a[:-1] == b[:-1] and a[-1] in 'اي' and b[-1] in 'اي': return True
    if min(len(a), len(b)) < 4 or abs(len(a) - len(b)) > 2: return False
    k = (a, b) if a < b else (b, a)
    if k not in _sim: _sim[k] = difflib.SequenceMatcher(None, a, b).ratio() >= 0.78
    return _sim[k]
def matches(w, S): return w in S or any(similar(w, s) for s in S)
def wscore(w): return 0.4 if len(w) <= 2 else 1.0

# ---------- audio frames (10 ms, dB) and silences ----------
x = wave.open(f'{WH}/wav/00.wav'); A = np.frombuffer(x.readframes(x.getnframes()), dtype=np.int16).astype(float)
NF = len(A) // 160
DB = np.convolve(10 * np.log10((A[:NF * 160].reshape(NF, 160) ** 2).mean(1) + 1), np.ones(5) / 5, mode='same')
DUR = NF / 100
def onset(t):
    """first moment at or after t that is speech (whisper often starts a word at the end of the one before)"""
    i = int(t * 100)
    lo_, hi_ = max(i - 300, 0), min(i + 300, NF)
    thr = max(np.percentile(DB[lo_:hi_], 5) + 10, np.percentile(DB[lo_:hi_], 50) - 13)
    while i < NF and DB[i] < thr: i += 1
    return i / 100

def silences_in(t0, t1, minlen=0.12):
    a, b = max(int(t0 * 100), 0), min(int(t1 * 100), NF)
    seg = DB[a:b]
    if len(seg) < 10: return []
    thr = max(np.percentile(seg, 5) + 10, np.percentile(seg, 50) - 13)
    sil = seg < thr; out = []; i = 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]: j += 1
            if (j - i) / 100 >= minlen: out.append(((a + i) / 100, (a + j) / 100))
            i = j
        else: i += 1
    return out

# ---------- 1. whole-poem anchors ----------
ws = json.load(open(f'{WH}/00.words.json'))
ws = [w for w in ws if norm(w[2])]
W = [norm(w[2]) for w in ws]
n_words = len(W)
P, PV = [], []          # poem tokens and their verse numbers
for n in sorted(VERSES):
    for t in toks(n): P.append(t); PV.append(n)
sm = difflib.SequenceMatcher(None, P, W, autojunk=False)
anchor = {}             # verse -> list of (transcript index, token index inside verse)
pos_in_verse = []
c = {}
for v in PV: pos_in_verse.append(c.get(v, 0)); c[v] = c.get(v, 0) + 1
for blk in sm.get_matching_blocks():
    for k in range(blk.size):
        pi, wi = blk.a + k, blk.b + k
        anchor.setdefault(PV[pi], []).append((wi, pos_in_verse[pi]))
coverage = sum(1 for n in VERSES if n in anchor) / len(VERSES)
print(f'anchors: {sum(len(v) for v in anchor.values())} words, verses with an anchor: {coverage:.1%}')

def verse_first_word(n):
    """estimated transcript index where verse n starts (first anchor minus its offset in the verse)"""
    if n not in anchor: return None
    wi, j = min(anchor[n]); return max(wi - j, 0)
def verse_last_word(n):
    if n not in anchor: return None
    wi, j = max(anchor[n]); return min(wi + (len(toks(n)) - 1 - j), n_words - 1)

# ---------- 2. sections ----------
leaf = [s for s in edition['sections'] if not any(t['parent'] == s['id'] for t in edition['sections'])]
leaf.sort(key=lambda s: s['start'])
def first_known(a, b, f):
    for n in range(a, b + 1):
        r = f(n)
        if r is not None: return r
def last_known(a, b, f):
    for n in range(b, a - 1, -1):
        r = f(n)
        if r is not None: return r

# ---------- 3. per-section verse DP (as align.py) ----------
def align_section(sec, lo, hi):
    """words lo..hi-1 hold this section (title first). Returns verse dicts with absolute times."""
    a, b = sec['start'], sec['end']
    ns = list(range(a, b + 1)); K = len(ns)
    idxs = list(range(lo, hi)); n = len(idxs)
    Ws = [W[i] for i in idxs]; wss = [ws[i] for i in idxs]
    sets = {v: set(toks(v)) for v in ns}
    sc = np.full((K, n), -0.5)
    for ki, v in enumerate(ns):
        rh = toks(v)[-1]
        for i, w in enumerate(Ws):
            # a heard word ending in the verse's rhyme word counts too: whisper merges the rhyme with the word
            # before it («روانحلا» for «رِوىً حَلَا»)
            if matches(w, sets[v]) or (len(rh) >= 3 and len(w) > len(rh) and w.endswith(rh)): sc[ki, i] = wscore(w)
    fw = verse_first_word(a)
    te = (fw - lo - 1) if fw is not None and fw > lo else -1          # spoken title = words before verse a
    te = max(-1, min(te, n - K - 3))
    letters0 = {v: sum(len(t) for t in toks(v)) for v in ns}
    tstart = np.array([w[0] for w in wss]); tend = np.array([w[1] for w in wss])

    def segdp(spl):
        NEG = -1e9; WMAX = 50; s0 = te + 1
        cum = np.concatenate([np.zeros((K, 1)), np.cumsum(sc, axis=1)], axis=1)
        dp = np.full((K + 1, n + 1), NEG); bp = np.zeros((K + 1, n + 1), int); dp[0, s0] = 0
        for k in range(1, K + 1):
            exp = max(letters0[ns[k - 1]], 20) * spl + 0.5
            for j in range(s0 + k, n + 1):
                lo_ = max(s0 + k - 1, j - WMAX)
                if j - 2 <= lo_: continue
                i = np.arange(lo_, j - 2)
                t_end = tstart[j] if j < n else tend[n - 1]
                dur = np.maximum(t_end - tstart[i], 0.3)
                tot = dp[k - 1, i] + (cum[k - 1, j] - cum[k - 1, i]) - 12 * np.log(dur / exp) ** 2
                q = int(np.argmax(tot)); dp[k, j] = tot[q]; bp[k, j] = i[q]
        j = int(np.argmax(dp[K, :])); bnd = [j]
        for k in range(K, 0, -1): j = int(bp[k, j]); bnd.append(j)
        return bnd[::-1]

    spl = 0.19
    for _ in range(2):
        bnd = segdp(spl); ratios = []
        for k in range(1, K + 1):
            seg = list(range(bnd[k - 1], bnd[k]))
            if len(seg) >= 3 and sum(sc[k - 1, i] > 0 for i in seg) / len(seg) > 0.6:
                ratios.append((tend[bnd[k] - 1] - tstart[bnd[k - 1]] - 0.5) / max(letters0[ns[k - 1]], 20))
        if ratios: spl = float(np.median(ratios))
    bnd = segdp(spl)
    # Every verse rhymes in -lā: a rhyme word left after the section's last verse belongs to it. Whisper's word
    # times are sometimes squeezed here (the last word placed >1 s after the one before), so a word that is one of
    # the verse's own words may be up to 2.5 s away.
    rhyme = toks(ns[-1])[-1]          # the last verse's last word: if it follows within 3 words, all up to it is the verse's
    for look in range(3, 0, -1):
        j = bnd[K] + look - 1
        if j < n and matches(Ws[j], {rhyme}) and tstart[j] - tend[bnd[K] - 1] < 3.0:
            bnd[K] = j + 1; break
    # ...and a «-لا» rhyme word misheard by whisper (so it does not match) up to two words on, with no pause
    # in between, is the verse's end too («…عم واصلم والصلا» for «…وَصْلاً مُوَصَّلَا»).
    for look in (2, 1):
        j = bnd[K] + look - 1
        if j < n and Ws[j].endswith('لا') and len(Ws[j]) >= 3 and all(tstart[q] - tend[q - 1] < 1.0 for q in range(bnd[K], j + 1)):
            bnd[K] = j + 1; break
    # ...and nothing after the rhyme word belongs to it: the verse DP sometimes takes the title's first word
    # («سورة») into the last verse because the longer verse fits its expected length a little better.
    last_rhyme = [j for j in range(bnd[K - 1], bnd[K]) if matches(Ws[j], {rhyme})]
    if (last_rhyme and last_rhyme[-1] + 1 < bnd[K] and bnd[K] - last_rhyme[-1] - 1 <= 2
            and last_rhyme[-1] - bnd[K - 1] >= 0.5 * (bnd[K] - bnd[K - 1])):   # a title word or two, not a misread
        bnd[K] = last_rhyme[-1] + 1
    while bnd[K] < n and (Ws[bnd[K]].endswith('ل') or Ws[bnd[K]].endswith('لا')) and (
            tstart[bnd[K]] - tend[bnd[K] - 1] < 1.0 or
            (matches(Ws[bnd[K]], sets[ns[-1]]) and tstart[bnd[K]] - tend[bnd[K] - 1] < 2.5)):
        bnd[K] += 1
    # A section's first verse starts at its own first word: some readers run the title straight into it
    # («سورة يونس عليه السلام وإضجاع…») and the DP can take the last title word into the verse.
    first = toks(ns[0])[0]
    for j in range(max(bnd[0] - 3, te + 1, 0), min(bnd[0] + 4, bnd[1] - 1)):     # earliest match, a few words either side
        if matches(Ws[j], {first}) or (len(first) >= 3 and Ws[j].startswith(first[:3])):
            bnd[0] = j; break
    lab = [0] * n
    for k in range(1, K + 1):
        for i in range(bnd[k - 1], bnd[k]): lab[i] = k
    for i in range(bnd[K], n): lab[i] = K + 1
    idx = {k: [i for i in range(n) if lab[i] == k] for k in range(K + 2)}
    sil = silences_in(wss[0][0] - 3, wss[-1][1] + 3)

    def gap(prev_end, next_start):
        lo2 = prev_end - 0.8; hi2 = next_start + 1.5
        cand = [(s, e) for s, e in sil if e > lo2 and s < hi2 and e > prev_end - 0.8]
        if not cand: return None
        return max(cand, key=lambda r: (r[1] - r[0]) - 0.05 * abs((r[0] + r[1]) / 2 - (prev_end + next_start) / 2))

    present = [k for k in range(1, K + 1) if idx[k]]
    first_i = {k: idx[k][0] for k in present}; last_i = {k: idx[k][-1] for k in present}
    bounds = {}
    for j, k in enumerate(present):
        pe = wss[last_i[present[j - 1]]][1] if j else (wss[first_i[k] - 1][1] if first_i[k] > 0 else wss[0][0] - 1)
        bounds[k] = gap(pe, wss[first_i[k]][0])
    res = []
    for j, k in enumerate(present):
        v = ns[k - 1]; g = bounds[k]; flags = []
        if g: start = g[1]
        else: start = wss[first_i[k]][0] - 0.05; flags.append('nopause_start')
        if j + 1 < len(present):
            g2 = bounds[present[j + 1]]
            end = g2[0] if g2 else wss[last_i[k]][1]
            if not g2: flags.append('nopause_end')
        else:
            # Last verse of the section. Whisper's times for the rhyme word are often squeezed, and some readers
            # run straight on into the next title with no breath, so the first pause after the rhyme word only
            # counts if it comes within a word's length; otherwise the verse ends after the rhyme word's expected
            # length (its letters x this section's seconds per letter).
            rw = Ws[last_i[k]]; rs = onset(wss[last_i[k]][0]); want = max(0.6, len(rw) * spl)
            tail = [s for s, e in sil if s >= rs + 0.2 and e - s >= 0.35]     # a breath, not a dip inside the word
            if tail and tail[0] <= rs + max(2.0, 2.2 * want): end = tail[0]
            else:
                # no breath: the first short gap after half the rhyme word, else its expected length
                dips = [s for s, e in sil if rs + 0.5 * want <= s <= rs + max(2.0, 2.2 * want)]
                end = dips[0] if dips else rs + want + 0.15
                flags.append('nopause_end')
        res.append(dict(n=v, k=k, start=round(start, 2), end=round(end, 2), gs=g, flags=flags))
    missing = [ns[k - 1] for k in range(1, K + 1) if not idx[k]]

    def mscore(widx, v):
        S = sets[v]; got = {Ws[i] for i in widx}
        cov = sum(1 for t in S if t in got or any(similar(t, Ws[i]) for i in widx))
        m1 = sum(1 for i in widx if matches(Ws[i], S)) / max(len(widx), 1)
        return (m1 + cov / max(len(S), 1)) / 2
    spl2 = np.median([(r['end'] - r['start']) / max(letters0[r['n']], 1) for r in res]) if res else 0.2
    for r in res:
        v = r['n']; k = r['k']
        inside = [i for i in range(n) if wss[i][0] >= r['start'] - 0.15 and wss[i][1] <= r['end'] + 0.15 and 0 < lab[i] <= K] or idx[k]
        m = mscore(inside, v); r['match'] = round(m, 2)
        nb = [mscore(inside, ns[q - 1]) for q in (k - 1, k + 1) if 1 <= q <= K]
        if nb and max(nb) > m: r['flags'].append('neighbour')
        f0 = wss[first_i[k]][0]; l1 = wss[last_i[k]][1]
        if not (-0.8 <= r['start'] - f0 <= 1.2) or not (-1.2 <= l1 - r['end'] <= 1.2): r['flags'].append('shifted')
        d = r['end'] - r['start']; ratio = max(d, 0.01) / max(letters0[v] * spl2, 0.01); lf = max(0, 1 - abs(math.log(ratio)) * 1.5)
        pc = lambda g: 0.3 if not g else min(1, (g[1] - g[0]) / 0.5)
        pi = present.index(k); nxt = bounds.get(present[pi + 1]) if pi + 1 < len(present) else None
        mid = [s for s, e in sil if r['start'] + .35 * d < s < r['start'] + .65 * d and e - s >= .2]
        r['conf'] = round(min(1, 0.5 * min(1, m / 0.7) + 0.2 * lf + 0.2 * (pc(r['gs']) + pc(nxt)) / 2 + 0.1 * (1 if mid else .3)), 2)
        r.pop('gs'); r.pop('k')
    title_words = ' '.join(wss[i][2].strip() for i in idx[0])
    return res, missing, title_words, (wss[0][0] if idx[0] else None), round(float(spl), 3)

def fix_section_ends():
    """Whisper's word times can collapse at a section's last verse («معي فيها بيا أين جملا» all at one instant), so
    its end may stop short, at the breath between its two halves. When the verse is more than 35% shorter or longer
    than expected (letters x the section's seconds per letter), its end moves to the breath that gives the closest
    length while leaving at least 0.8 s of speech (the spoken title) before the next section's first verse."""
    byn = {r['n']: r for r in results}
    for a_, b_ in zip(sec_info, sec_info[1:]):
        L, F = byn[a_['range'][1]], byn[b_['range'][0]]
        exp = sum(len(t) for t in toks(L['n'])) * a_['spl'] + 0.5
        err = lambda end: abs(math.log(max(end - L['start'], 0.5) / exp))
        if err(L['end']) <= math.log(1.35): continue
        cands = [s for s, e in silences_in(L['start'], F['start']) if e - s >= 0.35 and s > L['start'] + 2 and F['start'] - e >= 0.8]
        best = min(cands + [L['end']], key=err)
        if best != L['end']:
            L['flags'].append(f"end_moved_from_{L['end']}"); L['end'] = round(best, 2); a_['last'] = L['end']

def fix_section_starts():
    """A section's first verse can start late when whisper squeezed its first words into one instant (verse 1078:
    «وضمهم في يزلقونك» all at 9515.6 s while they are said from 9513.1 s). When it is more than 35% off its
    expected length, its start moves to the end of the breath (>= 0.3 s) before it that gives the closest length.
    Runs before fix_inner_pairs, so a late start is not "fixed" by moving the next boundary instead."""
    byn = {r['n']: r for r in results}
    for a_, b_ in zip(sec_info, sec_info[1:]):
        L, F = byn[a_['range'][1]], byn[b_['range'][0]]
        exp = sum(len(t) for t in toks(F['n'])) * b_['spl'] + 0.5
        err = lambda st: abs(math.log(max(F['end'] - st, 0.5) / exp))
        if err(F['start']) <= math.log(1.35): continue
        cands = [e for s, e in silences_in(L['end'], F['start'] + 0.05) if e - s >= 0.3 and s > L['end'] + 0.2]
        best = min(cands + [F['start']], key=err)
        if best != F['start']:
            F['flags'].append(f"start_moved_from_{F['start']}"); F['start'] = round(best, 2); b_['first'] = F['start']

def fix_inner_pairs():
    """Two neighbouring verses of one section where one is more than 35% off its expected length (whisper merged or
    misplaced the rhyme word, e.g. «روانحلا»): move their shared boundary to the pause (>= 0.15 s) that best fits
    both lengths, if that is clearly better."""
    byn = {r['n']: r for r in results}
    for sec in sec_info:
        for n in range(sec['range'][0], sec['range'][1]):
            A_, B_ = byn[n], byn[n + 1]
            ea = sum(len(t) for t in toks(n)) * sec['spl'] + 0.5
            eb = sum(len(t) for t in toks(n + 1)) * sec['spl'] + 0.5
            cost = lambda end, start: abs(math.log(max(end - A_['start'], .5) / ea)) + abs(math.log(max(B_['end'] - start, .5) / eb))
            now = cost(A_['end'], B_['start'])
            if max(abs(math.log(max(A_['end'] - A_['start'], .5) / ea)), abs(math.log(max(B_['end'] - B_['start'], .5) / eb))) <= math.log(1.35):
                continue
            cands = silences_in(A_['start'] + 2, B_['end'] - 2, minlen=0.05)   # readers may run on with only a dip
            if not cands: continue
            # a real pause (>= 0.3 s, a breath) wins unless a mere dip fits both lengths clearly better
            best = min(cands, key=lambda c: cost(c[0], c[1]))
            pauses = [c for c in cands if c[1] - c[0] >= 0.3]
            if pauses:
                bp_ = min(pauses, key=lambda c: cost(c[0], c[1]))
                if cost(bp_[0], bp_[1]) <= cost(best[0], best[1]) + 0.15: best = bp_
            s, e = best
            if cost(s, e) < now - 0.2:
                A_['flags'].append(f"end_moved_from_{A_['end']}"); B_['flags'].append(f"start_moved_from_{B_['start']}")
                A_['end'], B_['start'] = round(s, 2), round(e, 2)

SMALL = f'{ROOT}/lab/recite/_models/ggml-small.bin'
TITLE_WORDS = {'باب', 'سوره', 'شوره', 'ذكر', 'الخاتمه', 'بابها'}
def hear(t0, t1):
    """whisper small (a different model from the one used for timing) on a piece of the source"""
    clip = f'{WH}/edge.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t0:.2f}', '-to', f'{t1:.2f}', '-i', f'{WH}/wav/00.wav', clip], check=True)
    out = subprocess.run(['whisper-cli', '-m', SMALL, '-l', 'ar', '-nt', '-np', '-f', clip], capture_output=True, text=True).stdout
    return [norm(w) for w in out.split() if norm(w)]

def fix_title_edges():
    """Where a reader runs a verse straight into a spoken title (or a title into a verse), or whisper lost words
    there, the edge can hold title words. Listen to the edge with whisper small: if a title word («باب», «سورة»,
    «ذكر», «الخاتمة») that is not one of the verse's own words is heard inside the verse, move the edge 0.1 s at a
    time until it is not; then, if a breath (>= 0.25 s) lies right next to the title (within 0.7 s), snap to it.
    Needs lab/recite/_models/ggml-small.bin."""
    if not os.path.exists(SMALL): print('fix_title_edges: no whisper small model, skipped'); return
    byn = {r['n']: r for r in results}
    def titled(words, n): return any(w in TITLE_WORDS and w not in set(toks(n)) for w in words)
    for a_, b_ in zip(sec_info, sec_info[1:]):
        L, F = byn[a_['range'][1]], byn[b_['range'][0]]
        if titled(hear(L['end'] - 3, L['end'])[-3:], L['n']):
            for k in range(1, 26):
                e = round(L['end'] - 0.1 * k, 2)
                if not titled(hear(e - 3, e)[-3:], L['n']):
                    br = [x for x in silences_in(e - 2, e) if x[1] - x[0] >= 0.25 and e - x[1] <= 0.7]
                    if br: e = round(br[-1][0], 2)
                    L['flags'].append(f"end_title_from_{L['end']}"); L['end'] = e; a_['last'] = e; break
        if titled(hear(F['start'], F['start'] + 3)[:3], F['n']):
            # A title is short: the verse starts after the first breath within 4 s. (Whisper cannot be asked where
            # the title ends: on its tail it already "hears" the verse's expected first word.)
            br = [x for x in silences_in(F['start'], F['start'] + 4.5) if x[1] - x[0] >= 0.25 and x[0] > F['start'] + 0.3]
            if br:
                F['flags'].append(f"start_title_from_{F['start']}"); F['start'] = round(br[0][1], 2); b_['first'] = F['start']
                continue
            # no breath: move until the verse's own first word is heard first
            own = toks(F['n'])[:2]
            for k in range(1, 36):
                st = round(F['start'] + 0.1 * k, 2)
                h = hear(st, st + 3)
                if h and any(similar(h[0], t) or (len(t) >= 3 and h[0].startswith(t[:3])) for t in own):
                    br = [x for x in silences_in(st, st + 2) if x[1] - x[0] >= 0.25 and x[0] - st <= 0.7]
                    if br: st = round(br[0][1], 2)
                    F['flags'].append(f"start_title_from_{F['start']}"); F['start'] = st; b_['first'] = st; break

results, sec_info = [], []
prev_last = -1
for si, sec in enumerate(leaf):
    a, b = sec['start'], sec['end']
    lo = prev_last + 1
    nxt = leaf[si + 1] if si + 1 < len(leaf) else None
    hi = (first_known(nxt['start'], nxt['end'], verse_first_word) if nxt else n_words) or n_words
    lk = last_known(a, b, verse_last_word)
    if lk is not None and nxt:
        # End the window at the later of: just after this section's own last verse (from its anchors), and the
        # next section's estimated first verse. Either estimate alone can fall short (an anchor late in the
        # next section's first verse, or a misplaced anchor in this one's last verse); words after the last
        # verse cost nothing in the DP, and the rhyme-word rule keeps the next title out.
        hi = max(lk + 4, hi)
    res, missing, title, title_t, spl = align_section(sec, lo, max(hi, lo + (b - a + 1) * 4))
    results += res
    last_end_t = max(r['end'] for r in res) if res else None
    prev_last = max([i for i in range(lo, n_words) if ws[i][1] <= (last_end_t or 0) + 0.05] or [lo])
    sec_info.append(dict(id=sec['id'], title=sec['title'], range=[a, b], missing=missing, spoken_title=title,
                         title_t=title_t, spl=spl, first=min(r['start'] for r in res), last=last_end_t))
    lows = sum(1 for r in res if r['conf'] < 0.8)
    print(f"s{sec['id']:<3} v{a}-{b} miss={missing} conf<.8={lows} mean={np.mean([r['conf'] for r in res]):.2f} title='{title[:40]}'")

fix_section_ends()
fix_section_starts()
fix_inner_pairs()
fix_title_edges()
json.dump(dict(sections=sec_info, verses=results), open(f'{WH}/align.json', 'w'), ensure_ascii=False, default=lambda o: o.item() if hasattr(o, 'item') else o)
confs = [r['conf'] for r in results]
print(f"verses timed: {len(results)}/1173; conf<0.6: {sum(c < .6 for c in confs)}; conf<0.8: {sum(c < .8 for c in confs)}; mean {np.mean(confs):.3f}")

# ---------- 4. cut into one file per section, write reciter.json and the report ----------
if CUT:
    groups = []                     # [(file id, [section ids], first section info)]
    for s in sec_info:
        if s['id'] == 83 and groups and groups[-1][1] == [82]: groups[-1][1].append(83); continue   # الخاتمة shares s82, as for Haleem
        groups.append((f"s{s['id']}", [s['id']], s))
    cuts = []
    for gi, (fid, ids, s) in enumerate(groups):
        if gi == 0:
            v1 = min(r['start'] for r in results if r['n'] == s['range'][0])
            bism = [w[0] for w in ws if norm(w[2]).startswith('بسم') and v1 - 20 < w[0] < v1]
            cuts.append(round(max((bism[-1] if bism else v1) - 0.4, 0), 2)); continue
        prev_end = max(r['end'] for r in results if r['n'] < s['range'][0])
        # the middle of the first breath after the previous verse; with no breath, at that verse's end
        cand = [c for c in silences_in(prev_end - 0.1, s['first'], minlen=0.2) if c[0] >= prev_end - 0.1]
        cut = (cand[0][0] + cand[0][1]) / 2 if cand else prev_end
        cuts.append(round(cut, 2))
    last_end = max(r['end'] for r in results)
    cuts.append(round(min(DUR, last_end + 1.5), 2))
    os.makedirs(f'{RD}/audio', exist_ok=True)
    files, verses = [], []
    for gi, (fid, ids, s) in enumerate(groups):
        t0, t1 = cuts[gi], cuts[gi + 1]
        dst = f'{RD}/audio/{fid}.mp3'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t0:.2f}', '-to', f'{t1:.2f}', '-i', SRC_MP3, '-c', 'copy',
                        '-map_metadata', '-1', '-map', '0:a', dst], check=True)
        files.append(dict(id=fid, path=f'audio/{fid}.mp3', sectionIds=ids, sourceUrl=SRC_URL, sourceStart=t0,
                          sourceEnd=t1, bytes=os.path.getsize(dst)))
        lo_n = min(x['range'][0] for x in sec_info if x['id'] in ids); hi_n = max(x['range'][1] for x in sec_info if x['id'] in ids)
        for r in results:
            if lo_n <= r['n'] <= hi_n:
                verses.append(dict(n=r['n'], file=fid, start=round(max(r['start'] - t0, 0), 2),
                                   end=round(min(r['end'], t1) - t0, 2), confidence=r['conf']))
    verses.sort(key=lambda v: v['n'])
    broken = [v for v in verses if v['end'] <= v['start'] + 1.0]
    assert not broken, f'verses with no length after cutting: {broken}'
    meta = json.load(open(f'{RD}/_meta.json'))   # id, name, source page, notes
    reciter = dict(id=meta['id'], name=meta['name'], editionId='qasim', order=meta.get('order', 99), source=meta['source'], files=files, verses=verses,
                   notes=meta.get('notes', []) + [
                       'Timings: tools/timing/align_whole.py (whole-poem file): whisper.cpp large-v3-turbo words lined up with the '
                       'edition text for anchors, then the same per-section verse DP and pause snapping as align.py.',
                       'Files: one per leaf section, cut from the single source file with ffmpeg -c copy (no re-encode) at the '
                       'middle of the longest silence before the spoken section title; الخاتمة (83) shares s82.'])
    json.dump(reciter, open(f'{RD}/reciter.json', 'w'), ensure_ascii=False, indent=1)
    # report
    L = [f"# Timing report — {meta['name']}", '', '## Summary',
         f"- Verses timed: {len(verses)} of 1173; files: {len(files)}, total {sum(f['bytes'] for f in files)/1e6:.2f} MB (cut with `-c copy`).",
         f"- Confidence < 0.6: {sum(v['confidence'] < .6 for v in verses)}; < 0.8: {sum(v['confidence'] < .8 for v in verses)}; mean {np.mean([v['confidence'] for v in verses]):.3f}.",
         f"- Source: {SRC_URL} ({DUR:.0f} s).", '- Method: see `tools/timing/align_whole.py`.', '',
         '## Sections', '| file | sections | source cut (s) | spoken title (whisper) | verses | missing |', '|---|---|---|---|---|---|']
    for gi, (fid, ids, s) in enumerate(groups):
        rng = [x['range'] for x in sec_info if x['id'] in ids]; miss = sum((x['missing'] for x in sec_info if x['id'] in ids), [])
        L.append(f"| {fid} | {', '.join(map(str, ids))} | {cuts[gi]}–{cuts[gi+1]} | {s['spoken_title'][:60]} | {rng[0][0]}–{rng[-1][1]} | {miss or ''} |")
    L += ['', '## Lowest confidence', '| verse | file | start | end | conf | flags |', '|---|---|---|---|---|---|']
    flags = {r['n']: r['flags'] for r in results}
    for v in sorted(verses, key=lambda v: v['confidence'])[:40]:
        L.append(f"| {v['n']} | {v['file']} | {v['start']} | {v['end']} | {v['confidence']} | {' '.join(flags.get(v['n'], []))} |")
    open(f'{RD}/timing-report.md', 'w').write('\n'.join(L) + '\n')
    print('wrote reciter.json, timing-report.md,', len(files), 'files')
