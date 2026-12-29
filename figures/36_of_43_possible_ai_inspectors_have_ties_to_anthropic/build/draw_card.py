"""Draws CARD.png and two previews: one law and four bills of 2026 on AI inspectors, and the ties of 43 possible inspectors to six AI companies."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5600, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, GRAY, BAND = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#1d4e6b', '#b9b4a8', '#f3e6dc'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None, an='s'):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 36, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+an)
        return d.textlength(s, font=font(size, w, serif))

    def slant(x, y, s, size, c=INK, w=600):
        f = font(size, w)
        wide, high = int(d.textlength(s, font=f))+6, int(size*1.35)
        g = Image.new('L', (wide, high), 0)
        ImageDraw.Draw(g).text((2, high//2), s, fill=255, font=f, anchor='lm')
        q = g.rotate(45, expand=True, resample=Image.BICUBIC)
        k = high/2*.7071
        im.paste(Image.new('RGB', q.size, c), (int(x-k), int(y-q.height+k)), q)
    B, G = table('one_law_and_four_bills'), table('the_43')
    six = ('Anthropic', 'Google', 'OpenAI', 'Meta', 'Nvidia', 'xAI')
    tied = {k: sum(r[k].isdigit() for r in G) for k in six}
    need((len(B), len(G), tuple(tied.values()), sum(r['how_many_of_the_six'] == '0' for r in G)) == (5, 43, (36, 36, 31, 31, 17, 12), 4), 'the counts')
    t(L, 190, '36 of 43 possible AI inspectors', 200, 600, serif=True, width=RR-L)
    t(L, 392, 'have ties to Anthropic.', 200, 600, RUST, serif=True, width=RR-L)
    t(L, 494, 'A new law in Illinois and four bills would send outside inspectors into the AI companies. All five want them to be independent.', 58, 450, SEC, width=RR-L)
    d.line((L, 548, RR, 548), fill=INK, width=4)

    def wrap(x, y, s, size, w, c, wide, step, serif=False):
        line = ''
        for z in s.split()+['']:
            if not z or d.textlength((line+' '+z).strip(), font=font(size, w, serif)) > wide:
                t(x, y, line.strip(), size, w, c, serif=serif)
                y, line = y+step, ''
            line += ' '+z
        return y
    say = {'2026-07-06': 'July 6', '2026-12-03': 'December 3', '2026-12-07': 'December 7', '2026-12-15': 'December 15', '2026-12-16': 'December 16'}
    does = ('From 2028 a big AI company has to hire an outside auditor every year.', 'A big AI company has to hire an outside examiner by January 1, 2028.', 'Every maker of frontier AI has to sign a contract with an approved inspector.', 'An accredited auditor checks the tests of the riskiest systems before they come out.', 'Charges on the companies pay for examiners, approved outside testers among them.')
    words = ('“shall not retain a third party if either the large frontier developer or the third party has a financial interest in the other”', '“free of any financial, operational, or management dependence”', '“financial independence from the frontier developer”', '“financial independence, conflict controls”', '“may not hold a financial interest in a covered developer”')
    for i, r in enumerate(B):
        x = L+i*690
        t(x, 636, say[r['day']], 56, 760, BLUE)
        t(x, 716, r['where'], 66, 760, INK)
        t(x, 780, r['bill'].split(',')[0]+(' · already law' if r['status'] == 'law' else ' · a bill'), 48, 640, RUST if r['status'] == 'law' else SEC)
        y = wrap(x, 862, does[i], 48, 560, INK, 610, 60)
        need(words[i].strip('“”') in r['its_words_on_independence'].replace('IVO’s ', ''), 'the words '+r['bill'])
        wrap(x, 1180, words[i], 48, 560, BLUE, 610, 58, True)
        if i:
            d.line((x-40, 590, x-40, 1480), fill=RULE, width=3)
    d.rounded_rectangle((L, 1530, RR, 1690), 24, fill=BAND)
    t(L+40, 1588, 'Anthropic: “In 2025 and 2026, we worked with lawmakers to strengthen and pass California’s SB 53, New York’s RAISE Act,', 56, 560, INK, serif=True, width=RR-L-80)
    t(L+40, 1658, 'and Illinois’s SB 315.”', 56, 700, RUST, serif=True)
    t(L+40+640, 1658, 'SB 315 is the Illinois law above, SB 53 a California law of 2025.', 50, 640, SEC)
    y = 1760
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, 'Who could inspect them? 43 groups, firms and offices, and their ties to six AI companies', 72, 760, INK, width=RR-L)
    top, rows_, step = y+400, 15, 84
    for b in range(3):
        x = L+b*1170
        for j, k in enumerate(six):
            c = x+640+j*76
            slant(c-8, top-62, k, 42, RUST if j == 0 else SEC, 740 if j == 0 else 560)
        d.rounded_rectangle((x+604, top-46, x+676, top+rows_*step-30 if b < 2 else top+13*step-30), 20, fill=BAND)
        for i, r in enumerate(G[b*rows_:(b+1)*rows_]):
            q = top+i*step
            none = r['how_many_of_the_six'] == '0'
            t(x, q+15, r['name'].replace(' (ex-Pattern Labs)', '').replace(' Holistic Agent Leaderboard', ' (HAL)').replace(' Open Alignment', '').replace(' Security Institute', ' Security Inst.').replace(' Consulting', '').replace('Collective Intelligence Project', 'Collective Intelligence Pr.'), 45, 700 if none else 540, BLUE if none else INK, width=580)
            for j, k in enumerate(six):
                c = x+640+j*76
                if r[k].isdigit():
                    d.ellipse((c-24, q-24, c+24, q+24), fill=RUST if j == 0 else '#8d887c')
                else:
                    d.ellipse((c-17, q-17, c+17, q+17), outline='#cfc9bb', width=4)
    y = top+rows_*step+20
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+88, 'With a documented tie to', 60, 700, INK)
    for j, k in enumerate(six):
        x = L+870+j*430
        t(x, y+96, str(tied[k]), 96, 780, RUST if j == 0 else INK)
        t(x+130, y+88, k, 52, 640, RUST if j == 0 else SEC)
    d.line((L, y+140, RR, y+140), fill=INK, width=4)
    t(L, y+236, '26 of the 43 have had money or other support from Anthropic or from funders tied to it.', 72, 760, RUST, width=RR-L)
    y += 104
    t(L, y+222, 'Illinois is law, the four bills aren’t yet. A tie can be money, an investment, a person with a role at both, or a job such as testing itself.', 58, 700, INK, width=RR-L)
    t(L, y+288, 'A tie says nothing about how good a test is. An empty ring: nothing found, not public, or not reached. In blue the four where no tie was found. Three of the 43 are government bodies.', 44, 500, SEC, width=RR-L)
    t(L, y+350, 'Sources   Illinois, Public Act 104-0538; the four bills; Anthropic, Public Benefit Report, pages 8 and 9; Kevin Bass, AI evaluator ties, October 2026, count of October 9.', 44, 450, MUTE, width=RR-L)
    return im.crop((0, 0, W, int(y+392)))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
