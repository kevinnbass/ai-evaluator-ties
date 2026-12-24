"""Holds this page against its tables and papers.
python3 -IB build/count.py --check            everything on the page, from this folder alone
python3 -IB build/count.py --papers FOLDER    looks for every quotation in your own copies of the papers, known by their SHA-256"""
import hashlib,html,json,re,shutil,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pr=lambda t:hashlib.sha256(t.encode()).hexdigest()[:10]
sq=lambda t:re.sub(r'[^0-9a-z]','',t.lower().replace('\ufb01','fi').replace('\ufb02','fl'))
def page(p): return html.unescape(re.sub(r'<[^>]+>',' ',p.read_text(errors='replace')))
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text().rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells')
    return [dict(zip(L[0],r+['']*len(L[0]))) for r in L[1:]]
S=rows('sources.tsv'); A={s['source_id']:s['address'] for s in S}; H={s['source_id']:s['sha256_of_the_saved_file'] for s in S}
Q=rows('tables/quotations.tsv'); W={z['id']:z['words'] for z in Q}; QQ={z['id']:z for z in Q}
ID=json.loads('{"anthropic_list": "Q1", "apollo_list": "Q2", "diff_list": "Q3", "gray_list": "Q4", "halcyon_list": "Q5", "impact": "Q6", "about": "Q7", "seriesA": "Q8", "gz22": "Q9", "gz25": "Q10", "card_contract": "Q11", "card_advise": "Q12", "card_final": "Q13", "pbc": "Q14", "nonprofit": "Q15", "market": "Q16", "round": "Q17", "phil": "Q18", "mission": "Q19", "y2023": "Q20", "auto": "Q21", "impl": "Q22", "gray58": "Q23", "gray_hub": "Q24", "irr_money": "Q25", "irr_partner": "Q26", "seq_a": "Q27", "seqG": "Q28", "red_a": "Q29", "red_i": "Q30", "essay_test": "Q31", "essay_two": "Q32", "cofounder": "Q33", "p_idea": "Q34", "p_nonprofit": "Q35", "p_fee": "Q36", "p_anticipate": "Q37", "fig": "Q38", "investors": "Q39", "p_notall": "Q40", "p_own": "Q41", "p_vc": "Q42", "p_risk": "Q43", "p_note": "Q44", "old_startup": "Q45", "ax1": "Q46", "ax2": "Q47", "fw_req": "Q48", "fw_indep": "Q49", "fw_grow": "Q50", "fw_safe": "Q51", "pol_pay": "Q52", "pol_rep": "Q53", "ev3": "Q54", "impact_head": "Q55", "np": "Q56", "np_full": "Q57", "np_find": "Q58", "ceo": "Q59", "hob": "Q60", "rule": "Q61", "b_ed": "Q62", "b0": "Q63", "b2": "Q64", "b3": "Q65", "b4": "Q66", "f4": "Q67", "f3": "Q68"}'); PIECES=json.loads(r'''{"Q12": ["We believe that [the early Claude Opus 4 snapshot] is not sufficiently capable of causing catastrophic harms on rollouts where it is scheming. However, we find that, in situations where strategic deception is instrumentally useful, [the early Claude Opus 4 snapshot] ", "schemes and deceives at such high rates that we advise against deploying this model either internally or externally."], "Q35": ["AI developers are evolving from using entirely internal teams ", "to retaining the services of nonprofit alignment research groups such ", "as METR ", "and Apollo Research, ", "and consulting firms like Gryphon Scientific."], "Q37": ["Driven by the market opportunity created by licensing regimes, we anticipate that groups that are currently operating as nonprofit research entities would either gain significant new philanthropic funding (along the lines of the multimillion dollar levels of support OpenAI obtained when it was founded in 2015", ") to enable them to scale up organizationally to actively compete for business ", "or would incorporate as for-profit entities and seek investment capital as startups."], "Q41": ["We need to create private-sector opportunities for those currently working within technology companies—building AI systems and developing internal AI safety and oversight techniques—to establish their own businesses with a vision and mission to advance ", "our collective ability to ensure AI systems do not cause individual harm or society-wide disruption and that they do not fall into the hands of malicious users."]}''')
P=rows('tables/investors_and_testers.tsv'); DAYS=rows('tables/days.tsv'); AP=rows('tables/investors_in_apollo.tsv'); IM=rows('tables/impact_investments.tsv'); GZ=rows('tables/names_of_macroscopic.tsv'); FG=rows('tables/figure_3_from_top_to_bottom.tsv'); VS=rows('tables/versions_of_the_second_paper.tsv'); RW=rows('tables/rows_in_this_repository.tsv'); WI=rows('tables/the_word_investor.tsv')
NUM=['zero','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve']
def label(k):
    return dict(S1="the investor's list",S3='Anthropic',S6='Apollo Research',S7="Anthropic's system card",S8='Apollo Research',S9="Anthropic's system card",S11='Sequoia',S12='Anthropic',S13='Redpoint',S14='Irregular',S15='Anthropic',S30='the one for Claude Sonnet 4.5').get(k,k)
