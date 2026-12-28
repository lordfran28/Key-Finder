"""A beginner's chart: the song's own changes, fewer of them.

From the guitar page's chart (often a reharmonised one, with a new colour on every beat) to the chords a
beginner can learn the song with:
- every chord played plainly: major, minor, 6th, 7th, minor 7th, half-diminished, diminished, sus;
  a slash chord becomes the chord it is over its root (Dm/C is Dm7, C/D is D7sus4);
- one chord per half bar at most (one per bar in a waltz), the passing ones folded into their neighbour
  (a ii–V squeezed into two beats keeps the V);
- one kind of chord per root and family for the whole song (B♭maj7 or B♭6, not both);
- at most CAP different chords: the rarest go first, each time into the chord beside it or the one that
  shares the most notes with it, whichever sits best under what is sung.
The sung pitch (voices.py) decides between close choices; it never adds a chord."""
import re, math
import numpy as np
from arrange import Chord, pc_of, simplify

CAP = 12
NAMES_FLAT = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']
NAMES_SHARP = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
KIND_PCS = {'': [0, 4, 7], 'maj7': [0, 4, 7, 11], '6': [0, 4, 7, 9], 'm': [0, 3, 7], 'm7': [0, 3, 7, 10], 'm6': [0, 3, 7, 9],
            '7': [0, 4, 7, 10], '7sus4': [0, 5, 7, 10], 'sus4': [0, 5, 7], 'm7b5': [0, 3, 6, 10], 'dim7': [0, 3, 6, 9],
            '7#5': [0, 4, 8, 10]}       # 7#5 only where FIXES asks for it
GROUP = {'': 'M', 'maj7': 'M', '6': 'M', 'm': 'm', 'm7': 'm', 'm6': 'm', '7': '7', '7sus4': 's', 'sus4': 'S',
         'm7b5': 'h', 'dim7': 'o', '7#5': '7'}

def root_name(name):
    return re.match(r'^([A-G][#b]?)', name).group(1)

def plain(name):
    """(root name, kind) for a chart chord."""
    name = name.replace('(', '').replace(')', '')
    try:
        ch = Chord(name)
    except Exception:
        return None
    rn = root_name(name); r = ch.root
    f, t, fi, sev, e = ch.family, ch.third, ch.fifth, ch.sev, ch.ext
    if f == 'dim': kind = 'dim7'
    elif f == 'hdim': kind = 'm7b5'
    elif f == 'mmaj': kind = 'm'
    elif f == 'min':
        kind = 'dim7' if fi == 6 and sev is None else 'm7' if sev == 10 else 'm6' if 9 in e else 'm'
    elif f == 'sus': kind = '7sus4'
    elif f == 'sus3' or t == 5: kind = 'sus4'
    elif f == 'dom': kind = '7'
    elif f == 'aug': kind = '7'
    else:
        kind = 'maj7' if sev == 11 else '6' if 9 in e else ''
    if ch.bass != ch.root:
        b = (ch.bass - r) % 12
        pcs = {x % 12 for x in KIND_PCS[kind]}
        if b in pcs: pass
        elif b == 10 and kind in ('', 'm', 'sus4'): kind = {'': '7', 'm': 'm7', 'sus4': '7sus4'}[kind]
        elif b == 11 and kind == '': kind = 'maj7'
        elif b == 10 and kind in ('6', 'm6'): kind = {'6': '7', 'm6': 'm7'}[kind]
        elif b == 2 and kind in ('', 'maj7', '6', 'sus4'):         # C/D: D9sus4
            bn = re.search(r'/([A-G][#b]?)', name).group(1); return (bn, '7sus4')
        elif b == 5 and kind in ('', 'maj7', '6'):                  # G/C: C major 7 (with the 9th)
            bn = re.search(r'/([A-G][#b]?)', name).group(1); return (bn, 'maj7')
        elif b == 9 and kind == 'm7': pass
    return (rn, kind)

def pcs_of(rn, kind):
    r = pc_of(rn)
    return {(r + i) % 12 for i in KIND_PCS[kind]}

