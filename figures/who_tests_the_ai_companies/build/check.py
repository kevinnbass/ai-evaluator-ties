"""Checks the two tables of this page. With --pages FOLDER it looks for the words of every row in the saved pages S1.html, S2.html and so on."""
import csv,html,re,sys
from pathlib import Path
H=Path(__file__).resolve().parent.parent;L=lambda p:list(csv.DictReader(open(H/p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE));e=[];P=L('tables/posts.tsv');D=L('tables/the_office.tsv');S={r['source_id'] for r in L('sources.tsv')};t=(H/'README.md').read_text(encoding='utf-8')
for r in P:
    if r['from'] and r['to'][:len(r['from'])]<r['from'][:len(r['to'])]:e.append('dates of '+r['person']+', '+r['post'])
    if f"| {r['person']} | {r['post']} | {r['at']} | {r['from']} | {r['to']} |" not in t:e.append('README lacks '+r['person']+', '+r['post'])
for r in D:
    if f"| {r['date']} | {r['what']} |" not in t:e.append('README lacks '+r['what'])
if {r['source_id'] for r in P+D}-S:e.append('a source is missing')
g=[r for r in P if r['person']=='Paul Christiano' and r['to'].endswith('still')]
if {r['at'] for r in g}!={'the government office','OpenAI Foundation'}:e.append('the two posts that overlap')
if [r['date'] for r in D]!=sorted(r['date'] for r in D):e.append('the order of the dates')
if '--pages' in sys.argv:
    F=Path(sys.argv[sys.argv.index('--pages')+1]);N=lambda s:re.sub(r'\s+',' ',s.replace('\u2019',"'").replace('\u201c','"').replace('\u201d','"'))
    for r in P+D:
        q=N(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style|noscript|svg).*?</\1>',' ',(F/(r['source_id']+'.html')).read_text(encoding='utf-8',errors='replace')))))
        if N(r['words']) not in re.sub(r' ([,.;:?!)])',r'\1',q) and N(r['words']) not in q:e.append('not on the page '+r['source_id']+': '+r['words'][:50])
print('check: PASS' if not e else 'check: FAIL '+'; '.join(e));sys.exit(bool(e))