links=lambda t:', '.join(f'[{label(k)}]({A.get(k)})' for k in t.split())
def finding():
    return '\n'.join(f"| {z['investor']} | {z['in_anthropic']} ({links(z['in_anthropic_sources'])}) | {z['tester']} | {z['in_the_tester']} ({links(z['in_the_tester_sources'])}) | {z['test_of_claude']} ({links(z['test_sources'])}) |" for z in P)
def numbers():
    m=re.match(r'(\d+) investors .*; (\d+) company-type',W.get(ID['ev3'],'')); testers=list(dict.fromkeys(z['tester'] for z in P))
    return dict(finding=finding(),
        days='\n'.join(f"| {z['day_in_words']} | {z['what']} ([source]({QQ.get(z['quotation'],{}).get('address')})) |" for z in DAYS),
        impact='\n>\n'.join(f"> **{z['name']}** {z['words_on_the_page']}" for z in IM),
        names='\n'.join(f"| {z['day']} | {z['old_name']} | {z['new_name']} | {z['number_of_the_association']} | [{z['notice']}]({z['address']}) |" for z in GZ),
        fig='\n'.join(f"{z['number']}. \"{z['label']}\" ({z['what_is_drawn']})" for z in FG),
        n_apollo=NUM[len(AP)],n_list=NUM[len(IM)],n_fig=NUM[len(FG)],n_testers=NUM[len(testers)],n_old=NUM[sum(z['day'].startswith('2023-04') for z in VS)],
        ev_i=m[1] if m else '?',ev_o=m[2] if m else '?',n_quotes=str(len(Q)),n_sources=str(len(S)))
def fill(t):
    n=numbers(); t=re.sub(r'\{#(\w+)\}',lambda m:n[m[1]],t); t=re.sub(r'\{(Q\d+)\}',lambda m:W.get(m[1],'?'),t); return re.sub(r'\]\((S\d+)\)',lambda m:f']({A.get(m[1])})',t)
# --- the checks ---
if len(sys.argv)>2 and sys.argv[1]=='--papers':
    mine={sha(p):p for p in Path(sys.argv[2]).rglob('*') if p.is_file()}; n=0; no=[]; eye=[]; miss=[]; T={}
    def texts(p):
        if p not in T:
            if p.read_bytes()[:5]==b'%PDF-': T[p]=[subprocess.run(['pdftotext',*a,str(p),'-'],capture_output=True,text=True).stdout for a in ([],['-layout'])]
            else: T[p]=[page(p)]
        return T[p]
    if not shutil.which('pdftotext'): print('pdftotext is missing'); print('FAIL'); sys.exit(1)
    for z in Q:
        p=mine.get(z['sha256_of_the_saved_file'])
        if not p: no.append(z['id']); continue
        if z['how_it_was_read'].startswith('by eye'): eye.append(f"{z['id']} ({z['where']})"); continue
        w=PIECES.get(z['id'],[z['words']]); w=[y for x in w for y in (x.split(': ',1) if z['source_id']=='S1' else [x])]
        if all(any(sq(x) in sq(t) for t in texts(p)) for x in w): n+=1
        else: miss.append(z['id'])
    for v in VS:
        p=mine.get(v['sha256_of_the_saved_file'])
        if not p: no.append('version '+v['version']); continue
        t=sq(texts(p)[0]); got=[sq(x) in t for x in ('Apollo Research','venture capital','fee-based')]; print('version',v['version'],'of the second paper has Apollo Research, venture capital, fee-based:',got)
        if any(got)!=all(got) or all(got)!=(list(v.values())[2]=='yes') or sq('regulatory markets') not in t: miss.append('version '+v['version'])
    for v in WI:
        p=mine.get(v['sha256_of_the_saved_file'])
        if not p: no.append(v['paper']); continue
        t=texts(p)[0].lower(); print(v['paper'],'has investor, independent:',['investor' in t,'independent' in t])
        if 'investor' in t or 'independent' not in t: miss.append(v['paper'])
    print(f'{n} of {len(Q)} quotations found. A picture, read it by eye: {", ".join(eye) or "none"}. No copy of the paper: {", ".join(no) or "none"}. NOT FOUND: {", ".join(miss) or "none"}'); print('FAIL' if miss or not n else 'PASS'); sys.exit(bool(miss) or not n)