def gkey(rn, kind):
    return (pc_of(rn), GROUP[kind])

def name_of(rn, kind):
    return rn + kind

# ---------------------------------------------------------------- the sung notes

class Sung:
    """The sung notes: the median pitch of each quarter second where he sings (a wide vibrato is one note),
    corrected for a record that runs sharp or flat."""
    def __init__(self, vp):
        self.ok = vp is not None
        if not self.ok: return
        t, f0, cf, rm = vp['t'], vp['f0'], vp['conf'], vp['rms']
        thr = 0.12 * np.percentile(rm, 95)
        good = (cf > 0.6) & (rm > thr) & (f0 > 70) & (f0 < 520)
        c = 1200 * np.log2(np.where(good, f0, 440.0) / 440.0)
        W = 0.25; T = []; M = []
        i = 0; n = len(t)
        while i < n:
            j = np.searchsorted(t, t[i] + W)
            g = good[i:j]
            if g.sum() >= 0.6 * max(1, j - i):
                cc = c[i:j][g]
                if np.ptp(np.percentile(cc, [20, 80])) < 160:
                    T.append(t[i]); M.append(np.median(cc))
            i = max(j, i + 1)
        M = np.array(M); T = np.array(T)
        if len(M) > 20:
            ang = 2 * np.pi * (M % 100) / 100; z = np.mean(np.exp(1j * ang))
            self.tune = float(np.angle(z) / (2 * np.pi) * 100) if abs(z) > 0.15 else 0.0
        else: self.tune = 0.0
        self.t = T
        self.m = np.round(69 + (M - self.tune) / 100).astype(int) if len(M) else np.zeros(0, int)
        self.dt = W

    def notes(self, t0, t1):
        """{midi: seconds} sung between t0 and t1 (a note counts once it has lasted a quarter second)."""
        if not self.ok: return {}
        a, b = np.searchsorted(self.t, [t0, t1])
        out = {}
        for m in self.m[a:b]: out[int(m)] = out.get(int(m), 0) + self.dt
        return out

def pc_rub(pcs, sung):
    """Seconds of singing a half step from a chord note without being one (and a sung root under a major 7th)."""
    bad = 0.0; tot = 0.0
    for m, s in sung.items():
        p = m % 12; tot += s
        if p in pcs:
            if (p - 1) % 12 in pcs: bad += s          # a chord note a half step under what is sung (the root under a major 7th)
            continue
        if (p + 1) % 12 in pcs or (p - 1) % 12 in pcs: bad += s
    return bad, tot

def fit(pcs, sung):
    """How well a chord sits under what is sung: seconds on chord notes minus seconds rubbing."""
    good = sum(s for m, s in sung.items() if m % 12 in pcs)
    bad, tot = pc_rub(pcs, sung)
    return good - 2.0 * bad

# ---------------------------------------------------------------- slots

def slots(C):
    """Each bar cut into half bars (one per bar in 3/4), each with the chord that fills most of it."""
    meter = C.get('meter') or 4
    out = []          # [bar index, at, beats, (rn, kind) or None, t0, t1]
    last = None
    for bi, b in enumerate(C['bars']):
        beats = b.get('beats') or meter
        if beats <= 0: beats = meter
        st, en = b['start'], b['end']
        spb = (en - st) / beats
        if meter == 3 or beats < 4: cuts = [0, beats]
        elif beats >= 6 and meter in (6, 12): cuts = [0, beats / 2, beats]
        else: cuts = [0, 2, beats] if beats <= 5 else [0, beats / 2, beats]
        chs = []
        for c in b['chords']:
            p = plain(c['c'])
            if p: chs.append((c['at'], c['at'] + c['beats'], p))
        for a, z in zip(cuts, cuts[1:]):
            ov = {}
            order = []
            for (x0, x1, p) in chs:
                o = max(0.0, min(z, x1) - max(a, x0))
                if o > 0:
                    if p not in ov: order.append(p)
                    ov[p] = ov.get(p, 0) + o
            if not ov:
                pick = last
            else:
                best = max(ov.values())
                tied = [p for p in order if ov[p] >= best - 1e-6]
                span = {p: sum(x1 - x0 for (x0, x1, q) in chs if q == p) for p in tied}
                tied.sort(key=lambda p: -span[p])
                pick = tied[0]
                if len(tied) >= 2:
                    p0, p1 = tied[0], tied[1]
                    # a ii-V in the space of one chord: keep the V
                    if GROUP[p0[1]] in ('m', 'h') and p1[1] in ('7', '7sus4') and (pc_of(p0[0]) - pc_of(p1[0])) % 12 == 7:
                        pick = p1
            out.append(dict(bar=bi, at=a, beats=z - a, ch=pick, t0=st + a * spb, t1=st + z * spb))
            last = pick
    # a song that starts before its first chord: give it the first chord
    first = next((s['ch'] for s in out if s['ch']), None)
    for s in out:
        if s['ch'] is None: s['ch'] = first
        else: break
    return out

