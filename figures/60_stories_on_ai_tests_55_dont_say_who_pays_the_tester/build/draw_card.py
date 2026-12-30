"""Draws CARD.png and two previews: 60 stories and columns on findings of METR, by outlet and month, and what each one tells about who pays METR."""
import collections
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GREEN, SAND, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2f6b4a', '#e9b79f', '#f6df8e'

SENTENCE = 'METR takes no money from AI companies. It lives mostly on donations, some from funds whose main donors also invested in Anthropic, and it uses the companies’ AI for free.'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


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

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i, z in enumerate(words):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    R, O, V, M = [table(n) for n in ('the_60_stories', 'by_outlet', 'the_five_that_say_more', 'what_metr_says_itself')]
    KEY = 'what it tells on METR’s money'
    c = collections.Counter(r[KEY] for r in R)
    need(len(R) == 60 and c['says more'] == len(V) == 5 and c['doesn’t say']+c['takes no pay, not who pays'] == 55, 'the tables')
    w = collections.Counter(r['what it calls METR or its work'] for r in R)
    COL = {'doesn’t say': RUST, 'takes no pay, not who pays': SAND, 'says more': GREEN}

    t(L, 190, '60 stories on AI tests.', 196, 600, serif=True, width=RR-L)
    t(L, 384, '55 don’t say who pays the tester.', 196, 600, RUST, serif=True, width=RR-L)
    t(L, 530, 'Or that the companies give it free AI.', 104, 560, RUST, serif=True, width=RR-L)
    t(L, 634, 'The tester is METR, a nonprofit that checks the big AI models. These are the 60 stories and columns on its findings that we found and read, 2025 and 2026.', 56, 450, SEC, width=RR-L)
    d.line((L, 680, RR, 680), fill=INK, width=4)
    Y0 = 768

    # 1: every story, by outlet and month
    y = Y0
    t(L, y, '1  All 60, by outlet and month', 64, 780)
    t(L, y+62, 'One square is one story. The number is the day.', 48, 480, SEC)
    y += 136
    for k, s in (('doesn’t say', 'don’t say who pays, or that the AI is free'), ('takes no pay, not who pays', 'say that METR takes no pay or no lab money, not who pays'), ('says more', 'say more, see 4')):
        d.rectangle((L, y-46, L+62, y+16), fill=COL[k])
        t(L+31, y, str(c[k]), 42, 760, INK if k.startswith('takes') else '#ffffff', a='m')
        t(L+86, y, s, 50, 620, {'says more': GREEN}.get(k, INK))
        y += 78
    months = sorted({r['day'][:7] for r in R})
    cell = collections.defaultdict(list)
    for r in R:
        cell[r['outlet'], r['day'][:7]].append(r)
    most = {m: max(len(v) for k, v in cell.items() if k[1] == m) for m in months}
    sq, gap, x0, x9 = 62, 5, L+566, 2060
    need_w = {m: max(most[m]*(sq+gap)-gap, 78) for m in months}
    space = (x9-x0-sum(need_w.values()))/(len(months)-1)
    need(space >= 12, 'months too tight')
    X, x = {}, x0
    for m in months:
        X[m] = x
        x += need_w[m]+space
    y += 34
    for yr in ('2025', '2026'):
        ms = [m for m in months if m[:4] == yr]
        a, b = X[ms[0]], X[ms[-1]]+need_w[ms[-1]]
        t(a, y, yr, 48, 760)
        d.line((a, y+16, b, y+16), fill=INK, width=3)
    MON = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')
    y += 66
    for m in months:
        t(X[m], y, MON[int(m[5:])-1], 40, 560, SEC)
    t(2240, y-50, 'don’t', 42, 560, SEC, a='r')
    t(2240, y, 'say', 42, 560, SEC, a='r')
    y += 26
    step = 100
    drawn = 0
    for i, o in enumerate(O):
        if i % 2 == 0:
            d.rectangle((L-14, y, 2254, y+step), fill='#f2efe6')
        t(L, y+66, o['outlet'], 50, 620, width=548)
        for m in months:
            for k, r in enumerate(sorted(cell[o['outlet'], m], key=lambda r: r['day'])):
                a = X[m]+k*(sq+gap)
                d.rectangle((a, y+18, a+sq, y+18+sq), fill=COL[r[KEY]])
                t(a+sq/2, y+64, str(int(r['day'][8:])), 42, 720, INK if r[KEY].startswith('takes') else '#ffffff', a='m')
                drawn += 1
        t(2240, y+66, o['do not say']+' of '+o['stories'], 44, 640, INK, a='r')
        y += step
    need(drawn == 60, 'all 60 drawn')
    low = y+18

    # right column
    x, rw = 2350, RR-2350
    d.line((2302, 724, 2302, low), fill=RULE, width=4)
    y = Y0
    good = 60-w['neither']
    t(x, y, '2  '+str(good)+' of them say “independent”', 64, 780, width=rw)
    t(x, y+72, 'or “nonprofit” of METR or its work', 64, 780, width=rw)
    y += 116
    xx = x
    for k, s, f, col in (('independent', 'independent', '#3c3a35', '#ffffff'), ('both', 'both', '#6b675e', '#ffffff'), ('nonprofit', 'nonprofit', '#a9a294', INK), ('neither', 'neither', '#e1dcd0', INK)):
        z = rw*w[k]/60
        d.rectangle((xx, y, xx+z-6, y+104), fill=f)
        t(xx+z/2-3, y+72, str(w[k]), 58, 740, col, a='m')
        t(xx+z/2-3, y+154, s, 42, 560, SEC, a='m')
        xx += z
    y += 206
    d.line((x, y, RR, y), fill=INK, width=4)

    t(x, y+84, '3  METR itself names the pull of free AI', 64, 780, width=rw)
    S = {r['key']: r['its words'] for r in M}
    need('$100M at public API prices' in S['100 million'] and 'would have cost $100 million if it had to pay Anthropic the normal price' in S['100 million in Fortune'], 'the 100 million')
    y += 250
    a = t(x, y, '$100 million', 150, 600, RUST, serif=True)
    y = para(x, y+74, 'at the normal price: the AI that METR used for one job inside Anthropic, Sept. 28 to Dec. 11. It’s METR’s own estimate. Anthropic didn’t charge.', 54, rw, 460, lh=1.18)
    top = y-22
    box = d.rectangle
    for go in (0, 1):
        y = top+76
        if go:
            box((x, top, RR, end), fill='#ffffff', outline='#bdb6a6', width=3)
        else:
            keep = im.copy()
        y = para(x+36, y, '“'+S['cordial']+'”', 58, rw-72, 480, mark='incentivize a cordial relationship with AI companies.”', lh=1.24)
        end = y-28
        if not go:
            im.paste(keep)
    y = end
    t(x, y+58, 'METR, Nov. 5, 2026. Tokens are what AI use is billed in.', 46, 500, SEC, width=rw)
    y = para(x, y+138, 'The same report says: “'+S['no payment'].split('visualization. ')[1]+'”', 50, rw, 460, lh=1.18)
    y -= 14
    d.line((x, y, RR, y), fill=INK, width=4)

    t(x, y+84, '4  The five that say more', 64, 780, GREEN, width=rw)
    y += 156
    for r in V:
        a = t(x, y, r['outlet'], 54, 740)
        p = r['day'].split('-')
        t(x+a+20, y, {'09': 'Sept.', '11': 'Nov.', '12': 'Dec.'}[p[1]]+' '+str(int(p[2])), 48, 500, SEC)
        if r['names a funder of METR'] == 'yes':
            t(RR, y, 'names a funder', 46, 640, GREEN, a='r')
        y = para(x, y+62, r['on the card'], 53, rw, 460, lh=1.14)+31
    need(y < low+40, 'right column too long by '+str(y-low))
    y = low+20

    # the sentence
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+84, '5  These words would have told the reader', 64, 780)
    y = para(L, y+186, SENTENCE, 83, RR-L, 560, RUST, lh=1.16)
    y -= 34
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('These are the stories we found, not all there are: 81 more addresses could not be read. 19 of the 60 name METR in one paragraph only. Nothing here shows that money changed a test.', SEC),
                   ('METR says: “'+S['answer']+'” Its website names 17 givers, without amounts.', SEC),
                   ('Four of the 60 are columns or contributed pieces, seven are on METR’s study of programmers. Coefficient Giving is named for most groups in the building, not for METR.', SEC),
                   ('Sources: the 60 stories, on the page; METR’s About page, read on Dec. 29, 2026, and its reports of Nov. 5 and Dec. 22; Fortune, Dec. 23; New York Post, Sept. 15.', MUTE)):
        y += 64
        t(L, y, s, 48, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
