"""Old standards for the piano, from lead sheets (published in 1930 or before, so tune and words are free).

There is no guitar page and no record behind these: the tune and the words come from the lead sheet, bar by bar,
and the chords are the song's own, read against the lead sheet's and written here by hand, plainly and few.
Each song: title, authors, year, src (the lead sheet in SRC), key it is set in here, home (the sheet's key, for the
chords below), shift (semitones from the sheet to where he sings), meter, bpm, swing, and the form:
  (part, sheet bars, verse of words, chords)
Sheet bars: '0-7,9' in order; 'x' an empty bar; '33+15@1' bar 33 with the pick-up of bar 15 from beat 1.
Chords are in the sheet's key, one or two to a bar, bars parted by |."""
import re, os
import leadsheet
SRC = '/home/claude/kfs_src'
SONGS = {}

def song(slug, title, by, year, src, home, key, shift, bpm, form, meter=4, swing=False, **k):
    SONGS[slug] = dict(title=title, by=by, year=year, src=src, home=home, key=key, shift=shift, bpm=bpm, form=form, meter=meter, swing=swing, **k)

song('stardust', 'Stardust', 'Hoagy Carmichael and Mitchell Parish', 1929, 'stardust__0', 'C', 'Bb', -14, 66, [
 ('Intro', 'x,x', 1, 'F6 Fm6|C6 G7'),
 ('Verse', '0-7', 1, 'C6|F7|E7|A7|Dm7|C6|B7|Em7 G7'),
 ('Verse, second half', '0-5,8,9', 2, 'C6|F7|E7|A7|Dm7|C6|G7|C6'),
 ('Chorus', '10-25', 1, 'F6|F6|Fm6|Fm6|C6|Em7 A7|Dm7 A7|Dm7 Fm6|G7|G7|C6|Am7|D7|D7|G7|G7'),
 ('Chorus, second half', '26-39,42,43', 1, 'F6|F6|Fm6|Fm6|C6|Em7 A7|Dm7 A7|Dm7 Fm6|Fm6|Fm6|C6|E7|F6|G7|C6|C6'),
 ('Ending', 'x,x', 1, 'Fm6|C6')], words2={8: 1, 9: 1})

BA = 'Ebm7 Bb7|Ebm7 Ab7|Db6|Fm7 Edim7|Ebm7|F7|Bbm7 Ab7|'
song('body-and-soul', 'Body and Soul', 'Johnny Green, Edward Heyman, Robert Sour and Frank Eyton', 1930, 'body-and-soul__1', 'Db', 'C', -13, 66, [
 ('Intro', 'x,x', 1, 'Bbm7 Ab7|Db6 Bb7'),
 ('A', '0-7', 1, BA + 'Db6'), ('A again', '8-15', 1, BA + 'Db6 A7'),
 ('Bridge', '16-23', 1, 'D6 Em7|F#m7|F#m7 A7|D6|Dm7 G7|Em7|Dm7 G7|C7 Bb7'),
 ('Last A', '24-31', 1, BA + 'Db6'), ('Ending', 'x,x', 1, 'Bbm7 Ab7|Db6')],
 notes={(6, 6): 75, (14, 6): 75, (30, 6): 75})

song('the-man-i-love', 'The Man I Love', 'George and Ira Gershwin', 1924, 'the-man-i-love__0', 'Eb', 'C', -15, 69, [
 ('Intro', 'x,x', 1, 'Fm7b5 Bb7|Eb Bb7'),
 ('A', '0-7', 1, 'Eb|Ebm7|Gm7b5|C7|Fm7b5|Bb7|Eb|Cm7'),
 ('A again', '0-4,8-10', 2, 'Eb|Ebm7|Gm7b5|C7|Fm7b5|Bb7|Eb Ab6|Eb G7'),
 ('Bridge', '11-18', 1, 'Cm7|Am7b5 G7|Cm7|G7|Cm7|Am7b5 G7|Cm7 C7|Fm7 Bb7'),
 ('Last A', '19-26', 1, 'Eb|Ebm7|Gm7b5|C7|Fm7b5|Bb7|Eb Ab6|Eb'),
 ('Ending', 'x,x', 1, 'Fm7b5|Eb')], words2={8: 1, 9: 1, 10: 1})

song('embraceable-you', 'Embraceable You', 'George and Ira Gershwin', 1930, 'embraceable-you__0', 'G', 'F', -14, 76, [
 ('Intro', 'x,x', 1, 'G6 Em7|Am7 D7'),
 ('First half', '0-15', 1, 'G6|C#dim7|D7|D7|Am7|D7|G6|B7|Em7|C#m7b5|Bm7|E7|Bm7|A7|D7|D7'),
 ('Second half', '16-29,32,33', 1, 'G6|C#dim7|D7|D7|Am7|D7|G7|G7|C6|B7|Em7|C#m7b5|G6|Am7 D7|G6|G6'),
 ('Ending', 'x,x', 1, 'Am7 D7|G6')])

W = 'C6|Fm6|C6|Fm6|C6|G7|C6|'
song('whatll-i-do', 'What’ll I Do', 'Irving Berlin', 1923, 'whatll-i-do__1', 'C', 'Bb', -14, 84, [
 ('Intro', 'x,x,x,16', 1, 'C6|Fm6|C6|G7'),
 ('A', '17-24', 1, W + 'G7'), ('A again', '17-22,25,26', 2, W + 'C7'),
 ('Bridge', '27-34', 1, 'F6|Dm7|F6|Fm6|Em7|A7|D7|G7'), ('Last A', '35-41,42+26@2', 1, W + 'C7'),
 ('Bridge again', '27-34', 1, 'F6|Dm7|F6|Fm6|Em7|A7|D7|G7'), ('Last A again', '35-42', 1, W + 'C6'),
 ('Ending', 'x,x', 1, 'Fm6|C6')], meter=3, words2={25: 1, 26: 1})