# ---------------------------------------------------------------- the reduction

def tonic(C):
    k = (C.get('key') or 'C major').split('/')[-1].strip().split()
    try:
        return pc_of(k[0].replace('♭', 'b').replace('♯', '#')), (len(k) > 1 and k[1].startswith('min'))
    except Exception:
        return 0, False

def reduce(C, vp=None, cap=CAP, log=None):
    S = slots(C)
    sung = Sung(vp)
    for s in S: s['sung'] = sung.notes(s['t0'], s['t1'])
    kpc, minor = tonic(C)
    # a part in another key ("Last A, in E♭") and everything after it: its chords stand apart
    KEYCH = re.compile(r'\bin [A-G][♭♯b#]?\b(?! minor)|\([^)]*\b[A-G][♭♯]? minor\)', re.I)
    reg = 0; region = []
    for s in S:
        if KEYCH.search(C['bars'][s['bar']].get('sec') or ''): reg = 1
        region.append(reg)
    for s, r in zip(S, region): s['region'] = r
    if any(region): cap = cap + 3
    else:                                       # the key line names more than one key ("C major, then D♭ major")
        kl = C.get('key') or ''
        extra = kl.count('then') + kl.count(' and ') + kl.count('/') + (1 if '(' in kl else 0)
        if extra: cap = cap + (3 if extra == 1 else 5)
    # 1. one kind per root and family: the one that sits best under the voice, else the one most played
    groups = {}
    for s in S:
        rn, kind = s['ch']; groups.setdefault(gkey(rn, kind) + (s['region'],), []).append(s)
    melroot = {}
    for g, ss in groups.items():
        kinds = {}
        for s in ss: kinds[s['ch'][1]] = kinds.get(s['ch'][1], 0) + s['beats']
        rn = max(((s['ch'][0], s['beats']) for s in ss), key=lambda x: x[1])[0]
        rn = max({s['ch'][0] for s in ss}, key=lambda n: sum(s['beats'] for s in ss if s['ch'][0] == n))
        def score(k):
            pcs = pcs_of(rn, k)
            f = sum(fit(pcs, s['sung']) for s in ss)
            return f + 0.25 * kinds.get(k, 0)
        cands = [k for k in KIND_PCS if GROUP[k] == g[1] and k != '7#5']
        # keep to what the chart uses, plus the 6th for a major 7th (a sung root rubs the 7th)
        use = set(kinds) | ({'6'} if 'maj7' in kinds else set()) | ({'m7'} if 'm6' in kinds else set())
        best = max([k for k in cands if k in use], key=score)
        # with no singer to go by: the home chord, and a major 7th where the tune sits on the root, is a 6th
        # (a sung root rubs against the 7th); a plain triad stays a triad
        if not sung.ok and g[1] == 'M' and best == 'maj7':
            bars_ = {s['bar'] for s in ss}
            mel = [C['bars'][b].get('mel') or [] for b in bars_]
            withmel = [m for m in mel if m]
            onroot = sum(1 for m in withmel if any(x and x[0] in 'ABCDEFG' and pc_of(x.replace('♭', 'b').replace('♯', '#')) == g[0] for x in m))
            if (g[0] == kpc and not minor and not g[2]) or (withmel and onroot * 3 >= len(withmel)): best = '6'
        for s in ss: s['ch'] = (rn, best)
    # a sus that the song resolves stays a chord of its own only when it is played a good deal; else it is the chord it resolves to
    tot = {}
    for s in S: tot[s['ch']] = tot.get(s['ch'], 0) + s['beats']
    for c in [c for c in tot if c[1] == 'sus4']:
        maj = [d for d in tot if pc_of(d[0]) == pc_of(c[0]) and GROUP[d[1]] == 'M']
        if maj and tot[c] < 0.34 * (tot[c] + tot[maj[0]]):
            for s in S:
                if s['ch'] == c: s['ch'] = maj[0]
    by_root = {}
    for s in S: by_root.setdefault(pc_of(s['ch'][0]), {}).setdefault(s['ch'], 0); by_root[pc_of(s['ch'][0])][s['ch']] += s['beats']
    for r, d in by_root.items():
        dom = [c for c in d if c[1] == '7']; sus = [c for c in d if c[1] == '7sus4']
        if dom and sus:
            keep = max(dom + sus, key=lambda c: d[c])
            for s in S:
                if s['ch'] in dom + sus: s['ch'] = keep
    # 2. the vocabulary
    def vocab():
        v = {}
        for s in S: v[s['ch']] = v.get(s['ch'], 0) + s['beats']
        return v
    protect = {S[-1]['ch']}
    for s in S:
        if pc_of(s['ch'][0]) == kpc and GROUP[s['ch'][1]] == ('m' if minor else 'M'): protect.add(s['ch'])
    EDGE = re.compile(r'intro|ending|outro|coda|interlude|instrumental|solo|tag|vamp', re.I)
    edge = [bool(EDGE.search(C['bars'][s['bar']].get('sec') or '')) for s in S]
    if all(edge): edge = [False] * len(S)
    while True:
        v = vocab()
        uses = {}
        for i, s in enumerate(S):
            if i == 0 or S[i - 1]['ch'] != s['ch']: uses[s['ch']] = uses.get(s['ch'], 0) + 1
        body = {s['ch'] for s, e in zip(S, edge) if not e}
        weak = [c for c in v if c not in protect]
        if not weak: break
        def prio(c):
            if c not in body: return (0, v[c])                                  # only in the intro or ending
            if (uses[c] == 1 and v[c] <= 2) or (c[1] == 'dim7' and uses[c] <= 3): return (1, v[c])   # passing
            return (2, v[c] + 2 * uses[c])
        w = min(weak, key=prio); pw = prio(w)
        if pw[0] == 2 and len(v) <= cap: break
        if pw[0] < 2 and len(v) <= 6: break
        others_all = [c for c in v if c != w]
        wp = pcs_of(*w); wr = pc_of(w[0])
        changed = False; plan = []; worst = -99.0
        for i, s in enumerate(S):
            if s['ch'] != w: continue
            prev = next((S[j]['ch'] for j in range(i - 1, -1, -1) if S[j]['ch'] != w), None)
            nxt = next((S[j]['ch'] for j in range(i + 1, len(S)) if S[j]['ch'] != w), None)
            def cost(c):
                cp = pcs_of(*c); cr = pc_of(c[0])
                share = len(cp & wp)
                x = -1.6 * share - 0.9 * fit(cp, s['sung']) / max(0.3, s['t1'] - s['t0'])
                if share <= 1: x += 3.0
                if cr == wr:                                                       # the same root: good, unless major and minor are swapped
                    w3 = ((wr + 3) % 12 in wp, (wr + 4) % 12 in wp); c3 = ((cr + 3) % 12 in cp, (cr + 4) % 12 in cp)
                    x += 2.5 if (w3[0] != c3[0] and w3[1] != c3[1]) else -2.0
                if w[1] in ('7', '7sus4') and c[1] in ('7', '7sus4') and (cr - wr) % 12 == 6: x -= 3.0     # a tritone substitute: the dominant it stands for
                if GROUP[w[1]] in ('m', 'h') and c[1] in ('7', '7sus4') and (wr - cr) % 12 == 7: x -= 2.0  # a ii before its V: the V
                if c == prev: x -= 1.2
                if c == nxt: x -= 0.6
                to_next = nxt is not None and c[1] in ('7', '7sus4') and (cr - pc_of(nxt[0])) % 12 == 7
                if w[1] == '7' and nxt is not None and (wr - pc_of(nxt[0])) % 12 == 1 and to_next: x -= 3.0   # a tritone sub: its V
                elif w[1] == '7' and to_next: x -= 1.0
                if w[1] == 'dim7' and c[1] == '7' and (cr - wr) % 3 == 2: x -= 1.5 + (1.5 if to_next else 0)  # a diminished: the 7♭9 it hides
                if nxt is not None and nxt in protect and pc_of(nxt[0]) == kpc:                              # into the home chord: V, or ii
                    if to_next: x -= 2.0
                    elif c[1] in ('m7', 'm7b5') and (cr - kpc) % 12 == 2: x -= 1.0
                return x
            here = {x['ch'] for x in S if x['region'] == s['region']}
            others = [c for c in others_all if c in here] or others_all
            best = min(others, key=cost)
            plan.append((s, best)); worst = max(worst, cost(best))
        # nothing in the song can stand for it (no chord shares two of its notes): it stays, up to two over the count
        if worst > -2.0 and len(v) <= cap + 2 and (pw[0] == 2 or v[w] >= 4):
            protect.add(w); continue
        # a passing chord stays when nothing else sits as well under what is sung there
        if pw[0] < 2:
            dur = lambda s: max(0.3, s['t1'] - s['t0'])
            lose = sum((fit(wp, s['sung']) - fit(pcs_of(*b), s['sung'])) / dur(s) for s, b in plan)
            if lose > 0.25 * len(plan):
                protect.add(w); continue
        for s, best in plan:
            if log is not None: log.append(f"{C['bars'][s['bar']]['label']}: {name_of(*w)} → {name_of(*best)}")
            s['ch'] = best; changed = True
        if not changed: break
    return S