R=(O/'README.md').read_text().split('\n## Draw the card again\n')[0]; X=(O/'LIMITS.md').read_text()
# files
if (O/'SHA256SUMS').exists():
    SUM=dict(reversed(l.split('  ',1)) for l in (O/'SHA256SUMS').read_text().splitlines()); have={p.relative_to(O).as_posix() for p in O.rglob('*') if p.is_file()}-{'SHA256SUMS'}
    if set(SUM)!=have: bad('SHA256SUMS and the files: '+', '.join(sorted(set(SUM)^have)))
    for f in have&set(SUM):
        if sha(O/f)!=SUM[f]: bad('SHA256SUMS: '+f)
for p in O.rglob('*'):
    if p.is_file() and p.suffix not in ('.png','.pdf') and re.search('/(home|mnt|tmp)/',p.read_text(errors='ignore')): bad('a path of a computer in '+p.relative_to(O).as_posix())
# sources: short prints, so that a changed cell is seen also where the paper itself is not in this folder
if [s['source_id'] for s in S]!=[f'S{i}' for i in range(1,len(S)+1)] or [h[:10] for h in H.values()]!='53c89785f5 ff694ee21c 46194fa76c 2807749af0 8fc26f2a38 3e13c21f29 2c192534d9 71f4a0035d b0d59edc7a 55c7f9ca28 eb781c252b 385cb7841c a44b3e1b19 06b2b2c453 0307fbb48e 0eb9e9903b bf5ab26bf8 c2354e6aa4 d544817acf c86b4ff5e9 fc6117b03f 188237ed8e 74b0284cc0 62d35caed0 1679f0a618 e1f2373da1 c1eefdd770 897ca9aaf0 d3b414ca6c d5d1ce28fe 6abdd0157c 9bc98f8db7 1cb2203f39 48d4d98c57 1f2470dd14'.split(): bad('the ids or the SHA-256 of the sources')
if [pr('\t'.join((s['what'],s['address'],s['day_read']))) for s in S]!='d10468cc4a ab00f3403b cd054e1706 7f7409c72f 35bf8b1f59 094712b9e7 4ab84e8ab9 a8ad3810c6 15cc1f4a09 b3393ff68d 7bc3845522 8d989fa70f 211c6c9d16 6a281a144e 6efe0ee288 a1253d9858 41b8000f00 cd33d53743 ad06f47746 64ea945832 320ba4ac1a 57a9f37eb2 d9c600a742 013458f634 8a03b0a39b 8f996a9feb 8200217950 965b8da929 afbe14b2cf 932d498d54 10c245bf19 f513688f21 8cd33a5398 b61c8ed619 7fd9ea952a'.split(): bad('the name, address or day of a source')
FILES={'S4':'data/gazette_2022.json','S5':'data/gazette_2025.json'}
for s in S:
    f=s['file_in_data']
    if f!=FILES.get(s['source_id'],''): bad('the file of '+s['source_id'])
    elif f and sha(O/f)!=s['sha256_of_the_saved_file']: bad('sha256 of '+f)
    if not re.fullmatch('[0-9a-f]{64}',s['sha256_of_the_saved_file']): bad('sha256 of '+s['source_id'])