AL = 'F6|F6|F6|F6|D7|D7|Gm7|Gm7|Bb6|Bbm6|F6|G7|Gm7|C7|F6|F6'
song('always', 'Always', 'Irving Berlin', 1925, 'always__1', 'F', 'Eb', -14, 100, [
 ('Intro', 'x,x,x,x', 1, 'Bb6|Bbm6|F6|C7'),
 ('First half', '0-15', 1, 'F6|F6|F6|F6|C7|C7|F6|F6|F6|F6|A6|A6|E7|E7|A6|C7'),
 ('Second half', '16-29,32,33', 1, AL), ('Second half again', '16-29,32,33', 1, AL),
 ('Ending', 'x,x', 1, 'Bbm6|F6')], meter=3)

BS = 'Dm|A7|F6|Bm7b5|F6|Gm7 C7|F6|'
BSB = 'F6|Bbm6 F6|Bbm6 F6|C7 F6|F6|Bbm6 F6|Bbm6 F6|C7 F6'
song('blue-skies', 'Blue Skies', 'Irving Berlin', 1926, 'blue-skies__3', 'F', 'F', -12, 116, [
 ('Intro', 'x,x,x,x', 1, 'Dm|A7|Gm7 C7|F6 A7'),
 ('A', '0-7', 1, BS + 'A7'), ('A again', '8-15', 1, BS + 'F6'), ('Bridge', '16-23', 1, BSB), ('Last A', '24-31', 1, BS + 'F6'),
 ('Bridge again', '16-23', 1, BSB), ('Last A again', '24-31', 1, BS + 'F6'),
 ('Ending', 'x,x', 1, 'Bbm6|F6')], swing=True)

HL = 'Am7|Abdim7|G7|Cmaj7 F7|G6|Am7 Abdim7|Am7 D7|'
song('how-long-has-this-been-going-on', 'How Long Has This Been Going On', 'George and Ira Gershwin', 1927, 'how-long-has-this-been-going-on__0', 'G', 'F', -14, 66, [
 ('Intro', 'x,x', 1, 'Cmaj7 F7|G6 E7'),
 ('A', '0-7', 1, HL + 'G6 E7'), ('A again', '0-5,8,9', 2, HL + 'G6 G7'),
 ('Bridge', '10-17', 1, 'Cmaj7 F7|Cmaj7 F7|Cmaj7 F7|Cmaj7 F#7|Bm7 F#7|Bm7 F#7|Bm7 F#7|Bm7 E7'),
 ('Last A', '18-25', 1, HL + 'G6'), ('Ending', 'x,x', 1, 'Cmaj7 F7|G6')], words2={8: 1, 9: 1})

song('more-than-you-know', 'More Than You Know', 'Vincent Youmans, Billy Rose and Edward Eliscu', 1929, 'more-than-you-know__0', 'Eb', 'Bb', -17, 69, [
 ('Intro', 'x,x+0@2', 1, 'Eb6 C7|Fm7 Bb7'),
 ('A', '1-8', 1, 'Eb6 Bb7|Bbm7 Eb7|Ab6 C7|Fm7|F7|Fm7 Bb7|Gm7 C7|Fm7 Bb7'),
 ('A again', '9-16', 1, 'Eb6 Bb7|Bbm7 Eb7|Ab6 C7|Fm7|Gm7 C7|F7 Bb7|Eb6|Am7b5 D7'),
 ('Bridge', '17-24', 1, 'Gm7|Am7b5|Gm7|F7|Bb6|C7 F7|Bb7|Bb7'),
 ('Last A', '25-30,33,34', 1, 'Eb6 Bb7|Bbm7 Eb7|Ab6 C7|Fm7|Gm7 C7|F7 Bb7|Eb6|Eb6'),
 ('Ending', 'x,x', 1, 'Fm7 Bb7|Eb6')])

WA = 'Gm7b5|C7|Fm6|Fm6|G7#5|G7#5|C6|C6'; WB = 'Cm7|F7|Bb6|Bb6|Ab7|Ab7|G7#5|Gm7b5'
song('what-is-this-thing-called-love', 'What Is This Thing Called Love', 'Cole Porter', 1929, 'what-is-this-thing-called-love__0', 'C', 'Bb', -14, 120, [
 ('Intro', 'x,x,x,x+16@0', 1, 'Fm6|G7#5|C6|C6'),
 ('A', '17-24', 1, WA), ('A again', '25-32', 1, WA), ('Bridge', '33-40', 1, WB), ('Last A', '41-47,48+32@1', 1, WA),
 ('Bridge again', '33-40', 1, WB), ('Last A again', '41-48', 1, WA), ('Ending', 'x,x', 1, 'Fm6|C6')], swing=True)

YB = 'Eb6|F#dim7|Bb7|C7|B6|Bb6|Ab6 Abm6|Gm7 Bb7'; YA = 'Eb6|D7|Eb6|C7|F7|Fm7 Bb7|Eb6|Eb6'
song('you-do-something-to-me', 'You Do Something to Me', 'Cole Porter', 1929, 'you-do-something-to-me__0', 'Eb', 'D', -13, 126, [
 ('Intro', 'x,x,x,x', 1, 'Eb6|C7|F7|Fm7 Bb7'),
 ('A', '0-15', 1, 'Eb6|D7|Eb6|Eb6|Eb6|Eb6|Fm7|Bb7|Fm7|C7|Fm7|C7|F7|F7|Fm7|Bb7'),
 ('Bridge', '16-23', 1, YB), ('Last A', '24-29,31,32', 1, YA), ('Bridge again', '16-23', 1, YB), ('Last A again', '24-29,31,32', 1, YA),
 ('Ending', 'x,x', 1, 'Abm6|Eb6')], swing=True)