# by hand, where the guitar page's chart is a transcription that wanders: the plain chord in the key
OVERRIDE = {
 'the-christmas-song': {'Cm6': 'Cm7', 'C6': 'C7', 'Fmaj7': 'F7', 'F': 'F7'},
 'it-had-to-be-you': {'E7': 'Bb7'},          # the guitar's E7 stands for B♭7, which the song has anyway
}

# whole bars by hand: {bar label: [chord for each half bar]}
OVERRIDE_BARS = {
 'the-christmas-song': {'1': ['Bb6', 'Bb6'], '2': ['Cm7', 'F7']},      # the intro on the home chord, then ii–V into it
 'i-wonder-whos-kissing-her-now': {'1.24': ['Fm6', 'Fm6'], '2.24': ['Fm6', 'Fm6']},   # Dean holds D on "won-der if": Fm6 has it, Fm7's E♭ rubs
 # 17 Nov: he holds C♯ over D minor (D minor major 7 on the guitar page), and D over E♭ minor after the key change: the
 # minor 7th the beginner chart had put there (C, D♭) sat a half step from his note. The plain minor chord has no 7th.
 'it-had-to-be-you': {'15': ['Bbm7', 'F7'], '47': ['Bbm7', 'F7']},       # F7 into B♭ minor, as the song has it
 'cloudy': {'18': ['D#m7', 'Dm'], '34': ['D#m7', 'Dm'], '56': ['Em', 'Ebm'], '64': ['Em', 'Ebm']},
}

