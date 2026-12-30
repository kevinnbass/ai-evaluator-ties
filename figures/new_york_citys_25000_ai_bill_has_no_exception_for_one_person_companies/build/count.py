"""Check the tables, the page and all pixels. --papers FOLDER finds every passage in its paper and counts the bill's words and the audits again."""
import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = "New York City's $25,000 AI bill has no exception for one-person companies."


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$]', '', t.lower())


def check(args):
    Q, S, A, V = [draw_card.table(n) for n in ('who_said_what', 'words_looked_for_in_the_bill', 'the_hiring_law_two_counts', 'the_bill_step_by_step')]
    page, limits, alt = [(ROOT/f).read_text(encoding='utf-8') for f in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and len(alt) < 1000, 'headline or ALT')
    need(all('| "'+q['the words']+'" |' in page for q in Q), 'passages on the page')
    for r in S:
        n, control = int(r['times in the bill']), r['what it would show'].startswith('control')
        need((n > 0) == control, 'word in the bill: '+r['word'])
        need(f"| {r['word']} | {r['what it would show']} | {n} |" in page, 'word on the page: '+r['word'])
    got = [tuple(int(v) for v in list(r.values())[1:]) for r in A]
    need([sum(c) for c in zip(*got)] == [1, 17] and 'That is 1 against at least 17' in page, 'the two counts of the hiring law')
    need('The maker of the AI hires the checker. The user doesn' in page and 'may owe nothing' in limits and 'may owe nothing' in alt, 'who hires the checker')
    need(not any(w in (page+limits+alt).lower() for w in ('the loop', 'the circle', 'psy-opt', 'lost-dog posts would end')), 'a word that is out')
    need(all(r['vote'] == 'no' for r in V), 'a vote')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        listed = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    need({q['saved paper'] for q in Q} <= {r['file'] for r in listed}, 'a paper without a source line')
    for r in listed:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        def read(f):
            return (args.papers/f).read_text(encoding='utf-8')
        papers = {f: flat(read(f)) for f in {q['saved paper'] for q in Q}}
        for q in Q:
            need(all(flat(s) in papers[q['saved paper']] for s in q['the words'].split('. ')) and flat(q['the words'])+'zz' not in papers[q['saved paper']], q['what']+': '+q['the words'][:50])
        bill = read('int_1100_2026.txt').lower()
        for r in S:
            need(bill.count(r['word']) == int(r['times in the bill']), 'counted again: '+r['word'])
        need(flat(json.loads(read('int_1100_2026.json'))['Text'])[-300:] in papers['int_1100_2026.txt'], 'the text and the data')
        audit = ' '.join(read('comptroller_audit_of_the_hiring_law.txt').split())
        i = audit.index('Comparison of DCWP')
        part = audit[i:i+620]
        again = [tuple(map(int, re.search(rx, part).groups())) for rx in (r'conducted by an (\d+) (\d+) independent', r'properly include (\d+) (\d+) calc', r'properly explain the (\d+) (\d+) use')]
        need(again == got, 'the audits counted again')
        data = json.loads(read('int_1100_2026.json'))
        need(data['StatusName'] == 'Laid Over in Committee' and not data['PassedDate'].startswith('2'), 'the status of the bill')
        need(not any(h.get('Votes') or 'vote' in h['Action'].lower() for h in data['History']), 'a vote in the history')
        need([(h['Date'][:10], h['Action']) for h in data['History']] == [tuple(list(r.values())[:2]) for r in V[:-1]], 'the steps of the bill')
        print(len(Q), 'passages found in their papers,', len(S), 'words counted again in the bill, 1 against 17 counted again, no vote in the data.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, f = line.split('  ', 1)
        need(digest(ROOT/f) == a, f)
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
