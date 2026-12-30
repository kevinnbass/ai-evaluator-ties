"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation in its saved story and reads the 55 again by word, and works out each label for METR from the words of the story itself."""
import argparse
import collections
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
KEY = 'what it tells on METR’s money'
MONEY = re.compile(r"\b(fund(?:s|ed|er|ers|ing)?|donat\w+|donors?|philanthrop\w+|grantee|bankroll\w*|free tokens|tokens|credits|not charge|investors?|payment)\b", re.I)
NAME = re.compile(r"METR\b|Model Evaluation (?:and|&) Threat Research")


M = r"(?:METR\b|Model Evaluation (?:and|&) Threat Research)"
SAYS_NONPROFIT = [r"non-?profits?\b[^.;“”\"]{0,60}?"+M, M+r"[^.;“”\"]{0,45}?,? (?:a|an|the|is a|two)(?: [\w-]+){0,3} non-?profit"]
SAYS_INDEPENDENT = [r"independent(?:ly)?(?: [\w-]+){0,5}(?: by| from| at)?(?: [\w-]+){0,3} "+M, M+r"(?: and Redwood Research)?, an independent", r"independent (?:investigation|assessment|audit|report|study|measure)\b"]
# The rule looks for the word beside METR's name or for "independent investigation" and the like. Five stories were settled by a person; the
# words that settle each one must stand in the story.
BY_HAND = {
    '12': ('neither', 'independent', 'Independent measurements do somewhat support a trend of fast improvement without confirming a runaway one that the AI labs are talking about. METR, for example'),
    '18': ('independent', 'neither', 'the closest thing to an independent audit'),
    '26': ('nonprofit', 'both', 'The independent organisations that act as evaluators'),
    '29': ('both', 'nonprofit', 'None of these people are independent'),
    '50': ('nonprofit', 'both', 'these independent AI safety groups')}


def label(raw):
    """what the words of a story call METR or its work, worked out without our table"""
    text = '\n'.join(z for z in re.sub('[\u200b\u200c\u2060]', '', html.unescape(raw)).splitlines() if not re.match('(URL|DESCRIPTION):', z))
    i, n = [any(re.search(p, text, re.I) for p in s) for s in (SAYS_INDEPENDENT, SAYS_NONPROFIT)]
    return 'both' if i and n else 'independent' if i else 'nonprofit' if n else 'neither'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9]', '', html.unescape(t).lower().replace('\ufb01', 'fi'))


