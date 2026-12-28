"""Chord charts for the piano pages, read from the guitar arrangement pages (the artifacts' own data):
bars in playing order with their start times, chords and beats, where the voice sings and rests, the
sung pitch classes per bar where the page has them, and the words for songs whose words are free."""
import re, json, os, sys
SP = '/tmp/claude-0/-home-claude/32eff81e-a259-5caa-a171-2530c104e7b0/scratchpad'
FF = '/home/claude/fret-finder/songs'
# slug: (title, page, voice mix, guitar track the mix was built on, words are free, source artifact)
SONGS = {
 'it-had-to-be-you': ('It Had to Be You', 'imp/ihtby', None, FF + '/it-had-to-be-you/ihtby-guitar.mp3', True, 'https://claude.ai/artifact/6BtQavYFM9hSJ2Me5QAkE2'),
 'misty': ('Misty', 'imp/misty', 'imp/misty/misty-voice.mp3', FF + '/misty/misty-guitar.mp3', False, 'https://claude.ai/artifact/N4AM8jZCR5tufb2WFAgDvf'),
 'my-one-and-only-love': ('My One and Only Love', 'imp/moaol', 'imp/moaol/moaol-voice.mp3', FF + '/my-one-and-only-love/moaol-guitar.mp3', False, 'https://claude.ai/artifact/AGyGzPVkPp5yz1it26wRYz'),
 'ive-got-a-crush-on-you': ('I’ve Got a Crush on You', 'imp/crush', 'imp/crush/crush-all.mp3', FF + '/ive-got-a-crush-on-you/crush-tpt.mp3', False, 'https://claude.ai/artifact/Uo7oWw6UJnXGMNGmXApb9b'),
 'where-or-when': ('Where or When', 'cand/wow', 'cand/wow/wow-voice.mp3', 'cand/wow/wow-guitar.mp3', False, 'https://claude.ai/artifact/4xSnXgbBPrH6hvFGfZGUm7'),
 'ill-be-seeing-you': ('I’ll Be Seeing You', 'cand2/ibsy', 'cand2/ibsy/ibsy-voice.mp3', 'cand2/ibsy/ibsy-guitar.mp3', False, 'https://claude.ai/artifact/8FytBUK6Ta89MjaKt6pvNh'),
 'youd-be-so-nice-to-come-home-to': ('You’d Be So Nice to Come Home To', 'cand2/ybsn', 'cand2/ybsn/ybsn-voice.mp3', 'cand2/ybsn/ybsn-guitar.mp3', False, 'https://claude.ai/artifact/Xs4UBHmPTGzgXD8rndhAUj'),
 'i-cover-the-waterfront': ('I Cover the Waterfront', 'cand2/icw', 'cand2/icw/icw-voice.mp3', 'cand2/icw/icw-guitar.mp3', False, 'https://claude.ai/artifact/Vbmmcu3AE5EgetcHuRxr98'),
 'how-deep-is-the-ocean': ('How Deep Is the Ocean', 'cand2/hd', 'cand2/hd/hd-full-guide.mp3', 'cand2/hd/hd-full-guitar.mp3', False, 'https://claude.ai/artifact/XC2r8KEnJCSD4D8HzFP9fN'),
 'everything-happens-to-me': ('Everything Happens to Me', 'cand2/eh', 'cand2/eh/eh-full-guide.mp3', 'cand2/eh/eh-full-guitar.mp3', False, 'https://claude.ai/artifact/8rASRS49dTVzJyEhfQgZAn'),
 'ive-never-been-in-love-before': ('I’ve Never Been in Love Before', 'cand2/nb', 'cand2/nb/nb-full-guide.mp3', 'cand2/nb/nb-full-guitar.mp3', False, 'https://claude.ai/artifact/PA5ZtDeeuHR1JiM8kjeeB9'),
 'i-cant-get-started': ('I Can’t Get Started', 'cand2/icgs', 'cand2/icgs/icgs-voice.mp3', 'cand2/icgs/icgs-guitar.mp3', False, 'https://claude.ai/artifact/4wTiuPBh3qXXjJAeB2uGEo'),
 'but-not-for-me': ('But Not for Me', 'cand2/bnfm', 'cand2/bnfm/bnfm-voice.mp3', 'cand2/bnfm/bnfm-guitar.mp3', False, 'https://claude.ai/artifact/Et3rUJfVQxukan9xbpkZaN'),
 'i-wish-you-love': ('I Wish You Love', 'cand2/iwyl', 'cand2/iwyl/iwyl-voice.mp3', 'cand2/iwyl/iwyl-guitar.mp3', False, 'https://claude.ai/artifact/LwRpi6qtVjrNyw3Q6pKZM3'),
 'thats-all': ('That’s All', 'cand/tha', 'cand/tha/tha-voice.mp3', 'cand/tha/tha-guitar.mp3', False, 'https://claude.ai/artifact/1bwSv2Hjm4goNH2XRjuwZ3'),
 'youll-never-know': ('You’ll Never Know', 'cand/ynk', 'cand/ynk/ynk-voice.mp3', 'cand/ynk/ynk-guitar.mp3', False, 'https://claude.ai/artifact/87sUJ8po8da8QaeSFo6KTe'),
 'isnt-it-romantic': ('Isn’t It Romantic', 'cand/iir', 'cand/iir/iir-voice.mp3', 'cand/iir/iir-guitar.mp3', False, 'https://claude.ai/artifact/Fv5e5rY8ZFiMc2Zbyt4JnD'),
 'the-christmas-song': ('The Christmas Song', 'cand/xmas', 'cand/xmas/xmas-voice.mp3', 'cand/xmas/xmas-guitar.mp3', False, 'https://claude.ai/artifact/MgvWpLNf6gsyST6f5Un7zH'),
 'white-christmas': ('White Christmas', 'cand/wc', 'cand/wc/wc-voice.mp3', 'cand/wc/wc-guitar.mp3', False, 'https://claude.ai/artifact/Co2r35HDPKiTgdmCfS5Fyz'),
 'dont-get-around-much-anymore': ('Don’t Get Around Much Anymore', 'cand/dga', None, 'cand/dga/dga-guitar.mp3', False, 'https://claude.ai/artifact/NcuGWZPc7DFzZhQrGXmEKX'),
 'for-all-we-know': ('For All We Know', 'cand2/fawk', 'cand2/fawk/fawk-with-hartman.mp3', 'cand2/fawk/fawk-guitar.mp3', False, 'https://claude.ai/artifact/ADVd6hX4bytUQvND41D3Ce'),
 'what-a-difference-a-day-made': ('What a Diff’rence a Day Made', 'cand2/wad', 'cand2/wad/wad-long-voice.mp3', 'cand2/wad/wad-long-guitar.mp3', False, 'https://claude.ai/artifact/Prio4YakfMdJKrbtph8KXV'),
 'i-wonder-whos-kissing-her-now': ('I Wonder Who’s Kissing Her Now', 'imp/khn', 'imp/khn/iwonder-full-dean.mp3', FF + '/i-wonder-whos-kissing-her-now/iwonder-full.mp3', True, 'https://claude.ai/artifact/2UiV3kZd44SBgjFsJicj9t'),
 'i-get-along-without-you-very-well': ('I Get Along Without You Very Well', None, '/home/claude/igaw2/out/igaw-voice.mp3', FF + '/i-get-along-without-you-very-well/igaw-guitar.mp3', False, ''),
 'the-very-thought-of-you': ('The Very Thought of You', None, '/home/claude/tvt/out/tvt-voice.mp3', FF + '/the-very-thought-of-you/tvt-guitar.mp3', False, ''),
 'propuesta': ('Propuesta', None, '/home/claude/prop/out/propuesta-voice.mp3', FF + '/propuesta/propuesta-guitar.mp3', False, ''),
 'llegar-a-viejo': ('Llegar a viejo', None, '/home/claude/llegar/out/llegar-voice.mp3', FF + '/llegar-a-viejo/llegar-guitar.mp3', False, ''),
 'seria-fantastico': ('Sería fantástico', 'imp/seria', 'imp/seria/serrat-voice.mp3', FF + '/seria-fantastico/serrat-guitar.mp3', False, 'https://claude.ai/artifact/9ngaXqjVvuoUwYW611g9ax'),
 'barquito-de-papel': ('Barquito de papel', 'imp/bq', 'imp/bq/bq-with-serrat.mp3', 'imp/bq/bq-guitar.mp3', False, 'https://claude.ai/artifact/41Ke1uXfPjvGgNGxdb4nAW'),
 'it-keeps-you-runnin': ('It Keeps You Runnin’', 'cand/ikyr', 'cand/ikyr/ikyr-voice.mp3', 'cand/ikyr/ikyr-guitar.mp3', False, 'https://claude.ai/artifact/8C4CDBrJq9CNP47sdmbmZs'),
 'ya-vas-lyubil': ('Я вас любил', 'imp/yvl', 'imp/yvl/yvl-voice.mp3', FF + '/ya-vas-lyubil/yvl-guitar.mp3', True, 'https://claude.ai/artifact/7Z9p2XX6TiXmub6vQkxUDp'),
 'are-you-lonesome-tonight': ('Are You Lonesome Tonight', 'imp/lonesome', 'imp/lonesome/are-you-lonesome-tonight-full.mp3', None, False, 'https://claude.ai/artifact/FZTia6X1K3LYFfWMrf3inx'),
 'love-me-tender': ('Love Me Tender', 'imp/tender', 'imp/tender/love-me-tender-full.mp3', None, False, 'https://claude.ai/artifact/TKwKKst9Md8KPRZwodnxNL'),
 'somos-novios': ('Somos novios', 'cand/sn', 'cand/sn/sn-voice.mp3', 'cand/sn/sn-guitar.mp3', False, 'https://claude.ai/artifact/AEVF3mrrucvpyya1obNeEd'),
 'no-me-platiques-mas': ('No me platiques más', 'cand/nmp', 'cand/nmp/nmp-voice.mp3', 'cand/nmp/nmp-guitar.mp3', False, 'https://claude.ai/artifact/CV3UTWqvY2TFkiqdmifch3'),
 'dormir-contigo': ('Dormir contigo', 'cand/dc', 'cand/dc/dc-voice.mp3', 'cand/dc/dc-guitar.mp3', False, 'https://claude.ai/artifact/PqbnioxyBcECrg7sgGQDQk'),
 'in-over-my-head': ('In Over My Head', 'cand/iomh', 'cand/iomh/iomh-voice.mp3', 'cand/iomh/iomh-guitar.mp3', False, 'https://claude.ai/artifact/QwWvtJjfrzE3RTfnZtRM6N'),
 'so-i-could-find-my-way': ('So I Could Find My Way', 'cand/enya', 'cand/enya/enya-voice.mp3', 'cand/enya/enya-guitar.mp3', False, 'https://claude.ai/artifact/8zyE7XMxeH6dqbRKSadnXu'),
 'cloudy': ('Cloudy', 'cand2/cloudy', 'cand2/cloudy/cloudy-voice.mp3', 'cand2/cloudy/cloudy-guitar.mp3', False, 'https://claude.ai/artifact/L26FbKBMXk5PMciNapffRy'),
 'glinka-ya-pomnyu': ('Glinka – Я помню чудное мгновенье', 'imp/irm', 'imp/irm/irm-voice.mp3', FF + '/glinka-ya-pomnyu/irm-guitar.mp3', True, 'https://claude.ai/artifact/YJ1nqyjFFETmyfsKdKjG16'),
 'you-dont-mess-around-with-jim': ('You Don’t Mess Around with Jim', 'imp/jim', 'imp/jim/jim-voice.mp3', FF + '/you-dont-mess-around-with-jim/jim-guitar.mp3', False, 'https://claude.ai/artifact/64rNZEHDwajoH9L7h8ZSu1'),
 'viva-la-vida': ('Viva la Vida', FF + '/viva-la-vida', None, None, False, 'https://claude.ai/artifact/3948g7GC9bnJUDxhy4NamV'),
 'ochi-chyornye': ('Очи чёрные (Dark Eyes)', FF + '/ochi-chyornye', 'oci-voice.mp3', 'oci-guitar.mp3', True, 'https://claude.ai/artifact/Dtod3AhL34hbdMYfsuDcQG'),
}

