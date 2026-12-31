"""Draws CARD.png and three previews: Epoch AI's words on who paid and who wasn't told, and the 350 questions, one square each."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 4200, 110, 2890
PAPER, INK, SEC, WHITE, RUST, SAND, EDGE, MARK = '#faf9f5', '#141413', '#4a4843', '#ffffff', '#b23a14', '#d9cfbb', '#a39c8d', '#ffe27a'

TITLE = ('OpenAI paid for the exam', 'that grades it.', '42% had errors')


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


@lru_cache(None)
def font(s, w=500, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size, w=500, c=INK, serif=False):
        if x+d.textlength(s, font=font(size, w, serif)) > R+2:
            raise ValueError('too wide: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return x+d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, right, w=450, c=INK, lh=1.36, mark=''):
        words, f, lines, line = s.split(), font(size, w), [], []
        m = mark.split()
        hits = [i for i in range(len(words)) if m and words[i:i+len(m)] == m]
        if mark and len(hits) != 1:
            raise ValueError('mark: '+mark)
        a, b = (hits[0], hits[0]+len(m)) if hits else (-1, -1)
        for i, z in enumerate(words):
            if line and x+d.textlength(' '.join(words[line[0]:i+1]), font=f) > right:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+(d.textlength(' '.join(words[line[0]:on[0]])+' ', font=f) if on[0] > line[0] else 0)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-10, y-size*.86, x2+10, y+size*.30), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    q = {r['key']: r['the words'] for r in table('the_sentences')}
    n = table('the_errors')[-1]
    all_, fixed, out, both = (int(n[k]) for k in ('questions before', 'corrected', 'removed', 'fixed or removed'))

    t(L-6, 250, TITLE[0], 198, 600, serif=True)
    x = t(L-6, 460, TITLE[1]+' ', 198, 600, serif=True)
    t(x, 460, TITLE[2], 198, 600, RUST, serif=True)
    t(L, 594, 'FrontierMath, hard math questions for AI, made and run by the nonprofit Epoch AI', 62, 500, SEC)

    y = 744
    t(L, y, 'Epoch AI on its website, January 23, 2025', 62, 700)
    t(L, y+76, 'The “contributors” are the mathematicians behind the exam.', 58, 500, SEC)
    top = y+118
    boxes = []
    for go in (0, 1):      # first round measures the box, second round draws on it
        if go:
            d.rectangle((L, top, R, boxes[0]), fill=WHITE, outline=EDGE, width=4)
        y = para(L+60, top+132, q['paid'], 90, R-50, mark='OpenAI, who provided both the necessary funding')
        y = para(L+60, y+52, q['unaware'], 90, R-50, mark='Many contributors were unaware of these details,')
        if not go:
            boxes.append(int(y-90*1.36+66))
            d.rectangle((0, top-4, W, H), fill=PAPER)
    y = boxes[0]+232

    x = t(L-4, y+16, str(both), 230, 640, RUST, serif=True)
    t(x+44, y-62, f'of the {all_} questions had to be fixed or thrown out', 80, 700)
    t(x+44, y+14, 'over errors. Epoch AI, June 12, 2026. One square is one question.', 62, 500, SEC)
    y += 86
    cols, rows = all_//7, 7
    step = (R-L+8)/cols
    for i in range(all_):
        c, r = divmod(i, rows)
        x0, y0 = L+c*step, y+r*step
        d.rectangle((round(x0), round(y0), round(x0+step-9), round(y0+step-9)), fill=RUST if i < fixed else INK if i < both else SAND)
    y = round(y+rows*step)+74
    x = L
    for s, c in ((f'{fixed} corrected', RUST), (f'{out} thrown out', INK), (f'{all_-both} left as they were', EDGE)):
        d.rectangle((x, y-46, x+46, y), fill=SAND if c == EDGE else c)
        x = t(x+66, y-2, s, 64, 700, SEC if c == EDGE else c)+90
    y += 128
    d.line((L, y-62, R, y-62), fill=EDGE, width=3)
    y = para(L, y+24, 'Epoch AI made the payment public itself. It keeps some solutions from OpenAI, with OpenAI’s support. OpenAI is reported to have flagged the errors. After the fix the AI models ranked much as before, and scores rose across the board. A pilot was funded by Nat Friedman.', 54, R, 480, SEC, 1.34)
    y = para(L, y+14, 'Sources: Epoch AI, “Clarifying the creation and use of the FrontierMath benchmark”, and its list of changes to the exam. Two passages of one page, set in our type. The yellow is ours.', 46, R, 450, SEC, 1.34)
    return im.crop((0, 0, W, int(y+36)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