song('with-a-song-in-my-heart', 'With a Song in My Heart', 'Richard Rodgers and Lorenz Hart', 1929, 'with-a-song-in-my-heart__0', 'C', 'C', -12, 80, [
 ('Intro', 'x,x', 1, 'C6 Am7|Dm7 G7'),
 ('First half', '0-15', 1, 'C6|G7|C6|G7|C6|E7|Am7|E7|Am7|Am7|Dm7|Am7|B7|B7|E7 A7|Dm7 G7'),
 ('Second half', '16-29,32,33', 1, 'C6|G7|C6|G7|C6|E7|Am7|E7|Am7|D7|C6|D7|C6|Dm7 G7|C6|C6'),
 ('Ending', 'x,x', 1, 'Fm6|C6')])

MH = 'F6 Abdim7|Gm7 C7|F6|Gm7 C7|F6|Gm7 C7|'; MB = 'Fm7|Bb7|C7|C7|Fm7 G7|G7|C7|Gm7 C7'; MZ = 'F6 Abdim7|Gm7 C7|F6|Bb6|Gm7|F6 C7|F6|F6'
song('my-heart-stood-still', 'My Heart Stood Still', 'Richard Rodgers and Lorenz Hart', 1927, 'my-heart-stood-still__0', 'F', 'Eb', -14, 126, [
 ('Intro', 'x,x,x,x', 1, 'F6 Abdim7|Gm7 C7|F6 D7|Gm7 C7'),
 ('A', '0-7', 1, MH + 'Am7 D7|Gm7 C7'), ('A again', '8-15', 1, MH + 'F6|F6'), ('Bridge', '16-23', 1, MB), ('Last A', '24-29,32,33+15@1', 1, MZ),
 ('Bridge again', '16-23', 1, MB), ('Last A again', '24-29,32,33', 1, MZ), ('Ending', 'x,x', 1, 'Bbm6|F6')], swing=True)

RA = 'F6|Gm7 C7|F6|G7 C7|F7|Bb6|F6 C7|F6'; RB = 'Gm7|C7|F6|Am7 D7|Gm7 C7|Gm7 C7|G7|C7'
song('the-blue-room', 'The Blue Room', 'Richard Rodgers and Lorenz Hart', 1926, 'the-blue-room__0', 'F', 'Eb', -14, 126, [
 ('Intro', 'x,x,x,x', 1, 'F6|Gm7 C7|F6|Gm7 C7'),
 ('A', '0-7', 1, 'F6|Gm7 C7|F6|Gm7 C7|F7|Bb6|G7|C7'), ('A again', '8-15', 1, RA), ('Bridge', '16-23', 1, RB), ('Last A', '24-31', 1, RA),
 ('Bridge again', '16-23', 1, RB), ('Last A again', '24-31', 1, RA), ('Ending', 'x,x', 1, 'Bbm6|F6')], swing=True)

M1 = 'F6 Abdim7|Gm7 C7|F6|Am7 Abdim7|C7|C7|F6|Gm7 C7|F6 Abdim7|Gm7 C7|F6|Dm7|G7|G7|C7|C7'
M2 = 'F6 D7|Gm7 C7|F6|Am7 Abdim7|C7|C7|D7|D7|Gm7|Eb7|F6|G7|F6 Abdim7|Gm7 C7|F6|'
song('manhattan', 'Manhattan', 'Richard Rodgers and Lorenz Hart', 1925, 'manhattan__0', 'F', 'Eb', -14, 116, [
 ('Intro', 'x,x,x,x', 1, 'F6 Abdim7|Gm7 C7|F6 D7|Gm7 C7'),
 ('First chorus', '0-15', 1, M1), ('First chorus, second half', '16-31', 1, M2 + 'Gm7 C7'),
 ('Second chorus', '0-15', 2, M1), ('Second chorus, second half', '16-29,32,33', 2, M2 + 'F6'),
 ('Ending', 'x,x', 1, 'Gm7 C7|F6')], swing=True)

T = 'Gm7 C7|Gm7 C7|F6|F6|Gm7 C7|Gm7 C7|'; TC = 'Gm7 D7|Gm7 D7|Gm7|C7|Gm7 C7|Gm7 C7|F6|F6'
song('tea-for-two', 'Tea for Two', 'Vincent Youmans and Irving Caesar', 1924, 'tea-for-two__0', 'F', 'Eb', -14, 120, [
 ('Intro', 'x,x,x,x', 1, 'Gm7 C7|Gm7 C7|F6|F6'),
 ('A', '0-7', 1, T + 'F6|F6'), ('B, in G', '8-15', 1, 'Bm7 E7|Bm7 E7|A6|A6|Bm7 E7|Bm7 E7|A6|C7'),
 ('Last A', '16-23', 1, T + 'Am7b5|D7'), ('Close', '24-31', 1, TC),
 ('Last A again', '16-23', 1, T + 'Am7b5|D7'), ('Close again', '24-31', 1, TC), ('Ending', 'x,x', 1, 'Bbm6|F6')], swing=True)

SB = 'G6|D7|G6|D7|G7|C7|F7|Bb7'; SA = 'Eb6|Eb6|Cm7|F7|Fm7|Bb7|Eb6|Eb6'
song('s-wonderful', '’S Wonderful', 'George and Ira Gershwin', 1927, 's-wonderful__0', 'Eb', 'C', -15, 126, [
 ('Intro', 'x,x,x,x', 1, 'Eb6|Cm7|Fm7|Bb7'),
 ('A', '0-7', 1, 'Eb6|Eb6|Edim7|Edim7|Fm7|Bb7|Eb6|Bb7'), ('A again', '8-15', 1, 'Eb6|Eb6|Edim7|Edim7|Fm7|Bb7|Eb6|Eb6 D7'),
 ('Bridge', '16-23', 1, SB), ('Last A', '24-30,31+15@2', 1, SA), ('Bridge again', '16-23', 1, SB), ('Last A again', '24-31', 1, SA),
 ('Ending', 'x,x', 1, 'Fm7 Bb7|Eb6')], swing=True)