# Added 26 December 2026 from the guitar pages on the Fret Finder shelf, piano track only (no singer's mix at hand).
# slug: (title, words shown). Words are shown for songs out of copyright, and where the guitar page prints only
# first-word cues in the open; for every other song the page shows no words.
MORE = {
 'brucio-di-te': ('Brucio di te', False),
 'caccini-amarilli-mia-bella': ('Caccini – Amarilli, mia bella', True),
 'cesti-si-mantiene-il-mio-amor': ('Cesti – Si mantiene il mio amor', True),
 'close-to-you': ('Close to You', False),
 'deh-vieni-alla-finestra': ('Mozart – Deh vieni alla finestra', True),
 'fly-me-to-the-moon': ('Fly Me to the Moon', False),
 'from-the-heart-of-me': ('From the Heart of Me', False),
 'gluck-o-del-mio-dolce-ardor': ('Gluck – O del mio dolce ardor', True),
 'god-only-knows': ('God Only Knows', False),
 'gorod-vlyublyonnyh-lyudey': ('Город влюблённых людей', False),
 'have-your-way': ('Have Your Way', False),
 'i-dont-want-to-set-the-world-on-fire': ('I Don’t Want to Set the World on Fire', False),
 'i-fall-in-love-too-easily': ('I Fall In Love Too Easily', False),
 'i-just-want-to-be-your-everything': ('I Just Want to Be Your Everything', False),
 'i-only-have-eyes-for-you': ('I Only Have Eyes for You', False),
 'if-i-ever-lose-this-heaven': ('If I Ever Lose This Heaven', False),
 'ill-get-by': ('I’ll Get By', True),
 'im-in-the-mood-for-love': ('I’m in the Mood for Love', False),
 'it-must-have-been-the-roses': ('It Must Have Been the Roses', False),
 'it-was-almost-like-a-song': ('It Was Almost Like a Song', False),
 'ive-been-there': ('I’ve Been There', False),
 'ive-got-my-love-to-keep-me-warm': ('I’ve Got My Love to Keep Me Warm', True),
 'j-w-dick-1897-rag': ('1897 Rag (J. W. Dick)', True),
 'just-in-time': ('Just in Time', False),
 'kak-molody-my-byli': ('Как молоды мы были', False),
 'long-ago-and-far-away': ('Long Ago (and Far Away)', False),
 'love-comes-to-everyone': ('Love Comes to Everyone', False),
 'maria': ('Maria', False),
 'mne-tebya-uzhe-ne-nado': ('Мне тебя уже не надо', True),
 'monteverdi-lamento-della-ninfa': ('Monteverdi – Lamento della Ninfa', True),
 'moonglow': ('Moonglow', False),
 'my-funny-valentine': ('My Funny Valentine', False),
 'my-love': ('My Love', False),
 'night-and-day': ('Night and Day', False),
 'nothings-gonna-change-my-love-for-you': ('Nothing’s Gonna Change My Love for You', False),
 'obeshchaniya-proshcheniya-i-proshchaniya': ('Обещания, прощения и прощания', False),
 'ochi-chyornye-gm': ('Очи чёрные (in G minor)', True),
 'our-love-is-here-to-stay': ('Our Love Is Here to Stay', False),
 'paul-dresser-1898-lullaby': ('1898 Lullaby (Paul Dresser)', True),
 'prihodite-v-moy-dom': ('Приходите в мой дом', True),
 'someday-my-prince-will-come': ('Someday My Prince Will Come', False),
 'someone-to-watch-over-me': ('Someone to Watch Over Me', True),
 'something-stupid': ('Something Stupid', False),
 'that-old-feeling': ('That Old Feeling', False),
 'the-nearness-of-you': ('The Nearness of You', False),
 'there-will-never-be-another-you': ('There Will Never Be Another You', False),
 'till-there-was-you': ('Till There Was You', False),
 'time-after-time': ('Time After Time', False),
 'ty-mama': ('Ты мама', False),
 'u-tvoego-okna': ('У твоего окна', True),
 'we-three': ('We Three (My Echo, My Shadow and Me)', False),
 'when-your-lover-has-gone': ('When Your Lover Has Gone', False),
 'ya-vas-lyubil-e': ('Я вас любил (in E)', True),
 'ya-vas-lyublyu': ('Я Вас люблю', False),
}
# Added 27 December 2026, with the singer over the piano. The words shown are the guitar page's one-word cues.
MORE.update({
 'send-her-to-me': ('Send Her to Me', True),
 'dicitencello-vuje': ('Dicitencello vuje', True),
 'kogda-vesna-pridyot': ('Когда весна придёт', True),
 'noch': ('Ночь', True),
 'stariy-klen': ('Старый клён', True),
 'ty-moy-bog': ('Ты мой бог', True),
 'ulybnis': ('Улыбнись', True),
 'youre-nobody-till-somebody-loves-you': ('You’re Nobody Till Somebody Loves You', True),
 'raindrops-keep-fallin-on-my-head': ('Raindrops Keep Fallin’ on My Head', True),
 'just-like-starting-over': ('(Just Like) Starting Over', True),
 'heart-and-soul': ('Heart and Soul', True),
 'break-it-to-me-gently': ('Break It to Me Gently', True),
 'tie-a-yellow-ribbon': ('Tie a Yellow Ribbon Round the Old Oak Tree', True),
 'easy-to-love': ('Easy to Love', True),
 'ya-vstretil-vas': ('Я встретил вас', True),
 'you-still-believe-in-me': ('You Still Believe in Me', True),
})
for _s, (_t, _f) in MORE.items(): SONGS.setdefault(_s, (_t, None, None, None, _f, ''))