def check(args):
    R, O, V, M, G, N = [draw_card.table(n) for n in ('the_60_stories', 'by_outlet', 'the_five_that_say_more', 'what_metr_says_itself', 'nine_stories_about_metr_itself', '81_addresses_we_could_not_read')]
    need((len(R), len(O), len(V), len(G), len(N)) == (60, 21, 5, 9, 81) and len({r['address'] for r in R if r['address'].startswith('https://')}) == 56 and sum(not r['address'].startswith('https://') for r in R+G+N) == 10, 'how many rows')
    for r in R:
        told = r['names a funder of METR'] != 'no' or r['says that a funder invested in a tested company'] == 'yes' or r['says that METR uses the companies’ AI'] == 'yes'
        need(r[KEY] == ('says more' if told else 'takes no pay, not who pays' if r['says that METR takes no pay'] == 'yes' else 'doesn’t say'), 'story '+r['number'])
        w = r['its words for METR'].lower()
        i, n = 'independent' in w, bool(re.search('non-?profit', w))
        need(r['what it calls METR or its work'] == ('both' if i and n else 'independent' if i else 'nonprofit' if n else 'neither'), 'word for METR, story '+r['number'])
        need('2025-01-01' <= r['day'] <= '2026-12-29', 'day')
    c = collections.Counter(r[KEY] for r in R)
    need((c['doesn’t say'], c['takes no pay, not who pays'], c['says more']) == (51, 4, 5), '51, 4 and 5')
    w = collections.Counter(r['what it calls METR or its work'] for r in R)
    need((w['independent'], w['both'], w['nonprofit'], w['neither']) == (19, 8, 18, 15), 'the 45: 19, 8, 18 and 15')
    need((sum(r['kind'] != 'news story' for r in R), sum(r['on'] == 'programmers' for r in R)) == (4, 7), 'four columns, seven on programmers')
    need(len(draw_card.table('the_17_givers_on_metrs_page')) == 17 and sum(r['would count as saying more'] == 'yes' for r in G) == 6, 'the 17 givers, six of the nine')
    need(sum(r['says that METR takes no pay'] == 'yes' for r in R) == 9, 'the nine')
    one = [r for r in R if r['paragraphs that name METR'] == '1']
    need(len(one) == 19 and all(r[KEY] != 'says more' for r in one), 'the 19')
    for o in O:
        s = [r for r in R if r['outlet'] == o['outlet']]
        need((len(s), sum(r[KEY] != 'says more' for r in s)) == (int(o['stories']), int(o['do not say'])), 'outlet '+o['outlet'])
    need([r['number'] for r in V] == [r['number'] for r in R if r[KEY] == 'says more'] and sum(r['names a funder of METR'] == 'yes' for r in V) == 1, 'the five')
    page, limits = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')]
    need(page.startswith('# 60 stories on AI tests. 55 don’t say who pays the tester.\n') and draw_card.SENTENCE in page and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline, sentence or ALT')
    need(all(r['address'] in page for r in R if r['address'].startswith('https://')), 'an address is missing on the page')
    need(all(s in page for s in ('45 of the 60', '19 say "independent"', '8 say both', '18 say "nonprofit"', '15 neither', '51 of 56', '11 of 69')), 'a number on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        n, near = 0, []
        for r in R+M:
            raw = (args.papers/r['saved file']).read_text(encoding='utf-8', errors='replace')
            if r['saved file'].endswith('.html'):
                raw = re.sub(r'<[^>]+>', '', re.sub(r'(?s)<(script|style).*?</\1>', '', raw))
            text = flat(raw)
            words = (r['its words for METR']+' … '+r['its words on the money']) if 'its words for METR' in r else r['its words']
            for q in words.split(' … '):
                if q:
                    need(flat(q) in text and flat(q)+'zz' not in text, r['saved file']+': '+q[:60])
                    n += 1
            if KEY in r:
                got = label(raw)
                if r['number'] in BY_HAND:
                    rule, mine, why = BY_HAND[r['number']]
                    need(got == rule and flat(why) in text, 'settled by hand, story '+r['number'])
                    got = mine
                need(got == r['what it calls METR or its work'], 'the words of story '+r['number']+' ('+r['outlet']+') say '+got+', the table says '+r['what it calls METR or its work'])
                lines = [z for z in raw.splitlines() if len(z) > 120 and not re.match('(URL|TITLE|DESCRIPTION):', z)]
                hit = any(NAME.search(s) and MONEY.search(s) for z in lines for s in re.split(r'(?<=[.!?])\s+', z))
                if r[KEY] == 'says more':
                    need(any(MONEY.search(z) for z in lines), 'control: '+r['saved file'])
                elif hit:
                    near.append(r['number'])
        about = (args.papers/'metr-org-about.txt').read_text(encoding='utf-8')
        need(all(g['giver'] in about for g in draw_card.table('the_17_givers_on_metrs_page') if g['what the page calls it'] != 'person'), 'a giver')
        need(not re.search(r'invest(ed|or|ment)s?\b', about, re.I) and 'nonprofit' in about, 'the About page says something on investors')
        print(n, 'quotations found in their stories. All 60 labels for METR agree with the words of the stories, five of them settled by a person.')
        print('Among the 55, a sentence with METR and a money word stands in stories', ', '.join(near)+'.')
        need(near == EXPECTED, 'second count of the 55')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, n = line.split('  ', 1)
        need(digest(ROOT/n) == a, n)
    print('Card, previews and manifest match.')
    print('count: PASS')


# read by a person: 16, 26, 53 and 57 say that METR takes no pay or no lab money (that is in the table); 54 speaks of the tokens that Anthropic's agents write
EXPECTED = ['16', '26', '53', '54', '57']

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