# Bars corrected by hand on a page already on the shelf (build.py SLUG --from-page): {bar index from 0: [chord for each half bar]}.
# 26 December 2026: every page was checked against its guitar page; these bars had a chord that wasn't the song's
# (a major chord where the song has the minor, a sus that never resolved, a relative-major part played on the minor).
FIXES = {
 'cloudy': {45: ['G#7', 'G#7']},
 'dormir-contigo': {3: ['Bm7', 'C#7'], 22: ['Bm7', 'C#7']},
 'everything-happens-to-me': {21: ['C#m7', 'F#m7'], 24: ['D#7', 'D#7'], 25: ['G#maj7', 'C#7'], 56: ['D#7', 'D#7'], 57: ['G#maj7', 'C#7']},
 'i-cant-get-started': {6: ['C#7', 'F#m7'], 14: ['C#7', 'Fmaj7']},
 'i-wonder-whos-kissing-her-now': {21: ['G7', 'G7']},
 'in-over-my-head': {35: ['B', 'B'], 39: ['B', 'B'], 61: ['B', 'B'], 65: ['B', 'B']},
 'isnt-it-romantic': {65: ['Bbmaj7', 'Bbmaj7']},
 'ive-never-been-in-love-before': {1: ['Bb7', 'Bb7'], 6: ['Eb7', 'Eb7'], 17: ['Bbm7', 'Bbm7'], 33: ['Ebm7', 'Ebm7'], 34: ['Eb7', 'Eb7'], 61: ['Eb7', 'Eb7'], 67: ['Ab6', 'Eb7'], 68: ['Fm7', 'Cm7'], 69: ['Bbm7', 'Ab6'], 70: ['Bbm7', 'Eb7'], 72: ['Bbm7', 'C7'], 73: ['Fm7', 'Bbm7'], 74: ['Eb7', 'Eb7'], 75: ['Ab6', 'Ab6'], 76: ['Ab6', 'Ab6'], 77: ['Ab6', 'Ab6'], 79: ['Bbm7', 'Bbm7'], 81: ['Ebm7', 'Ebm7'], 82: ['Eb7', 'Eb7'], 109: ['Ebm7', 'Ebm7'], 116: ['Bbm7', 'Bbm7']},
 'my-one-and-only-love': {35: ['Dm7', 'G7']},
 'no-me-platiques-mas': {29: ['Cm7', 'Cm7'], 53: ['Cm7', 'Cm7']},
 'ochi-chyornye': {54: ['B7'], 71: ['C'], 72: ['C'], 73: ['F'], 74: ['F'], 75: ['C'], 76: ['G7'], 77: ['C']},
 'propuesta': {14: ['D'], 23: ['E7', 'E7']},
 'somos-novios': {3: ['Cmaj7', 'Cm6'], 35: ['E7', 'E7'], 53: ['E7', 'E7']},
 'thats-all': {6: ['Abmaj7', 'G7'], 14: ['Abmaj7', 'G7'], 20: ['Ab7', 'Ab7'], 22: ['Ab7', 'Ab7'], 37: ['Ab7', 'Ab7'], 39: ['Ab7', 'Ab7'], 40: ['Dbmaj7', 'G7']},
 'the-very-thought-of-you': {7: ['E6'], 8: ['E6'], 68: ['F#7']},
 'viva-la-vida': {3: ['C#m7', 'B'], 7: ['C#m7', 'B'], 11: ['C#m7', 'B'], 15: ['C#m7', 'B'], 19: ['C#m7', 'B'], 23: ['C#m7', 'B'], 27: ['C#m7', 'B'], 31: ['C#m7', 'B'], 35: ['C#m7', 'B'], 39: ['C#m7', 'B'], 43: ['C#m7', 'B'], 48: ['C#m7', 'B'], 52: ['C#m7', 'B'], 56: ['C#m7', 'B'], 60: ['C#m7', 'B'], 64: ['C#m7', 'B'], 68: ['C#m7', 'B'], 72: ['C#m7', 'B'], 76: ['C#m7', 'B'], 80: ['C#m7', 'B'], 84: ['C#m7', 'B'], 106: ['C#m7', 'B'], 110: ['C#m7', 'B'], 114: ['C#m7', 'B'], 118: ['C#m7', 'B'], 124: ['C#m7', 'B'], 132: ['C#m7', 'B'], 140: ['C#m7', 'B'], 144: ['C#m7', 'B'], 148: ['C#m7', 'B'], 152: ['C#m7', 'B']},
 'what-a-difference-a-day-made': {0: ['Em7', 'Gm6'], 1: ['Bm7', 'Bm7'], 2: ['Em7', 'Em7'], 4: ['A7', 'A7'], 10: ['Gm6', 'A7'], 12: ['Dmaj7', 'Dmaj7'], 20: ['A7', 'A7'], 21: ['Em7', 'Em7'], 22: ['Em7', 'A7'], 26: ['Gm6', 'A7'], 27: ['Dmaj7', 'Dmaj7'], 35: ['Dmaj7', 'Dmaj7'], 41: ['Em7', 'Gm6'], 44: ['Dmaj7', 'Dmaj7'], 53: ['Fm7', 'Fm7'], 54: ['Fm7', 'Bb7'], 67: ['Eb6', 'Eb6'], 68: ['Fm7', 'Bb7'], 70: ['Fm7', 'Fm7'], 71: ['Eb6', 'Eb6'], 72: ['Abm6', 'Bb7']},
 'youd-be-so-nice-to-come-home-to': {31: ['E7', 'Am7'], 99: ['Cm', 'Cm'], 100: ['Cm', 'Cm'], 101: ['Cm', 'Cm']},
 'youll-never-know': {12: ['Eb7', 'Eb7']},
 # the songs added on 26 December 2026: where the count of chords had folded a chord into one that isn't the song's
 'fly-me-to-the-moon': {52: ['Cmaj7', 'Cmaj7']},
 'gorod-vlyublyonnyh-lyudey': {95: ['Eb7sus4', 'Fm']},
 'i-dont-want-to-set-the-world-on-fire': {10: ['B7', 'B7']},
 'i-just-want-to-be-your-everything': {0: ['Ab', 'Bb'], 58: ['Ab', 'Bb']},
 'it-was-almost-like-a-song': {33: ['C#7', 'C#7']},
 'ive-been-there': {43: ['F7', 'F7']},
 'j-w-dick-1897-rag': {2: ['A7', 'A7'], 5: ['C', 'A7'], 42: ['A7', 'A7']},
 'moonglow': {20: ['F6', 'F6'], 54: ['F6', 'F6']},
 'night-and-day': {90: ['Gm7', 'Gm7'], 112: ['Gm7', 'Gm7'], 114: ['Bbmaj7', 'Gm7']},
 'nothings-gonna-change-my-love-for-you': {5: ['F#m7', 'E'], 9: ['F#m7', 'E'], 27: ['F#m7', 'E'], 31: ['F#m7', 'E'], 13: ['A', 'D6'], 35: ['A', 'D6'], 48: ['D7', 'Gm'], 56: ['D7', 'Gm'], 60: ['D7', 'Gm'], 64: ['D7', 'Gm']},
 'that-old-feeling': {45: ['G#7', 'G#7'], 46: ['G#7', 'E7'], 64: ['Gm6', 'Gm6']},
 'the-nearness-of-you': {30: ['Dm7', 'Dm7'], 36: ['Dm7', 'G7'], 51: ['Dm7', 'G7']},
 'there-will-never-be-another-you': {15: ['Bbm7', 'Bbm7'], 47: ['Bbm7', 'Bbm7']},
 'ty-mama': {42: ['Ebm', 'Bb']},
 'u-tvoego-okna': {123: ['Em6', 'Em6']},
 'ya-vas-lyublyu': {17: ['F#m7'], 37: ['F#m7'], 23: ['E6'], 43: ['E6'], 29: ['C#maj7'], 49: ['C#maj7'], 32: ['A7'], 52: ['A7']},
 'my-love': {57: ['Bb', 'D7']},
 # 27 December 2026
 'dicitencello-vuje': {17: ['A7', 'A7'], 57: ['A7', 'A7']},
 'ty-moy-bog': {0: ['A6', 'A6'], 2: ['A6', 'A6'], 4: ['A6', 'A6'], 77: ['Am', 'B7'], 85: ['Am', 'B7']},
 'youre-nobody-till-somebody-loves-you': {7: ['Eb', 'Eb'], 8: ['F7', 'F7'], 26: ['F7', 'F7'], 27: ['Eb', 'Eb'], 42: ['F#7', 'F#7'], 43: ['E', 'E'], 46: ['F#7', 'B7'], 50: ['Am6', 'Am6']},
 'raindrops-keep-fallin-on-my-head': {12: ['Ab7sus4', 'Ab7'], 21: ['Ab7sus4', 'Ab7'], 30: ['Ab7sus4', 'Ab7'], 31: ['Ab7sus4', 'Ab7'], 40: ['Ab7sus4', 'Ab7'], 51: ['Ab7sus4', 'Ab7'], 52: ['Ab7sus4', 'Ab7'], 61: ['Ab7sus4', 'Ab7'], 70: ['Ab7sus4', 'Ab7'], 1: ['Ebm7', 'Ab7'], 3: ['Ebm7', 'Ab7']},
 'just-like-starting-over': {32: ['Eb7#5','Eb7#5'], 33: ['Eb7#5','Eb7#5'], 78: ['Eb7#5','Eb7#5'], 79: ['Eb7#5','Eb7#5'], 0: ['Bb7', 'Bb7'], 98: ['F7', 'F7'], 99: ['E', 'E'], 102: ['F7', 'F7'], 103: ['E', 'Abm6']},
 'heart-and-soul': {57: ['Gm6', 'Gm6'], 6: ['D', 'Bm7'], 24: ['G', 'F#7'], 25: ['B7', 'E7'], 26: ['A7', 'D7'], 32: ['D', 'Bm7'], 54: ['Gm6', 'A7'], 55: ['Gm6', 'Gm6'], 56: ['Gm6', 'Gm6'], 59: ['Gm6', 'Gm6']},
 'break-it-to-me-gently': {0: ['Ab', 'Ab'], 1: ['Abm', 'Abm'], 2: ['Eb', 'Eb'], 3: ['Bb7', 'Bb7'], 11: ['C7', 'C7'], 27: ['C7', 'C7'], 38: ['F', 'F']},
 'stariy-klen': {2: ['C7', 'C7'], 90: ['D7', 'D7'], 116: ['E7', 'E7']},
 'easy-to-love': {6: ['Gm7', 'C7'], 28: ['G7', 'G7']},
 'ya-vstretil-vas': {38: ['Eb', 'Eb'], 108: ['Ab', 'Ab']},
 'ive-got-my-love-to-keep-me-warm': {21: ['C7', 'C7'], 62: ['C7', 'C7']},
 'close-to-you': {23: ['Esus4', 'A']},
}