# quotations
if [z['id'] for z in Q]!=list(ID.values()): bad('the ids of the quotations')
for z,p,m in zip(Q,'779dd6fe3b 045714cfd3 730784c1f2 524d2234f9 f0cf6b219f cc62f69593 c665b83101 1c0edf1e95 de10e55111 422e84a86b 5d19c4ff8f 11d7c050f3 6be9aa06c8 b96ba8993f 852fb17686 45f4c1a411 2645a946c4 befda74a87 6893ac2767 5027ce3500 4d052d16a7 51677b9423 4e3351137c d251c0d92a b8fa056390 d7c8c4b3e0 b6041d60b6 a5683fd1c3 0a4359327a c37b37f004 38b55526b8 15dc8cdfa0 e0a6012499 9197cdb7e3 6615e2cbd4 fff0c08cf0 00cb5ed790 6cb37b80a4 7e6d382937 22af5eaf57 90f4fa8ffc 9b16d0cc78 4c0727101d c8cbe4da1c 92ce38150e 1646188667 b25bd90aef fc57353f73 e02e090403 573cd7fd27 82d2ce9b43 d529c800b9 02d1c69241 f2d169de90 05669be0ef 605f041383 70b1aed9ab f5814319f6 e121bcc485 7780ad2d5f b5c624eaa6 ac344c26e4 4dfc8ef9fd aa881d6007 7c4ed02434 20807de0e1 9f62d37a28 9c69c0f2f7'.split(),'8886beabca 8886beabca 8886beabca 8886beabca 8886beabca 8886beabca fd129ed365 7247be495a 7e40beff6f 51ec1b5836 c6d75578d7 c2a749c6ef f110789f25 cab6af2fd9 49b94026d3 49b94026d3 bffdaf7859 bffdaf7859 f03cb42d72 f03cb42d72 3c335ff45b c2df46317e 5bc2709aea d2e6a9c0ad bbd7cdd4f9 de9acb2a03 d42276e261 7a12a8261f ea77df7f95 815c0bb5e2 676e0cd68b 676e0cd68b 254f0b5925 6c69eb44f7 5638156ac6 cf4fbdd555 b19ea79f95 f2b21bcf42 4a3f7e3b3c b19ea79f95 2798d6bfd1 2026298479 f57a616e47 18a0bc5f85 c71c4453de cb748b0341 78e594f29b 8af162e18e 8af162e18e 74eb3e0725 74eb3e0725 05a0f72bb7 58c6bb4c6c 9bf1f77aca 68e07682bd 9f4bf98c08 9f4bf98c08 283e55f066 bffdaf7859 fcab7506d7 390cd85a6a baeeee1007 5eb58ef3ae f88e2148e7 fbc3251b7a 6d79c57cbd 39530998da db7851c151'.split()):
    if pr(z['words'])!=p: bad('changed words: '+z['id'])
    if pr('\t'.join((z['source_id'],z['day'],z['who'],z['where'])))!=m: bad('source, day, name or place of '+z['id'])
    if (z['address'],z['sha256_of_the_saved_file'])!=(A.get(z['source_id']),H.get(z['source_id'])): bad('address or sha256 of '+z['id'])
    if z['how_it_was_read']!=('by eye, the figure is a picture' if z['id']==ID['investors'] else 'by program and by eye'): bad('how it was read: '+z['id'])
    if z['id'] in PIECES and ''.join(PIECES[z['id']])!=z['words']: bad('the pieces of '+z['id'])
# the gazette, read again from the two notices in data/
want=[]
for s,q in (('S4','gz22'),('S5','gz25')):
    c=json.loads((O/FILES[s]).read_text())['content'][0]; t=c['content']['publicationText']; f=c['content']['commonsActual']['company']
    if W.get(ID[q],'?') not in t: bad('not in the gazette: '+q)
    if c['meta']['title']['en']!=f"Change {f['name']}, Basel, new {t.split('Name neu: ')[1].split('.')[0]}": bad('the title of the notice '+s)
    want.append([c['meta']['publicationNumber'],c['meta']['publicationDate'][:10],f['uid'],f['name'],t.split('Name neu: ')[1].split('.')[0],A[s]])