ME = 'F6|Gm7 C7|Am7|Bb6 Eb7|Am7 D7|Gm7 C7|F6'
song('mean-to-me', 'Mean to Me', 'Roy Turk and Fred E. Ahlert', 1929, 'mean-to-me__0', 'F', 'Eb', -14, 88, [
 ('Intro', 'x,0', 1, 'Am7 D7|Gm7 C7'),
 ('A', '1-8', 1, ME + '|G7 C7'), ('A again', '9-15', 1, ME),
 ('Bridge', '16-24', 1, 'Cm7 F7|Bb6 Gm7|Cm7 F7|Bb6|Eb7 D7|Gm7|Eb7 D7|G7|Gm7 C7'),
 ('Last A', '25-30,33,34', 1, 'F6|Gm7 C7|Am7|Bb6 Eb7|Am7|Gm7 C7|F6|F6'), ('Ending', 'x,x', 1, 'Gm7 C7|F6')], swing=True)

AM = 'Eb6 Edim7|Fm7 F#dim7|Eb6|Ab6 Abm6|Eb6 C7|Fm7 Bb7|'; AB = 'Cm7|Ab7|F7|C7|Fm7|F7|Bb7|Bb7'
song('aint-misbehavin', 'Ain’t Misbehavin’', 'Fats Waller, Harry Brooks and Andy Razaf', 1929, 'aint-misbehavin__0', 'Eb', 'C', -15, 96, [
 ('Intro', 'x,x,x,x', 1, 'Eb6 Edim7|Fm7 F#dim7|Eb6|Fm7 Bb7'),
 ('A', '0-7', 1, AM + 'G7 C7|F7 Bb7'), ('A again', '8-15', 1, AM + 'Eb6|Eb6 G7'), ('Bridge', '16-23', 1, AB), ('Last A', '24-31', 1, AM + 'Eb6|Eb6'),
 ('Ending', 'x,x', 1, 'Abm6|Eb6')], swing=True)

HR = 'Gm7 C7|Gm7 C7|Gm7 C7|Gm7 C7|F6|C7|F6|'; HB = 'F7|F7|Bb6|Bb6|G7|G7|C7|C7'
song('honeysuckle-rose', 'Honeysuckle Rose', 'Fats Waller and Andy Razaf', 1929, 'honeysuckle-rose__2', 'F', 'Eb', -14, 126, [
 ('Intro', 'x,x,x,x', 1, 'Gm7 C7|Gm7 C7|F6|D7'),
 ('A', '0-7', 1, HR + 'D7'), ('A again', '8-15', 1, HR + 'F6'), ('Bridge', '16-23', 1, HB), ('Last A', '24-31', 1, HR + 'F6'),
 ('Bridge again', '16-23', 1, HB), ('Last A again', '24-31', 1, HR + 'F6'), ('Ending', 'x,x', 1, 'Bbm6|F6')], swing=True)

GA = 'F6|A7|Dm7|Gm7 Bbm6|F6 D7|Gm7 C7|'
song('georgia-on-my-mind', 'Georgia on My Mind', 'Hoagy Carmichael and Stuart Gorrell', 1930, 'georgia-on-my-mind__1', 'F', 'Eb', -14, 66, [
 ('Intro', 'x,x', 1, 'F6 D7|Gm7 C7'),
 ('A', '20-26,x', 1, GA + 'F6 D7|Gm7 C7'), ('A again', '28-35', 1, GA + 'F6|A7'),
 ('Bridge', '36-43', 1, 'Dm7 Gm6|Dm7|Dm7 Gm6|Dm7 G7|Dm7 Gm6|Dm7 E7|Am7 D7|Gm7 C7'), ('Last A', '44-49,52,53', 1, GA + 'F6|F6'),
 ('Ending', 'x,x', 1, 'Bbm6|F6')])

MY = 'Eb6 C7|Fm7 D7|Eb6|F7|Cm7|Gm7 C7|F7 Bb7|'
song('memories-of-you', 'Memories of You', 'Eubie Blake and Andy Razaf', 1930, 'memories-of-you__0', 'Eb', 'Db', -14, 84, [
 ('Intro', 'x,x', 1, 'Eb6 C7|F7 Bb7'),
 ('A', '0-7', 1, MY + 'Eb6 Bb7'), ('A again', '8-15', 1, MY + 'Eb6 G7'), ('Bridge', '16-23', 1, 'Cm7|Fm7|Cm7|F7|Cm7|F7|Bb7|Bb7'),
 ('Last A', '24-30,32', 1, MY + 'Eb6'), ('Ending', 'x,x', 1, 'Abm6|Eb6')])

SU = 'C6|E7|F6|E7|Am7|D7|Dm7 G7|'; SUB = 'Gm7|C7|F6|F6|Am7|D7|Dm7|G7'
song('on-the-sunny-side-of-the-street', 'On the Sunny Side of the Street', 'Jimmy McHugh and Dorothy Fields', 1930, 'on-the-sunny-side-of-the-street__1', 'C', 'Bb', -14, 112, [
 ('Intro', 'x,x,x,x+0@3', 1, 'C6|E7|Dm7 G7|C6 G7'),
 ('A', '1-8', 1, SU + 'C6 G7'), ('A again', '9-16', 1, SU + 'C6'), ('Bridge', '17-24', 1, SUB), ('Last A', '25-31,32+16@1', 1, SU + 'C6'),
 ('Bridge again', '17-24', 1, SUB), ('Last A again', '25-32', 1, SU + 'C6'), ('Ending', 'x,x', 1, 'Dm7 G7|C6')], swing=True)