# songs whose folder on the Fret Finder shelf has another name
FF_SLUG = {'glinka-ya-pomnyu': 'glinka-ya-pomnyu-chudnoe-mgnovenye'}

def norm(c):
    c = c.replace('♭', 'b').replace('♯', '#').replace('°', 'dim').replace('ø', 'm7b5').replace('Δ', 'maj7')
    return c.strip()

def kit_chart(s):
    D = json.loads(re.search(r'\nconst DATA = (.*?);?\n', s).group(1).rstrip(';'))
    song = D.get('song', {})
    T = max(D['tracks'], key=lambda t: len(t['bars']))      # the full version
    mel = {}
    cm = re.search(r'<script id="cp-data" type="application/json">(.*?)</script>', s, re.S)
    if cm:
        cp = json.loads(cm.group(1))
        for o in cp.get('opts', []):
            if o.get('mel'): mel.setdefault(str(o.get('bar')), o['mel'])
    fw = {}
    for part in D.get('form') or []:
        for fb in (part.get('bars') or []) if isinstance(part, dict) else []:
            if isinstance(fb, dict) and fb.get('w'): fw.setdefault(str(fb.get('n')), fb['w'])
    bars = []; last = None
    for b in T['bars']:
        chords = []; t = 0.0
        for it in b.get('items', []):
            k = it[0]; d = 0.0; name = None
            if k == 'C': name, d = it[1], float(it[3])
            elif k == 'K': name, d = it[1], float(sum(h[0] for h in it[3]))
            elif k == 'Y': name, d = it[1], float(sum(it[3]))
            elif k == 'T': name, d = it[1], float(it[3])
            elif k in ('R', 'P'): d = float(sum(it[2]))
            elif k == 'W': d = float(it[1])
            if d <= 0: continue
            if name:
                if chords and chords[-1]['c'] == norm(name): chords[-1]['beats'] += d
                else: chords.append(dict(c=norm(name), beats=d, at=t))
            else:
                if chords: chords[-1]['beats'] += d
                elif last: chords.append(dict(c=last, beats=d, at=t))
            t += d
        if chords: last = chords[-1]['c']
        bars.append(dict(label=str(b['label']), sec=b.get('sec', ''), start=b.get('start'), chords=chords, beats=t,
                         voc=b.get('voc', ''), mel=mel.get(str(b['label']), []), words=b.get('w') or fw.get(str(b['label']), '')))
    return dict(key=song.get('key'), tonic=song.get('tonic'), meter=song.get('meter', 4), bpm=song.get('bpm'), bars=bars)

