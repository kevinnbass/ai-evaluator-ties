"""Draws CARD.png and three previews: the warning, the argument, the three values, the prospectus, what METR got, what speaks against it."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GREEN, SAND, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2f6b4a', '#e9b79f', '#ffe27a'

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
        """words in lines no wider than width; the words of mark stand on yellow, ~ keeps two words together"""
        words, f, line, lines = [z.replace('~', ' ') for z in s.split()], font(size, w, serif), [], []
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
        lines, y0 = lines+[line], y
        for line in lines:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y0-size*.82, x2+8, y0+size*.25), fill=MARK)
            y0 += size*lh
        for line in lines:
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    q = {r['key']: r['the words'] for r in table('the_sentences')}
    V = {r['case']: r for r in table('the_three_values')}
    val = {k: int(r['dollars a share']) for k, r in V.items()}
    need(val == {'low': 25, 'main': 92, 'high': 188, 'price': 83}, 'the values')

    def said(key, words):
        """words that stand on the card in quotation marks must stand in the table"""
        need(words in q[key], 'not in the table: '+words)
        return words

    t(L, 214, 'A danger warning became an argument', 214, 600, serif=True, width=RR-L)
    t(L, 414, 'for valuing Anthropic above $3.4 trillion', 214, 600, RUST, serif=True, width=RR-L)
    y = para(L, 546, 'One finding, read twice within a week in November 2026: by METR, a group that tests AI for danger, and by Morningstar, a firm that rates stocks.', 76, RR-L, 520, SEC, 1.26, serif=False)
    d.line((L, y-34, RR, y-34), fill=INK, width=4)
    first = y+72

    # left: the warning and the argument
    x1, X2, G = 2000, 2160, 70
    y = first
    t(L, y, '1  The warning', 80, 780)
    t(x1, y, 'METR, Nov. 5', 60, 560, SEC, a='r')
    y = para(L, y+136, '“'+q['warning']+'”', 104, x1-L, 560, lh=1.12, mark='significant risk')
    y = para(L, y+4, 'Anthropic’s AI improves about twice as fast as before at tasks with a clear goal, perhaps 80% of that due to AI itself. METR calls both numbers uncertain.', G, x1-L, 500, SEC, 1.25, serif=False)
    d.line((L, y-10, x1, y-10), fill=INK, width=4)
    y += 98
    t(L, y, '2  The argument', 80, 780, RUST)
    t(x1, y, 'Morningstar, Nov. 12', 60, 560, SEC, a='r')
    y = para(L, y+112, 'If METR and others are right and the gains spread beyond fields like coding, the main estimate of $1.7~trillion', G, x1-L, 560, INK, 1.25, serif=False)
    y = para(L, y+58, '“'+said('main_too_low', 'will likely prove far too conservative')+'”.', 124, x1-L, 600, RUST, lh=1.1, mark='far too conservative”.')
    y = para(L, y+4, 'If AI really keeps improving itself, Morningstar', G, x1-L, 560, INK, 1.25, serif=False)
    y = para(L, y+40, '“'+said('high_too_low', 'could see an argument')+'” that even $3.4~trillion is too low.', 104, x1-L, 600, RUST, lh=1.12)
    low = y-20

    # right: the three values
    y = first
    t(X2, y, '3  Morningstar’s value for a share', 80, 780, width=RR-X2)
    t(X2, y+84, 'Its three estimates', 60, 500, SEC)
    note = 'The $3.4~trillion rests mostly on businesses adopting AI fast and on customers won from rivals, not on METR.'
    base, top = int(low)-560, int(y)+330
    k = (base-top)/val['high']
    bw, gap = 400, 70
    yp = base-round(val['price']*k)
    for i, c in enumerate(('low', 'main', 'high')):
        x = X2+i*(bw+gap)
        yy = base-round(val[c]*k)
        d.rectangle((x, yy, x+bw, base), fill=RUST if c == 'high' else SAND)
        if c == 'high':
            box = top-226
            for z in range(x, x+bw, 44):
                d.line((z, box, min(z+24, x+bw), box), fill=RUST, width=5)
            for z in range(box, top-4, 44):
                d.line((x, z, x, min(z+24, top)), fill=RUST, width=5)
                d.line((x+bw, z, x+bw, min(z+24, top)), fill=RUST, width=5)
            t(x+bw/2, top-124, 'even higher?', 58, 700, RUST, a='m', width=bw-20)
            t(x+bw/2, top-44, 'no number given', 46, 540, SEC, a='m', width=bw-20)
            t(x+bw/2, yy+140, f'${val[c]}', 136, 640, PAPER, a='m', serif=True)
        else:
            t(x+bw/2, yy-30, f'${val[c]}', 136, 640, INK, a='m', serif=True)
        t(x+bw/2, base+76, V[c]['the whole company'], 64, 760, a='m', width=bw+40)
        for j, s in enumerate({'low': ('if businesses', 'adopt AI slowly'), 'main': ('its main', 'estimate'), 'high': ('if businesses', 'adopt AI fast')}[c]):
            t(x+bw/2, base+148+j*64, s, 56, 500, SEC, a='m', width=bw+40)
    d.line((X2, base, RR, base), fill=INK, width=4)
    for z in range(X2, X2+2*bw+gap, 40):
        d.line((z, yp, min(z+24, X2+2*bw+gap), yp), fill=GREEN, width=9)
    t(X2, yp-104, f'${val["price"]}', 110, 640, GREEN, serif=True)
    t(X2, yp-32, 'sold at, Nov. 18', 56, 660, GREEN, width=bw+gap-20)
    para(X2, base+316, note, 62, RR-X2, 540, INK, 1.24, serif=False)

    # below, left: the prospectus and what METR got
    y = low+20
    d.line((L, y, RR, y), fill=INK, width=4)
    y0 = y+104
    t(L, y0, '4  Anthropic’s own prospectus has both sides', 74, 780, width=x1-L)
    a = para(L, y0+116, '“'+said('advantage', 'one of the most significant structural advantages in frontier intelligence')+'”', 88, x1-L, 560, RUST, lh=1.14)
    a = para(L, a+14, '“'+said('safety_risk', 'could also pose a considerable safety risk')+'”', 88, x1-L, 560, lh=1.14, mark='safety risk”')
    a = para(L, a, 'Pages 8 and 193, both on AI that helps to build the next AI.', 62, x1-L, 500, SEC, 1.25, serif=False)
    d.line((L, a-6, x1, a-6), fill=INK, width=4)
    a += 96
    t(L, a, '5  What METR got for the review', 74, 780)
    a = para(L, a+98, 'No pay. Free credits to use Anthropic’s AI, and laptops to work on. METR’s own note:', 62, x1-L, 540, INK, 1.25, serif=False)
    a = para(L, a+30, '“… '+said('cordial', 'use of free tokens incentivize a cordial relationship with AI companies.')+'”', 84, x1-L, 560, lh=1.14, mark='cordial relationship')

    # below, right: against
    t(X2, y0, '6  What speaks against it', 74, 780, width=RR-X2)
    b = y0+104
    for s in ('The argument stands in Morningstar’s chapter on risks. This could push the value “'+said('both_ways', 'in both directions')+'”, it says.',
              'AI working against people “'+said('downside', 'may justify an industrywide pause')+'”.',
              'Morningstar’s value is $1.7~trillion, not $3.4~trillion.',
              'The shares were sold at $83, below its main estimate. No paper we have says what the review did to the price.',
              'It is one report by one firm.'):
        d.rectangle((X2, b-42, X2+26, b-16), fill=GREEN)
        b = para(X2+62, b, s, 66, RR-X2-62, 520, INK, 1.24, serif=False)+26
    y = max(a, b)-30
    d.line((L, y, RR, y), fill=INK, width=4)
    y = para(L, y+84, 'Nothing here shows that METR did this to help the stock, or that the review moved the price. This is not advice on the stock.', 60, RR-L, 540, SEC, 1.24, serif=False)
    y = para(L, y+4, 'Sources: METR, Nov. 5, 2026; Morningstar, “Chasing New Frontiers” (cover: Nov. 12, inside pages: Nov. 11); Anthropic’s prospectus and price notice, Nov. 18, 2026. The yellow is mine.', 50, RR-L, 480, MUTE, 1.24, serif=False)
    return im.crop((0, 0, W, int(y+10)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