EX = 'C6|C6|D7|D7|G7|Dm7 G7|C6|'; EB = 'F6|F6|C6|C6|Dm7|Fm6|Em7|Dm7 G7'
song('exactly-like-you', 'Exactly Like You', 'Jimmy McHugh and Dorothy Fields', 1930, 'exactly-like-you__0', 'C', 'Ab', -16, 116, [
 ('Intro', 'x,x,x,x', 1, 'C6|D7|Dm7 G7|C6 G7'),
 ('A', '0-7', 1, EX + 'G7'), ('A again', '8-15', 1, EX + 'C7'), ('Bridge', '16-23', 1, EB), ('Last A', '24-30,31+15@1', 1, EX + 'C7'),
 ('Bridge again', '16-23', 1, EB), ('Last A again', '24-31', 1, EX + 'C6'), ('Ending', 'x,x', 1, 'Fm6|C6')], swing=True)

IC = 'G6|G6 Bbdim7|Am7|D7|G7|G7|Cmaj7|Cmaj7|Cmaj7|Bbdim7|G6|E7|Am7|A7 D7|G6|G6'
song('i-cant-give-you-anything-but-love', 'I Can’t Give You Anything but Love', 'Jimmy McHugh and Dorothy Fields', 1928, 'i-cant-give-you-anything-but-love__0', 'G', 'F', -14, 112, [
 ('Intro', 'x,x,x,x', 1, 'G6|E7|Am7|D7'),
 ('First half', '0-15', 1, 'G6|G6 Bbdim7|Am7|D7|G6|Em7|Am7|D7|G7|G7|Cmaj7|Cmaj7|A7|A7|D7|D7'),
 ('Second half', '16-31', 1, IC), ('Second half again', '16-31', 1, IC), ('Ending', 'x,x', 1, 'Am7 D7|G6')], swing=True)

MW = 'F6 F#dim7|Gm7 C7|F7|Bb6 Eb7|F6|Db7 C7|F6|'
song('makin-whoopee', 'Makin’ Whoopee', 'Walter Donaldson and Gus Kahn', 1928, 'makin-whoopee__0', 'F', 'Eb', -14, 108, [
 ('Intro', 'x,x,x,x+0@2.5', 1, 'F6 F#dim7|Gm7 C7|F6|Gm7 C7'),
 ('A', '1-8', 1, MW + 'Gm7 C7'), ('A again', '1-6,9,10', 2, MW + 'F6'),
 ('Bridge', '11-18', 1, 'Am7b5 D7|Gm7|Bbm6|F6|Am7b5 D7|Gm7|Bbm6|F6 C7'), ('Last A', '19-26', 2, MW + 'F6'),
 ('Ending', 'x,x', 1, 'Gm7 C7|F6')], swing=True, words2={9: 1, 10: 1})

MM = 'Eb6|Db7 C7|Fm7|Fm7|Ab6|Eb6 C7|Fm7 Bb7|Eb6'
song('my-melancholy-baby', 'My Melancholy Baby', 'Ernie Burnett and George A. Norton', 1912, 'my-melancholy-baby__1', 'Eb', 'C', -15, 76, [
 ('Intro', 'x,x', 1, 'Eb6 C7|Fm7 Bb7'),
 ('First half', '16-23', 1, 'Eb6|Db7 C7|Fm7|Fm7|Bb7|Bb7|Eb6 F7|Bb7'), ('Second half', '24-30,32', 1, MM), ('Second half again', '24-30,32', 1, MM),
 ('Ending', 'x,x', 1, 'Abm6|Eb6')])

AY = 'Ebmaj7|Ebm6|Dm7|G7|C7|F7|Bb6|Bb7|Ebmaj7|Ebm6|Dm7|G7|Cm7 G7|Cm7 Ebm6|Bb6 D7|Gm7 A7|Bb6|F7|Bb6|'
song('after-youve-gone', 'After You’ve Gone', 'Turner Layton and Henry Creamer', 1918, 'after-youve-gone__0', 'Bb', 'G', -15, 92, [
 ('Intro', 'x,x', 1, 'Bb6 G7|Cm7 F7'),
 ('First chorus', '0-19', 1, AY + 'Bb7'), ('Second chorus', '0-18,20', 2, AY + 'Bb6'), ('Ending', 'x,x', 1, 'Ebm6|Bb6')], swing=True)

BB = 'F7|F7|Am7b5|D7|Gm7|Gm7|Bbm6|C7'; BZ = 'F6|C7 F6|Gm7 C7|D7|Gm7|C7|F6|F6'
song('bye-bye-blackbird', 'Bye Bye Blackbird', 'Ray Henderson and Mort Dixon', 1926, 'bye-bye-blackbird__0', 'F', 'F', -12, 112, [
 ('Intro', 'x,x,x,x', 1, 'F6|D7|Gm7|C7'),
 ('A', '0-7', 1, 'F6|C7 F6|Gm7 C7|F6|F6|Gm7|Gm7 C7|C7'), ('A again', '8-15', 1, 'Gm7|Gm7|C7|C7|Gm7|C|C7 F6|F6'), ('Bridge', '16-23', 1, BB), ('Last A', '24-31', 1, BZ),
 ('Bridge again', '16-23', 1, BB), ('Last A again', '24-31', 1, BZ), ('Ending', 'x,x', 1, 'Bbm6|F6')], swing=True)