if [list(z.values()) for z in GZ]!=want or want[0][2]!=want[1][2] or want[0][4]!=want[1][3] or want[0][3] not in W.get(ID['seriesA'],'') or want[1][4]!=P[0]['investor']: bad('the names of the association')
# the ten names, the list of five, the figure, the versions, the rows
r=W.get(ID['round'],''); m=re.search(r'round led by (.*?) with further investments from (.*?)\. The',r)
if not m or [list(z.values()) for z in AP]!=[[str(i),n,'yes' if i==1 else 'no'] for i,n in enumerate([m[1]]+re.split(r', and |, ',m[2]),1)] or P[0]['investor'] not in [z['name'] for z in AP]: bad('the investors in Apollo Research')
if [list(z.values()) for z in IM]!=[[str(i),*W.get(f'Q{i}','?: ?').split(': ',1),f'Q{i}'] for i in range(1,6)]: bad('the list of impact investments')
if [tuple(z.values()) for z in FG]!=[('1', 'Legislative authorization', 'arrow from a building with a dome and a flag to the experts'), ('2', 'Bioweapons experts', 'a person with stars'), ('3', 'Safety metrics + principles', 'a paper with a shield'), ('4', 'Licensing & oversight', 'arrow down to the providers'), ('5', 'Data and licensing compliance proofs', 'arrow up from the providers'), ('6', 'Investors', 'a figure with a bag of money, on the right, and an arrow to the providers'), ('7', 'Competing licensed red-teaming providers', 'three badges'), ('8', 'Fee-based red-teaming services', 'arrows down to the developers'), ('9', 'Frontier model developers', 'six robots')] or W.get(ID['investors']) not in [z['label'] for z in FG]: bad('the figure')
a=W.get(ID['ax2'],''); MON={'Apr':'04','Feb':'02'}
if [(z['version'],z['day'],list(z.values())[2]) for z in VS]!=[('1','2023-04-11','no'),('2','2023-04-12','no'),('3','2023-04-13','no'),('4','2023-04-25','no'),('5','2026-02-03','yes')] or [(z['address'],z['sha256_of_the_saved_file']) for z in VS]!=[(A.get(k),H.get(k)) for k in ('S26','S27','S28','S29','S18')]: bad('the versions of the second paper')
if re.findall(r'(\d+) (\w{3}) (\d{4})',a)!=[('11','Apr','2023'),('3','Feb','2026')]: bad('the days at arXiv')
if [tuple(z.values()) for z in RW]!=[(*k,A.get(k[2])) for k in [('WEQ438', 'equity_edges', 'S1'), ('WEQ562', 'equity_edges', 'S3'), ('WEQ296', 'equity_edges', 'S6'), ('WEQ291', 'equity_edges', 'S14'), ('WEQ325', 'equity_edges', 'S11'), ('WEQ687', 'equity_edges', 'S12'), ('WEQ231', 'equity_edges', 'S13'), ('WEQ209', 'equity_edges', 'S16'), ('WLB0384', 'lab_engagements', 'S7'), ('WLB0066', 'lab_engagements', 'S8'), ('WLB0420', 'lab_engagements', 'S9'), ('WLB2572', 'lab_engagements', 'S10'), ('WLB0032', 'lab_engagements', 'S15')]]: bad('the rows in this repository')
if [tuple(z.values()) for z in WI]!=[(s,p,'no','yes',A.get(s),H.get(s)) for s,p in (('S22',"Anthropic's Advanced AI Framework, June 2026"),('S32',"Anthropic's draft bill, September 29, 2026"),('S33','FRONTIER Act, H.R. 9925, July 23, 2026'))]: bad('the word investor')
# the finding and the days
if [pr('\t'.join(z.values())) for z in P+DAYS]!='eb8404c0fd bee26bb4fe f6ed5a0aa6 7f7b254925 7ad487c265 d27d9b5ae7 2ea80d2b51 eeb3252f11 16b8a7222b 3167310532 9be23d0f07 79a38131f7 b922ad7b2a 4444830932 6a4fbd642f f15037f243 f9cc964b6a'.split(): bad('a cell of investors_and_testers.tsv or days.tsv')
MN='January February March April May June July August September October November December'.split()
def words(d):
    p=d.split('-')
    if p[1]=='winter': return 'Winter '+p[0]
    return f'{MN[int(p[1])-1]} '+(f'{int(p[2])}, ' if len(p)>2 else '')+p[0]