def pt_chart(s):
    m = re.search(r'<script id="pt-data" type="application/json">(.*?)</script>', s, re.S)
    if m:
        P = json.loads(m.group(1)); src = P['bars']; bpm = P.get('bpm')
        get = lambda b: (str(b.get('n')), b.get('part', ''), b.get('start'))
    else:
        P = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', s, re.S).group(1))
        if 'bars' not in P:                     # a page laid out in sections, each with its bars
            src = [dict(b, sec=sec.get('name', '')) for sec in P['sections'] for b in sec['bars']]
            key = next((f[1] for f in P.get('facts', []) if f[0] == 'Key'), None)
            tm = next((re.search(r'=\s*(\d+)', f[1]) for f in P.get('facts', []) if f[0] == 'Tempo'), None)
            bpm = int(tm.group(1)) if tm else None
        else:
            src = P['bars']; bpm = P.get('bpm')
        get = lambda b: (str(b.get('n')), b.get('sec', ''), b.get('t'))
    bars = []; key = locals().get('key')
    for b in src:
        n, sec, st = get(b); t = 0.0; ch = []
        words = ' '.join(w for sg in b['segs'] for w in (sg.get('w') or []))
        for sg in b['segs']:
            ch.append(dict(c=norm(sg['c']), beats=float(sg['beats']), at=t)); t += float(sg['beats'])
        bars.append(dict(label=n, sec=sec, start=st, chords=ch, beats=t, voc='', mel=[], words=words))
    return dict(key=key.replace('♭', 'b').replace('♯', '#') if key else None, tonic=None, meter=None, bpm=bpm, bars=bars)

