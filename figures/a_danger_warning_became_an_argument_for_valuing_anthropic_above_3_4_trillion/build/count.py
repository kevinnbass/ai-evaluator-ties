"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation and value in its saved paper."""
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
TITLE = 'A danger warning became an argument for valuing Anthropic above $3.4 trillion'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$%]', '', html.unescape(t).lower())


def check(args):
    S, V = draw_card.table('the_sentences'), draw_card.table('the_three_values')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need((len(S), len(V)) == (26, 4), 'a row is missing')
    need([(r['case'], r['dollars a share']) for r in V] == [('low', '25'), ('main', '92'), ('high', '188'), ('price', '83')], 'the values')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1100, 'headline or ALT')
    top, body = page.split('](CARD.png)', 1)
    for r in V[:3]:
        need(f"| {r['case']} | ${r['dollars a share']} | {r['the whole company']} | {r['what it assumes, in short']} |" in body, 'a value on the page')
        need(flat(f"${r['dollars a share']}") in flat(r['the words of the paper']) and r['the whole company'] in r['the words of the paper'], 'a value and its words')
    need('at **$83**' in body and all('$'+r['dollars a share'] in alt and '$'+r['dollars a share'] in top for r in V), 'a value in the description')
    need(all(r['the words'] in body for r in S if r['key'] not in ('time', 'what_metr_is', 'priced')), 'a passage is wrong below the picture')
    drawn = (ROOT/'build/draw_card.py').read_text(encoding='utf-8')
    for name, words in (('the page', page), ('the limits', limits), ('the description', alt), ('the card', drawn)):
        for bad in ('the test', 'this test', 'safety test', 'scarier', 'rates its stock', 'Nobody can say'):
            need(bad not in words, name+' says: '+bad)
    for words, where in (('$1.7 trillion', alt), ('both directions', alt), ('both directions', limits), ('one report by one firm', limits), ('Page 2 of the report', page), ('several times', page)):
        need(words in where, 'missing: '+words)
    said = [flat(r['the words']) for r in S]
    for name, words in (('the page', page), ('the description', alt)):
        for quoted in re.findall(r'"([^"]+)"', words):
            need(any(flat(quoted) in w for w in said), name+' quotes what is in no table: '+quoted[:60])
    for r in S+V:
        if r['saved file'] == 'morningstar.txt':
            need(len(r.get('the words', r.get('the words of the paper')).split()) <= 28, 'too long a passage of Morningstar')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {n: flat((args.papers/n).read_text(encoding='utf-8-sig', errors='replace')) for n in {r['saved file'] for r in S+V}}
        for r in S:
            need(flat(r['the words']) in text[r['saved file']], r['saved file']+': '+r['the words'][:60])
        for r in V:
            need(flat(r['the words of the paper']) in text[r['saved file']], 'the value '+r['case'])
        print(len(S+V), 'quotations and values found in their papers.')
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