for z in DAYS:
    if QQ.get(z['quotation'],{}).get('day')!=z['day'] or words(z['day'])!=z['day_in_words']: bad('a day without its quotation: '+z['day_in_words'])
if [z['day'][:4] for z in DAYS]!=sorted(z['day'][:4] for z in DAYS) or len(DAYS)!=13: bad('the order of the days')
for z in P:
    for t,s,q in (('in_anthropic','in_anthropic_sources','in_anthropic_quotations'),('in_the_tester','in_the_tester_sources','in_the_tester_quotations'),('test_of_claude','test_sources','test_quotations')):
        if {QQ.get(k,{}).get('source_id') for k in z[q].split()}!=set(z[s].split()): bad('a cell without its quotation: '+z['investor']+', '+t)
        ok={words(QQ[k]['day']) for k in z[q].split() if k in QQ and QQ[k]['day'][:2]=='20'}
        for d in re.findall(r'(?:%s)(?: \d+,)? \d{4}'%'|'.join(MN),z[t]):
            if d not in ok: bad('a day that no quotation has: '+d)
    if z['investor'].split()[0] not in ' '.join(W.get(k,'')+QQ.get(k,{}).get('who','') for k in (z['in_the_tester_quotations']+' '+z['in_anthropic_quotations']).split()) or z['tester'] not in ' '.join(W.get(k,'')+QQ.get(k,{}).get('who','') for k in z['test_quotations'].split()): bad('a name that no quotation has')
# the two texts, written again from their templates, the tables and the quotations
tr,tl=(O/'build/README.template').read_text(),(O/'build/LIMITS.template').read_text()
g=R.split('\n'); 
if len(g[0])>232: bad('the first line is too long')
if g[2]!='PICTURE_LINE_HERE' and not re.fullmatch(r'!\[[^\]]+\]\(CARD\.png\)',g[2]): bad('the picture line')
g[2]='PICTURE_LINE_HERE'
for n,got,w in (('README',g,fill(tr).split('\n')),('LIMITS',X.split('\n'),fill(tl).split('\n'))):
    while got and not got[-1]: got=got[:-1]
    while w and not w[-1]: w=w[:-1]
    if len(got)!=len(w): bad(f'{n}: {len(got)} lines and not {len(w)}')
    for i,(x,y) in enumerate(zip(got,w),1):
        if x!=y: bad(f'{n} line {i}: {x[:160]}')
# every quotation in the two texts stands in the table, every link leads somewhere
whole=list(W.values())+[z['label'] for z in FG]+[z['words_on_the_page'] for z in IM]+['regulatory markets']+[s['what'] for s in S]
for t in (R,X):
    for l in t.split('\n'):
        if l.startswith('> ') and not l.startswith('> **'):
            if l[2:] not in whole: bad('a passage that is in no table: '+l[:80])
        elif not l.startswith('> '):
            for w in whole:
                if '"' in w: l=l.replace(w,'')
            for x in re.findall(r'"([^"]+)"',l):
                if not any(x.rstrip('.,') in w for w in whole) and x!='Impact Investments': bad('a passage that is in no table: '+x[:80])
    for m in re.findall(r'\]\(([^)]+)\)',t):
        if m.startswith('https:'):
            if m not in A.values(): bad('an address that is in no table: '+m)
        elif m!='CARD.png' and not (O/m).exists(): bad('a link to nothing: '+m)
print('\n'.join('WRONG '+f for f in F) if F else f'{len(P)} pairs of investor and tester, {len(AP)} investors in Apollo Research, {len(IM)} names on the list, {len(DAYS)} days, {len(Q)} quotations, {len(S)} sources'); print('FAIL' if F else 'PASS'); sys.exit(bool(F))