BH = 'Eb6|Eb6|Eb6|C7|F7|Bb|Eb6|'; BHB = 'Ab6|C7|Fm7|Fm7|Bb7|Bb7|Eb6|Fm7 Bb7'
song('my-blue-heaven', 'My Blue Heaven', 'Walter Donaldson and George Whiting', 1927, 'my-blue-heaven__0', 'Eb', 'Eb', -12, 116, [
 ('Intro', 'x,x,x,x+0@1', 1, 'Eb6|C7|F7|Bb7'),
 ('A', '1-8', 1, BH + 'Fm7 Bb7'), ('A again', '9-16', 1, BH + 'Eb7'), ('Bridge', '17-24', 1, BHB), ('Last A', '25-31,x+16@1', 1, BH + 'Eb7'),
 ('Bridge again', '17-24', 1, BHB), ('Last A again', '25-31,x', 1, BH + 'Eb6'), ('Ending', 'x,x', 1, 'Fm7 Bb7|Eb6')], swing=True)

song('danny-boy', 'Danny Boy', 'Frederic Weatherly, to the Londonderry Air', 1913, 'danny-boy__0', 'F', 'C', -17, 66, [
 ('Intro', 'x,0', 1, 'F Dm7|Gm7 C7'),
 ('Verse', '1-8', 1, 'F|F7|Bb|Bb|F|Dm7|Gm7|C7'), ('Verse, second half', '9-16', 1, 'F|F7|Bb|Bb|F|C7|F|C7'),
 ('Chorus', '17-24', 1, 'F|Bb|F|C7|F|Dm7|G7|C7'), ('Chorus, second half', '25-32', 1, 'F|Bb|F|Bbm6|F|Gm7 C7|F|F'),
 ('Ending', 'x,x', 1, 'Bbm6|F')])

LB = 'Em7|Am7 Em7|B7|C7 B7|Em7|Am7 Em7|A7|D7'; LZ = 'G6|B7|Em7|E7|Am7|G6 D7|G6 Cm6|G6'
song('lover-come-back-to-me', 'Lover, Come Back to Me', 'Sigmund Romberg and Oscar Hammerstein II', 1928, 'lover-come-back-to-me__0', 'G', 'D', -17, 116, [
 ('Intro', 'x,x,x,x', 1, 'G6|Cm6|G6|D7'),
 ('A', '0-7', 1, 'G6|B7|Em7|A7 Cm6|G6|A7 D7|G6 Cm6|G6 D7'), ('A again', '8-15', 1, 'G6|B7|Em7|A7 Cm6|G6|A7 D7|G6 Cm6|G6 B7'),
 ('Bridge', '16-23', 1, LB), ('Last A', '24-30,32+15@2', 1, LZ), ('Bridge again', '16-23', 1, LB), ('Last A again', '24-30,32', 1, LZ),
 ('Ending', 'x,x', 1, 'Cm6|G6')], swing=True)

SO = 'Cm6|Dm7b5 G7|Cm6|Dm7b5 G7|Cm6|Dm7b5 G7|Cm6|'; SOB = 'Eb6|Eb6|C7|C7|Fm7|Fm7|Dm7b5|G7'
song('softly-as-in-a-morning-sunrise', 'Softly, as in a Morning Sunrise', 'Sigmund Romberg and Oscar Hammerstein II', 1928, 'softly-as-in-a-morning-sunrise__0', 'Cm', 'Am', -15, 116, [
 ('Intro', 'x,x,x,x', 1, 'Cm6|Dm7b5 G7|Cm6|G7'),
 ('A', '0-7', 1, SO + 'G7'), ('A again', '8-15', 1, SO + 'Bb7'), ('Bridge', '16-23', 1, SOB), ('Last A', '24-30,15', 1, SO + 'Bb7'),
 ('Bridge again', '16-23', 1, SOB), ('Last A again', '24-31', 1, SO + 'Cm6'), ('Ending', 'x,x', 1, 'Dm7b5 G7|Cm6')], swing=True)

WS = 'Eb6|Ab6|Eb6|Ab6|Eb6|Bb7|Eb6|'
song('without-a-song', 'Without a Song', 'Vincent Youmans, Billy Rose and Edward Eliscu', 1929, 'without-a-song__0', 'Eb', 'Db', -14, 72, [
 ('Intro', 'x,0', 1, 'Eb6 Ab6|Fm7 Bb7'),
 ('A', '1-8', 1, WS + 'Fm7 Bb7'), ('A again', '9-16', 1, WS + 'Eb7'), ('Bridge', '17-24', 1, 'Ab6|Eb7|Ab6 Eb6|Eb6|Gm7|F7|Bb7|Bb7'),
 ('Last A', '25-30,36,x', 1, WS + 'Eb6'), ('Ending', 'x,x', 1, 'Abm6|Eb6')], nowords={(12, 2.5), (13, 0)})   # a word of 1929 nobody sings now

CF = 'Gm7|C7|F6 Db7|F6 Db7|C7|Gm7 C7|F6|'; CB = 'Bb7|Bb7|F6|F6|Cm7|Eb7|D7|D7'
song('cant-we-be-friends', 'Can’t We Be Friends', 'Kay Swift and Paul James', 1929, 'cant-we-be-friends__0', 'F', 'Eb', -14, 100, [
 ('Intro', 'x,x,x,x', 1, 'F6|D7|Gm7|C7'),
 ('A', '0-7', 1, CF + 'D7'), ('A again', '8-15', 1, CF + 'F7'), ('Bridge', '16-23', 1, CB), ('Last A', '24-31', 1, CF + 'D7'),
 ('Second chorus, A', '0-7', 2, CF + 'D7'), ('Second chorus, A again', '8-15', 2, CF + 'F7'), ('Second chorus, bridge', '16-23', 2, CB),
 ('Second chorus, last A', '24-30,32', 2, CF + 'F6'), ('Ending', 'x,x', 1, 'Gm7 C7|F6')], swing=True)