def fix(slug, S):
    for bi, chs in FIXES.get(slug, {}).items():
        ss = [s for s in S if s['bar'] == int(bi)]
        for s, c in zip(ss, chs): s['ch'] = (root_name(c), '7#5') if c.endswith('7#5') else plain(c)
    return S

def override(slug, S, C=None):
    m = OVERRIDE.get(slug, {})
    for s in S:
        n = name_of(*s['ch'])
        if n in m:
            k = plain(m[n]); s['ch'] = k
    if C is not None:
        for lab, chs in OVERRIDE_BARS.get(slug, {}).items():
            ss = [s for s in S if C['bars'][s['bar']]['label'] == lab]
            for s, c in zip(ss, chs): s['ch'] = plain(c)
    return S

def to_chart(C, S):
    """The chart again, bar by bar, with the beginner's chords."""
    bars = []
    byb = {}
    for s in S: byb.setdefault(s['bar'], []).append(s)
    out = dict(C); out['bars'] = []
    for bi, b in enumerate(C['bars']):
        ch = []
        for s in byb.get(bi, []):
            n = name_of(*s['ch'])
            if ch and ch[-1]['c'] == n: ch[-1]['beats'] += s['beats']
            else: ch.append(dict(c=n, beats=s['beats'], at=s['at']))
        nb = dict(b); nb['chords'] = ch
        out['bars'].append(nb)
    return out

def report(C, S):
    v = {}
    for s in S: v[name_of(*s['ch'])] = v.get(name_of(*s['ch']), 0) + s['beats']
    return v
