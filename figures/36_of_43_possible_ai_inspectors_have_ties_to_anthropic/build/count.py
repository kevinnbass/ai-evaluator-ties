"""Check the law, the four bills, the ties of the 43, the quotations, the page, the papers and all image pixels."""
import argparse
import csv
import hashlib
import html
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent


def equal(a, b, what):
    if a != b:
        raise ValueError(f'{what}: {str(a)[:160]} / {str(b)[:160]}')


def rows(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check(args):
    B, G = rows('one_law_and_four_bills'), rows('the_43')
    equal([(r['day'], r['bill'].split(',')[0]) for r in B], [('2026-07-06', 'SB 315'), ('2026-12-03', 'A5864'), ('2026-12-07', 'SB 13'), ('2026-12-15', 'H.R. 11453'), ('2026-12-16', 'S. 6004')], 'the law and the bills')
    equal([r['status'] for r in B], ['law']+['bill']*4, 'one is law')
    equal(((date(2026, 12, 16)-date(2026, 12, 3)).days, (date(2026, 12, 7)-date(2026, 9, 9)).days), (13, 89), 'the days')
    six = ('Anthropic', 'Google', 'OpenAI', 'Meta', 'Nvidia', 'xAI')
    equal(tuple(sum(r[k].isdigit() for r in G) for k in six), (36, 36, 31, 31, 17, 12), 'the ties')
    equal((len(G), len({r['name'] for r in G}), Counter(r['type'] for r in G)), (43, 43, {'evaluator': 37, 'adjacent': 3, 'government': 3}), 'the 43')
    for r in G:
        equal(sum(r[k].isdigit() for k in six), int(r['how_many_of_the_six']), r['name'])
    equal(sorted(r['name'] for r in G if r['how_many_of_the_six'] == '0'), ['Capgemini Consulting', 'Nemesys Insights', 'TNO', 'Technopolis'], 'no tie found')
    c37 = [r for r in G if r['type'] == 'evaluator']
    equal((len(c37), sum(r['Anthropic'].isdigit() for r in c37), sum(r['Google'].isdigit() for r in c37)), (37, 30, 30), 'the 37 candidates')
    if args.papers:
        equal(len(re.findall('audit', (args.papers/'ny_s8828.txt').read_text(), re.I)), 0, 'New York has no audit')
    page, limits, alt = [(ROOT/x).read_text(encoding='utf-8') for x in ('README.md', 'LIMITS.md', 'ALT.txt')]
    equal(page.splitlines()[0], '# 36 of 43 possible AI inspectors have ties to Anthropic.', 'headline')
    equal((limits.startswith('# What this page does not show\n'), len(alt) < 1000, 'None of the four is law.' in page), (True,)*3, 'page, limits, alt')
    for r in rows_of(ROOT/'sources.tsv'):
        if r['address'].startswith('tables/'):
            equal(digest(ROOT/r['address']), r['sha256'], r['file'])
        elif args.papers and r['file']:
            equal(digest(args.papers/r['file']), r['sha256'], r['file'])
    if args.papers:
        read = lambda f: ' '.join(html.unescape(re.sub('<[^>]*>', ' ', (args.papers/f).read_text(encoding='utf-8', errors='replace'))).split())
        for f, w in (('il_act.txt', 'a large frontier developer shall annually retain a third party to perform an independent audit of compliance'), ('il_act.txt', 'if either the large frontier developer or the third party has a financial interest in the other party'), ('anthropic_2026_report.txt', 'worked with lawmakers to strengthen and pass California’s SB 53, New York’s RAISE Act, and Illinois’s SB 315.'), ('anthropic_2026_report.txt', 'beyond transparency to advocate for independent evaluation'),
                     ('cni.html', 'first-in-the-nation requirement for annual independent third-party audits'), ('cni.html', 'OpenAI and Anthropic both supported the bill'), ('newjersey_a5864.txt', 'INTRODUCED DECEMBER 3, 2026'), ('newjersey_a5864.txt', 'on or before January 1, 2028, retain a frontier examiner'), ('newjersey_a5864.txt', 'may require the large frontier developer to retain the original frontier examiner'),
                     ('newjersey_a5864.txt', 'be free of any financial, operational, or management dependence on any large frontier developer'), ('newjersey_a5864.txt', 'does not constitute financial dependence'), ('newjersey_a5864.txt', 'have a strong track record of performing activities'),
                     ('california_sb13.xml', 'A frontier developer shall enter into a written contract with an IVO'), ('california_sb13.xml', 'Compensation terms that ensure the IVO’s financial independence from the frontier developer'), ('california_sb13.xml', 'shall submit to ongoing oversight by an IVO'),
                     ('california_sb813.xml', 'Require any person, partnership, or corporation that develops, deploys, or operates an AI system or model to engage an IVO'),
                     ('119hr11453ih.htm', 'An accredited independent auditor shall audit and evaluate the adequacy of the testing and material findings.'), ('119hr11453ih.htm', 'financial independence, conflict controls'), ('119hr11453ih.htm', 'free of material conflicts of interest'),
                     ('hr9925.htm', 'a large frontier developer shall retain a third party to perform an independent audit of compliance'), ('119s5953is.htm', 'independent technical experts, auditors, or contractors'),
                     ('s6004_kelly.txt', 'The Under Secretary'), ('s6004_status.xml', '2026-12-16'), ('secureaiproject_bills.html', 'New Jersey A5864 Frontier AI Safety Act'), ('ev9-who-could-audit.html', '37 evaluator candidates, 3 adjacent, 3 government bodies'),
                     ('ev9-auditor-anthropic-money.html', '26 have documented money or in-kind support from Anthropic or one of these funders')):
            equal(w in read(f), True, f+': '+w)
        print('Papers match.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        equal((ROOT/link).is_file(), True, 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            equal(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, True, 'image '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, f = line.split('  ', 1)
        equal(digest(ROOT/f), h, f)
    print('One law, four bills, 43 possible inspectors, 36 with a tie to Anthropic.')
    print('Card, previews and manifest match.')
    print('count: PASS')


def rows_of(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, AttributeError) as exc:
        sys.exit('count: FAIL — '+str(exc))
