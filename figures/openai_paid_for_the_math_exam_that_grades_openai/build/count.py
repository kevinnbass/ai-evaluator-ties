"""Checks tables, page, card and all pixels. --papers FOLDER looks up every quotation in its saved paper and counts again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'OpenAI paid for the math exam that grades OpenAI'
CARD_TITLE = ' '.join(draw_card.TITLE)


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$%]', '', html.unescape(t).lower())


def check(args):
    S, N, V = [draw_card.table(n) for n in ('the_sentences', 'the_errors', 'the_five_versions')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need((len(S), len(N), len(V)) == (27, 3, 5), 'a row is missing')
    k = ('questions before', 'corrected', 'removed', 'questions after', 'fixed or removed')
    R = [[int(r[c]) for c in k] for r in N]
    need([sum(x) for x in zip(*R[:2])] == R[2] == [350, 135, 12, 338, 147], 'the sum of the errors')
    for r, x in zip(N, R):
        need(x[0]-x[2] == x[3] and x[1]+x[2] == x[4] and f'{100*x[4]/x[0]:.1f}%' == r['share of the questions before'], 'a row of the errors')
        need(any(all(f'{b}{n}{b}' in line for n in x[:4]) for line in page.splitlines() if line.startswith('| ') for b in ('', '**')), 'a row on the page')
    need('135 corrected, 12 thrown out, 203 left' in alt and '135 corrected, 12 thrown out, 203 left' in page and 350-147 == 203, 'the squares in words')
    need([r['names OpenAI as a supporter'] for r in V] == ['no']*4+['yes'], 'the first five versions')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+CARD_TITLE+'.') and len(alt) < 1100, 'headline or ALT')
    need(CARD_TITLE.endswith(f' {100*R[2][4]/R[2][0]:.0f}% had errors'), 'the share in the title of the card')
    said = [flat(r['the words']) for r in S+V if r['the words']]
    for name, words in (('the page', page), ('the description', alt), ('the limits', limits)):
        for quoted in re.findall(r'"([^"]+)"', words):
            need(any(flat(quoted) in w for w in said), name+' quotes what is in no table: '+quoted[:60])
        for bad in ('cheated', ' hid ', 'lied', 'bought', 'secret', 'apologi', 'rigged'):
            need(bad not in words, name+' says: '+bad)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        raw = {n: (args.papers/n).read_text(encoding='utf-8-sig', errors='replace') for n in {r['saved file'] for r in S+V}}
        text = {n: flat(t) for n, t in raw.items()}
        for r in S:
            need(flat(r['the words']) in text[r['saved file']], r['saved file']+': '+r['the words'][:60])
        m = re.search(r'corrected (\d+) problems in Tiers 1-3 and (\d+) problems in Tier 4\. We also removed (\d+) problems from Tiers 1-3 and (\d+) problems from Tier 4', raw['ep_tier4v2.txt'])
        a, b, c, d = map(int, m.groups())
        need([a, b, c, d] == [R[0][1], R[1][1], R[0][2], R[1][2]] and round(.42*350) == a+b+c+d == 147, 'the errors in the list of changes')
        for r in V:
            need((flat('gratefully acknowledge OpenAI for their support') in text[r['saved file']]) == (r['names OpenAI as a supporter'] == 'yes'), r['saved file'])
            need(flat('thank Terence Tao for contributing several problems') in text[r['saved file']], 'control: the thanks are there in '+r['saved file'])
        print(len(S), 'quotations found in their papers; errors and versions counted again.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for n, im in draw_card.pictures():
        with Image.open(ROOT/n) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+n)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, n = line.split('  ', 1)
        need(digest(ROOT/n) == a, n)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