SE = 'Eb6|Eb7|Ab6|Abm6|Cm7|F7|Bb7|Eb6'; SEB = 'Gm7|Em7b5|Am7b5|Am7b5|D7|D7|Gm7|Bb7'
song('the-song-is-ended', 'The Song Is Ended', 'Irving Berlin', 1927, 'the-song-is-ended__0', 'Eb', 'C', -15, 88, [
 ('Intro', 'x,x,x,0', 1, 'Ab6|Abm6|Eb6|Bb7'),
 ('A', '1-8', 1, SE), ('A again', '9-16', 1, SE), ('Bridge', '17-24', 1, SEB), ('Last A', '25-31,33', 1, SE),
 ('Bridge again', '17-24', 1, SEB), ('Last A again', '25-31,33', 1, SE), ('Ending', 'x,x', 1, 'Abm6|Eb6')], meter=3)

AAC = 'Cm7|F7|Bb6|Bb6|G7|G7|C7|C7'; AAD = 'F6|F7|Bb6|Bbm6|F6|C7|F6|F6'
song('all-alone', 'All Alone', 'Irving Berlin', 1924, 'all-alone__0', 'F', 'C', -17, 88, [
 ('Intro', 'x,x,x,x', 1, 'Bb6|Bbm6|F6|C7'),
 ('A', '0-7', 1, 'F6|F6|C7|C7|F6|C7|F6|F6'), ('B', '8-15', 1, 'Em7b5|A7|Dm7|G7|Am7|E7|Am7|C7'), ('C', '16-23', 1, AAC), ('Close', '24-29,32,33', 1, AAD),
 ('C again', '16-23', 1, AAC), ('Close again', '24-29,32,33', 1, AAD), ('Ending', 'x,x', 1, 'Bbm6|F6')], meter=3)

RE = 'Bb6|Cm6|Dm7|G7|Gm7|Bbm6|F6|'; REB = 'Bb6|F7|Bb6|Eb7|Am7|D7|Gm7|F7'
song('remember', 'Remember', 'Irving Berlin', 1925, 'remember__0', 'F', 'Eb', -14, 92, [
 ('Intro', 'x,x,x,0', 1, 'Gm7|C7|F6|F7'),
 ('A', '1-8', 1, RE + 'F7'), ('A again', '9-16', 1, RE + 'F7'), ('Bridge', '17-24', 1, REB), ('Last A', '25-30,33,34+16@2.5', 1, RE.replace('Bbm6', 'C7') + 'F7'),
 ('Bridge again', '17-24', 1, REB), ('Last A again', '25-30,33,34', 1, RE.replace('Bbm6', 'C7') + 'F6'), ('Ending', 'x,x', 1, 'Bbm6|F6')], meter=3)

AP = 'D7|D7|G6|G6|E7|E7|Am7|Am7|Am7|Cm6|G6 Em7|A7|Am7|D7|G6|G6'
song('april-showers', 'April Showers', 'Louis Silvers and B. G. De Sylva', 1921, 'april-showers__0', 'G', 'F', -14, 112, [
 ('Intro', 'x,x,x,15', 1, 'G6 Em7|Am7|D7|D7'),
 ('First half', '16-31', 1, 'D7|D7|G6|G6|D7|D7|G6|G6|E7|E7|Am7|Am7|A7|A7|D7|D7'), ('Second half', '32-45,48,49+31@1', 1, AP),
 ('Second half again', '32-45,48,49', 1, AP), ('Ending', 'x,x', 1, 'Cm6|G6')])

# ------------------------------------------------------------------ from the sheet to a chart

LINE = 'FCGDAEB'
def fifths(n): return LINE.index(n[0]) - 1 + 7 * (n.count('#') - n[1:].count('b'))
def name(f):
    a = (f + 1) // 7; return LINE[(f + 1) % 7] + ('#' * a if a > 0 else 'b' * -a)

def transpose(ch, home, key):
    """A chord moved from the sheet's key to ours, spelled near the key; a diminished chord takes the shelf's own name."""
    import json
    r, q = re.match(r'^([A-G][#b]?)(.*)$', ch).groups()
    k = fifths(key.rstrip('m')) - (3 if key.endswith('m') else 0)
    f = fifths(r) + fifths(key.rstrip('m')) - fifths(home.rstrip('m'))
    while f > k + 7: f -= 12
    while f < k - 6: f += 12
    while f > 6 + (1 if k > 1 else 0) : f -= 12
    while f < -6: f += 12
    if q[:1] == 'm' and q[:3] != 'maj' and f <= -4 and k >= -1: f += 12          # C#m7 rather than Dbm7 in a plain key
    n = name(f)
    if q == 'dim7':
        import global_shapes
        G = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shapes.json')))
        g = G.get(global_shapes.key_of(n + q))
        if g: return g['name']
    return n + q

def swing(p):
    """An easy swing: the second eighth of each beat comes a little late."""
    f = p - int(p); return int(p) + (f * 1.24 if f <= .5 else .62 + (f - .5) * .76)

def barlist(s):
    out = []
    for p in s.split(','):
        m = re.fullmatch(r'(\d+)-(\d+)', p)
        if m: out += [str(i) for i in range(int(m[1]), int(m[2]) + 1)]
        else: out.append(p)
    return out

# The sheets' slips of the pen: a syllable misspelt, a hyphen missing or one too many.
SPELL = {'stardust': {'ap': 'a'}, 'the-man-i-love': {"h'ell": "he'll", 'I"ll': "I'll"}, 'cant-we-be-friends': {'thoufht': 'thought'},
         'my-melancholy-baby': {'Ev': "Ev'"}, 'april-showers': {'nt': "n't"}, 'how-long-has-this-been-going-on': {'lom': 'lum'}, 'makin-whoopee': {'ner': 'nervous,', '(': ''},
         'tea-for-two': {'wont': "won't", 'cant': "can't"}, 'i-cant-give-you-anything-but-love': {'damned': 'darned'}}
