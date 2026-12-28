"""Reads a lead sheet (MusicXML in an .mxl): the bars as printed, each with its tune and words.
    load(path) -> [dict(len=beats, notes=[dict(at, d, m, stop, w)])]   w: {verse: (syllable, joined to the next)}"""
import zipfile
import xml.etree.ElementTree as ET
from fractions import Fraction as F
STEP = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

def load(path):
    z = zipfile.ZipFile(path)
    r = ET.fromstring(z.read([x for x in z.namelist() if x.endswith('.xml') and 'META' not in x][0]))
    div = 1; bars = []; meter = (4, 4); key = 0
    for m in r.find('part').findall('measure'):
        t = F(0); notes = []; end = F(0)
        for e in m:
            if e.tag == 'attributes':
                if e.find('divisions') is not None: div = int(e.findtext('divisions'))
                if e.find('time') is not None: meter = (int(e.findtext('time/beats')), int(e.findtext('time/beat-type')))
                if e.find('key') is not None: key = int(e.findtext('key/fifths'))
            elif e.tag == 'backup': t -= F(int(e.findtext('duration')), div)
            elif e.tag == 'forward': t += F(int(e.findtext('duration')), div)
            elif e.tag == 'note' and e.find('grace') is None and e.find('chord') is None:
                d = F(int(e.findtext('duration')), div)
                if e.find('pitch') is not None and (e.findtext('voice') or '1') == '1':
                    w = {}
                    for l in e.findall('lyric'):
                        s = ''.join(x.text or '' for x in l.findall('text')).strip().strip('-').strip()
                        if s: w[l.get('number') or '1'] = (s, l.findtext('syllabic') in ('begin', 'middle'))
                    notes.append(dict(at=float(t), d=float(d), w=w, stop='stop' in [x.get('type') for x in e.findall('tie')],
                                      m=12 * (int(e.findtext('pitch/octave')) + 1) + STEP[e.findtext('pitch/step')] + int(float(e.findtext('pitch/alter') or 0))))
                t += d
            end = max(end, t)
        bars.append(dict(len=float(end), notes=notes, meter=meter, key=key))
    # a short first bar is a pick-up: its notes belong at the end of a full bar
    full = meter[0] * 4 / meter[1]
    for b in bars[:1] + [x for x in bars[1:] if 0 < x['len'] < full and x['notes'] and x is not bars[-1]]:
        if b['len'] < full and b is bars[0]:
            for n in b['notes']: n['at'] += full - b['len']
    return bars