# Where the sources are now: the guitar pages on the Fret Finder shelf, and the singer's mixes kept in this
# session's working folder. Songs whose mix isn't here keep the singer's track they have on the shelf.
HERE_SP = '/tmp/claude-0/-home-claude/21160a08-ee74-5451-b6ed-a7c2a2d99676/scratchpad'
KF = '/home/claude/key-finder/songs'
VOICES = {
 'ive-got-a-crush-on-you': (HERE_SP + '/imp/crush/crush-all.mp3', FF + '/ive-got-a-crush-on-you/crush-tpt.mp3'),
 'seria-fantastico': (HERE_SP + '/imp/seria/serrat-voice.mp3', FF + '/seria-fantastico/serrat-guitar.mp3'),
 'ya-vas-lyubil': (HERE_SP + '/imp/yvl/yvl-voice.mp3', FF + '/ya-vas-lyubil/yvl-guitar.mp3'),
 'glinka-ya-pomnyu': (HERE_SP + '/imp/yapomnyu/irm-voice.mp3', FF + '/glinka-ya-pomnyu/irm-guitar.mp3'),
 'ochi-chyornye': (HERE_SP + '/imp/ochi/oci-voice.mp3', HERE_SP + '/imp/ochi/oci-guitar.mp3'),
 'are-you-lonesome-tonight': (HERE_SP + '/imp/lonesome/are-you-lonesome-tonight-full.mp3', None),
 'i-get-along-without-you-very-well': ('/home/claude/igaw2/out/igaw-voice.mp3', FF + '/i-get-along-without-you-very-well/igaw-guitar.mp3'),
 'the-very-thought-of-you': ('/home/claude/tvt/out/tvt-voice.mp3', FF + '/the-very-thought-of-you/tvt-guitar.mp3'),
 'propuesta': ('/home/claude/prop/out/propuesta-voice.mp3', FF + '/propuesta/propuesta-guitar.mp3'),
 'llegar-a-viejo': ('/home/claude/llegar/out/llegar-voice.mp3', FF + '/llegar-a-viejo/llegar-guitar.mp3'),
}

