"""Draws CARD.png and three previews: a bill's ban and fine, the owner's sentence, the city's doubt, two checkers' words, who carries the fine."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5000, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, FILL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#d5cfc1', '#b23a14', '#f5e3da'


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

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, lead, w, c, width, serif=False):
        """Sets words in lines; y is the first baseline, the last baseline comes back."""
        line = ''
        for word in s.split():
            if line and d.textlength(line+' '+word, font=font(size, w, serif)) > width:
                t(x, y, line, size, w, c, serif)
                y, line = y+lead, word
            else:
                line = (line+' '+word).strip()
        t(x, y, line, size, w, c, serif)
        return y

    def crop(names, x, y, width):
        parts = []
        for name in names:
            with Image.open(ROOT/'build/crops'/name) as z:
                z = z.convert('RGB')
                parts.append(z.resize((width-6, round(z.height*(width-6)/z.width)), Image.Resampling.LANCZOS))
        gap = 0 if len(parts) == 1 else 64
        h = sum(p.height for p in parts)+gap*(len(parts)-1)+6
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill='white')
        b = y+3
        for k, p in enumerate(parts):
            if k:
                for q in range(x+40, x+width-40, 34):
                    d.line((q, b+gap//2, q+18, b+gap//2), fill='#aaa59a', width=4)
                b += gap
            im.paste(p, (x+3, b))
            b += p.height
        return y+h

    def said(x, y, words, marks, size, lead, width, c=INK, pad=0):
        """The words of a paper in a white box, the key words on a marked ground; the lower edge comes back."""
        need(words.count(marks) == 1, 'mark: '+marks)
        f, i = font(size, 540, True), words.index(marks)
        full, line, rows, at = '“'+words+'”', [], [], 0
        lo, hi = i+1, i+1+len(marks)+(i+len(marks) == len(words))
        for w in full.split(' '):
            if line and d.textlength(' '.join(q for q, _ in line)+' '+w, font=f) > width-2*pad:
                rows.append(line)
                line = []
            line.append((w, at))
            at += len(w)+1
        rows.append(line)
        h = len(rows)*lead+2*pad-(lead-size)+14
        d.rectangle((x, y, x+width, y+h), fill='white', outline='#bdb6a6', width=3)
        base = y+pad+round(size*.84)
        for row in rows:
            start, text = row[0][1], ' '.join(q for q, _ in row)
            u, v = max(lo-start, 0), min(hi-start, len(text))
            if u < v:
                x0, x1 = x+pad+d.textlength(text[:u], font=f), x+pad+d.textlength(text[:v], font=f)
                d.rectangle((x0-6, base-round(size*.8), x1+6, base+round(size*.27)), fill='#f6cdbd')
            t(x+pad, base, text, size, 540, c, True)
            base += lead
        return y+h

    Q = {r['what']: r['the words'] for r in table('who_said_what')}
    need(all(r['times in the bill'] == '0' for r in table('words_looked_for_in_the_bill') if not r['what it would show'].startswith('control')), 'an exception in the bill')
    need(not any(r['vote'] == 'yes' for r in table('the_bill_step_by_step')), 'a vote')
    need('engaged by a developer' in Q['who hires the checker'], 'who hires the checker')

    t(L, 206, 'New York City’s $25,000 AI bill has', 206, 600, serif=True, width=RR-L)
    t(L, 408, 'no exception for one-person companies.', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 520, 'The whole bill was read for an exception by size, sales or risk. There is none.', 64, 500, SEC, width=RR-L)
    x = t(L, 604, 'It isn’t law:', 64, 760, INK)
    t(L+x+18, 604, 'heard on October 5, 2026, no vote.', 64, 500, SEC, width=RR-L-x)
    y = 652
    d.line((L, y, RR, y), fill=INK, width=4)

    # 1 the bill and the letter
    XR = 2350
    y += 96
    t(L, y, '1  The bill: a check and an off switch, or a fine', 76, 780, width=2130)
    t(XR, y, 'One owner’s letter', 76, 780, RUST)
    top = y+40
    low = crop(('bill_884.png', 'bill_887.png'), L, top, 2130)
    b = para(L, low+82, 'How wide is that? BABL AI, which audits AI and backs the bill, says that it runs', 58, 74, 500, SEC, 2130)
    wide = Q['how wide it is'][Q['how wide it is'].index('from spam'):]
    b = para(L, b+92, '“'+wide+'”', 80, 92, 580, INK, 2130, True)
    q = para(XR, top+92, '“'+Q['the lost dog']+'”', 116, 126, 600, RUST, RR-XR, True)
    t(XR, q+118, 'Sean Marshall', 62, 760)
    q = para(XR, q+194, 'owns a one-person company in New York City. Its software reposts lost-animal notices, among other chores. It is built on AI from bigger companies.', 58, 72, 500, SEC, RR-XR)
    y = max(b, q)+50
    d.line((L, y, RR, y), fill=INK, width=4)

    # 2 and 3
    y0, half, X2 = y, 1660, 1840
    y += 98
    t(L, y, '2  The city isn’t sure who could check', 76, 780, width=half)
    b = para(L, y+80, 'It backs the aim. Its technology office, on the consumer agency:', 56, 70, 500, SEC, half)
    b = said(L, b+34, Q['the city’s doubt'], 'not certain about the availability or ability of such businesses.', 76, 88, half, pad=30)
    b = said(L, b+40, Q['a market'], 'could help spur a market for such services.', 76, 88, half, pad=30)
    t(X2, y, '3  Two checkers name their own interest', 76, 780, width=half)
    r = para(X2, y+80, 'Both back the idea, and both want changes.', 56, 70, 500, SEC, half)
    r = para(X2, r+92, 'BABL AI audits AI', 58, 70, 680, INK, half)
    r = said(X2, r+30, Q['its interest'].split('. ')[0]+'.', 'has a commercial interest in how it is written.', 76, 88, half, pad=30)
    r = para(X2, r+86, 'A-LIGN certifies companies', 58, 70, 680, INK, half)
    r = said(X2, r+30, Q['for the bill, and its interest'].split('. ')[1]+'.', 'my industry has a role in any validation market.', 76, 88, half, pad=30)
    y = max(b, r)+50
    d.line((L, y, RR, y), fill=INK, width=4)

    # 4 who carries the fine
    y += 98
    t(L, y, '4  The maker of the AI hires the checker. The fine is on whoever sells or deploys it.', 76, 780, width=RR-L)
    b = para(L, y+80, 'The bill doesn’t say what “deploy” means. Two who read it as reaching a company that only uses an AI:', 56, 70, 500, SEC, RR-L)
    r = para(X2, b+92, 'Tech:NYC, a business group, a critic of the bill', 58, 70, 680, INK, half)
    b = para(L, b+92, 'BABL AI, for the bill', 58, 70, 680, INK, half)
    b = said(L, b+30, Q['a duty with no clear way'], 'carries a duty it has no clear way to discharge.', 76, 88, half, pad=30)
    r = said(X2, r+30, Q['the fine for the user'], 'becomes illegal overnight at $25,000 per instance.', 76, 88, half, pad=30)
    y = max(b, r)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('If the maker’s AI passes its check, the lost-dog service may owe nothing. Marshall is for safeguards.', 640, INK),
                       ('The bill never mentions dogs: that is Marshall’s example. No paper here shows that an AI company asked for it.', 640, INK),
                       ('Panel 1: the bill, printed from a public copy of the Council’s data. Other words: hearing and written testimony. Marks ours.', 480, SEC),
                       ('Sources: New York City Council, Int 1100-2026, and its hearing of October 5, 2026.', 480, SEC)):
        y += 78
        t(L, y, s, 60, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size, round(p.height/p.width, 3))