JOIN = {('noth', 'ing'), ('smil', 'ing'), ('leav', 'ing'), ('a', 'dise'), ('la', 'tion'), ('a', 'tion'), ('o', 'dy'), ('or', 'ous'), ('hon', 'ey'), ('geor', 'gia'),
        ('oth', 'er'), ('mea', 'dow'), ('sha', 'dow'), ('whoop', 'ee'), ('fall', 'ing'), ('call', 'ing'), ('sit', 'ting'), ('sing', 'in')}
APART = {'stardust': {'day'}, 'the-man-i-love': {'surd'}}
def mend(slug, sung):
    for w in sung:
        w[0] = SPELL.get(slug, {}).get(w[0], w[0])
        w[0] = re.sub(r'^["\u2019\'][Ss](?=[A-Z])', "'S ", w[0]).strip('"')
        if w[0] in ('ing', '', 'nervous,') or w[0].lower() in APART.get(slug, ()): w[1] = False
    low = lambda x: re.sub(r"[^a-z]", '', x.lower())
    for a, b in zip(sung, sung[1:]):
        if (low(a[0]), low(b[0])) in JOIN: a[1] = True

def chart(slug):
    """The song as build.py wants it: bars with chords, times, where he sings and the words; and the tune in seconds."""
    S = SONGS[slug]; sheet = leadsheet.load(os.path.join(SRC, S['src'] + '.mxl')); M = S['meter']
    for (b, i), m in S.get('notes', {}).items(): sheet[b]['notes'][i]['m'] = m
    bars = []; tune = []; n = 0; t = 0.6; sung = []; late = []
    total = sum(len(barlist(f[1])) for f in S['form'])
    for sec, src, verse, chords in S['form']:
        bl = barlist(src); cl = chords.split('|')
        if len(bl) != len(cl): raise SystemExit(f'{slug} {sec}: {len(bl)} bars, {len(cl)} chords')
        for spec, ch in zip(bl, cl):
            n += 1
            left = total - n                                  # the last bars broaden
            spb = 60 / S['bpm'] * {0: 1.35, 1: 1.25, 2: 1.12}.get(left, 1.0)
            a, _, pick = spec.partition('+'); notes = []
            def take(i, lo=0):
                v = str(S.get('words2', {}).get(i, verse) if verse == 2 else verse)
                for x in sheet[i]['notes']:
                    if x['at'] < lo - 1e-6: continue
                    w = x['w'].get(v); w = list(w) if w else None
                    if any(i == b and x['at'] >= frm for b, frm in S.get('nowords', ())): w = None
                    if w: sung.append(w)
                    notes.append(dict(at=x['at'], d=x['d'], m=x['m'] + S['shift'], stop=x['stop'] and not lo, w=w))
            if a != 'x': take(int(a))
            if pick:
                i, _, frm = pick.partition('@'); i = int(i); frm = float(frm)
                if sheet[i]['len'] < M and i != 0:            # a pick-up printed as a bar of its own
                    k = len(notes); take(i)
                    for x in notes[k:]: x['at'] += M - sheet[i]['len']
                    frm = min(x['at'] for x in notes[k:])
                    for x in notes[:k]: x['d'] = min(x['d'], max(0.25, frm - x['at']))
                else:
                    for x in notes: x['d'] = min(x['d'], max(0.25, frm - x['at']))
                    notes = [x for x in notes if x['at'] < frm]; take(i, frm)
            notes.sort(key=lambda x: x['at'])
            cs = [transpose(c, S['home'], S['key']) for c in ch.split()]
            two = len(cs) == 2 and cs[0] != cs[1]
            cc = [dict(c=c, at=i * M / len(cs), beats=M / len(cs)) for i, c in enumerate(cs)] if two else [dict(c=cs[0], at=0, beats=M)]
            sw = lambda p: swing(p) if S['swing'] else p
            voc = ['·'] * (2 * M)
            for x in notes:
                for k in range(2 * M):
                    if min(x['at'] + x['d'], (k + 1) / 2) - max(x['at'], k / 2) >= .25 - 1e-6: voc[k] = '█'
                t0 = t + sw(x['at']) * spb; t1 = t + (sw(x['at'] + x['d']) if x['at'] + x['d'] < M else x['at'] + x['d']) * spb
                if x['stop'] and tune and tune[-1]['m'] == x['m'] and t0 - tune[-1]['off'] < .12: tune[-1]['off'] = t1
                elif not x['stop']: tune.append(dict(t=t0, off=t1, m=x['m'], bar=n))
            def words(lo, hi, notes=notes):
                s = ''
                for x in notes:
                    if lo - 1e-6 <= x['at'] < hi - 1e-6 and x['w']: s += x['w'][0] + ('-' if x['w'][1] else ' ')
                return re.sub(r'\s+', ' ', s).strip().replace("'", '’').replace('´', '’')
            bars.append(dict(label=str(n), sec=sec, start=t, end=t + M * spb, chords=cc, beats=M, voc='' if sec in ('Intro', 'Ending') and '█' not in voc else ''.join(voc),
                             mel=[], words='', syll=sum(1 for x in notes if x['w'])))
            late.append((bars[-1], words)); t += M * spb
    mend(slug, sung)
    for b, words in late:
        b['words'] = words(0, M)
        for c in b['chords']: c['w'] = words(c['at'], c['at'] + c['beats'])
    k = S['key']
    return dict(slug=slug, title=S['title'], key=(k.rstrip('m') + (' minor' if k.endswith('m') else ' major')), tonic=None, meter=M, bpm=S['bpm'],
                bars=bars, words_free=True, source='', voice=None, guitar=None, keep_locked=None, tune=tune, std=S)

class Tune:
    """What is sung, for the rub check, in the shape beginner.Sung has."""
    ok = True
    def __init__(self, tune): self.t = tune
    def notes(self, a, b):
        out = {}
        for x in self.t:
            o = min(b, x['off']) - max(a, x['t'])
            if o > 0.05: out[x['m']] = out.get(x['m'], 0) + o
        return out