def kf_chart(s, slug):
    D = json.loads(re.search(r'<script id="kf-data" type="application/json">(.*?)</script>', s, re.S).group(1))
    bars = []
    for b in D['bars']:
        ch = [dict(c=norm(sg['c']), beats=float(sg['beats']), at=float(sg['at'])) for sg in b['segs']]
        bars.append(dict(label=b['n'], sec=b['sec'], start=b['start'], end=b['end'], chords=ch,
                         beats=sum(x['beats'] for x in ch), voc=b.get('voc', ''), mel=[], words=b.get('words', '')))
    meta = json.load(open(os.path.join(KF, slug, 'song.json'), encoding='utf-8'))
    k = (meta.get('key') or '').replace('♭', 'b').replace('♯', '#')
    bpm = re.search(r'about (\d+) a minute', s)
    lens = [int(round(b['beats'])) for b in bars if b['beats']]
    meter = 3 if lens and sum(1 for x in lens if x == 3) * 2 > len(lens) else 4
    return dict(key=k or None, tonic=None, meter=meter, bpm=int(bpm.group(1)) if bpm else None, bars=bars)

def chart(slug, from_page=False):
    """from_page: the chart of the piano page already on the shelf (for a correction to a few bars), not the guitar page's."""
    title, page, vmix, gtr, free, src = SONGS[slug]
    ff = os.path.join(FF, FF_SLUG.get(slug, slug), 'index.html')
    if from_page: path = None
    elif os.path.exists(ff): path = ff
    elif slug == 'are-you-lonesome-tonight': path = os.path.join(SP, 'imp/lonesome/index.html')
    else: path = None
    C = None
    if path:
        s = open(path, encoding='utf-8').read()
        try: C = kit_chart(s) if '\nconst DATA = ' in s else pt_chart(s)
        except Exception: C = None
    if C is None:
        s = open(os.path.join(KF, slug, 'index.html'), encoding='utf-8').read()
        C = kf_chart(s, slug)
    v = VOICES.get(slug)
    if v and not os.path.exists(v[0]): v = None
    old = [f for f in os.listdir(os.path.join(KF, slug)) if f.endswith('.mp3.locked')] if os.path.isdir(os.path.join(KF, slug)) else []
    C.update(slug=slug, title=title, words_free=free, source=src,
             voice=v[0] if v else None, guitar=v[1] if v else None, keep_locked=(old[0] if (old and not v) else None))
    # words that are free and already on the piano page stay when the guitar page no longer prints them
    kfp = os.path.join(KF, slug, 'index.html')
    if free and path and not any(b.get('words') for b in C['bars']) and os.path.exists(kfp):
        try:
            K = kf_chart(open(kfp, encoding='utf-8').read(), slug)
            if len(K['bars']) == len(C['bars']) and [b['label'] for b in K['bars']] == [str(b['label']) for b in C['bars']]:
                for b, k in zip(C['bars'], K['bars']): b['words'] = k.get('words', '')
        except Exception: pass
    if not C['key']:
        hd = re.search(r'([A-G][♭♯b#]?) (major|minor)', s)
        if hd: C['key'] = hd.group(1).replace('♭', 'b').replace('♯', '#') + ' ' + hd.group(2)
    for i, b in enumerate(C['bars']):
        if b.get('end') is not None: continue
        nx = next((x['start'] for x in C['bars'][i + 1:] if x.get('start') is not None), None)
        if b.get('start') is not None and nx is not None and nx > b['start']: b['end'] = nx
    for i, b in enumerate(C['bars']):
        if 'end' not in b and b.get('start') is not None:
            spb = 60.0 / (C['bpm'] or 80)
            b['end'] = b['start'] + max(b['beats'], 1) * spb
    return C

if __name__ == '__main__':
    os.makedirs('charts', exist_ok=True)
    for slug in (sys.argv[1:] or SONGS):
        try:
            C = chart(slug)
        except Exception as e:
            print('FAIL', slug, repr(e)); continue
        json.dump(C, open(f'charts/{slug}.json', 'w'), ensure_ascii=False, indent=0)
        nb = len(C['bars']); nc = sum(len(b['chords']) for b in C['bars'])
        missing = sum(1 for b in C['bars'] if b.get('start') is None)
        names = sorted({c['c'] for b in C['bars'] for c in b['chords']})
        print(f"{slug:34} key={C['key']!s:10} bpm={C['bpm']!s:5} meter={C['meter']} bars={nb} chords={nc} no-start={missing} mel={sum(1 for b in C['bars'] if b['mel'])} words={sum(1 for b in C['bars'] if b['words'])}")
