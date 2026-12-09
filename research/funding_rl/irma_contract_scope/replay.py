"""Irma documentary evidence audit. Read only the exact selected source."""
import hashlib,json,re,sys
from bisect import bisect_right
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

class Text(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True); self.bits=[]
    def handle_data(self,s): self.bits.append(s)
R=json.loads(Path('records.json').read_text())
b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()==R['gao_html_sha256']
doc=Text();doc.feed(b.decode())
text=' '.join(' '.join(doc.bits).split())
start='Hurricane Irma: Observations on Federal Contracting for Response and Recovery Efforts'
end='Hurricane Maria: Observations on Federal Contracting for Response and Recovery Efforts'
parts=[text[a:text.find(end,a)] for a in [m.start() for m in re.finditer(re.escape(start),text)]]
parts=[p for p in parts if 'for temporary power' in p and 'of approximately $459 million' in p]
assert len(parts)==1,len(parts)
frag=parts[0]
m=re.search(r'of approximately \$(\d+) million for temporary power, \$(\d+) million for temporary roofing, and \$(\d[\d,]+) for debris removal as of December 31, 2017',frag)
assert m
ag=re.search(r'obligated about \$(\d+) million on contracts to support response and recovery efforts related to Hurricane Irma',frag)
fema=re.search(r'FEMA reported obligations through its advance contracts of approximately \$(\d+) million, as of December 31, 2017',frag)
assert ag and fema
numbers=[int(ag[1])*10**6,int(fema[1])*10**6,int(m[1])*10**6,int(m[2])*10**6,int(m[3].replace(',',''))]
assert numbers==[n['usd_approx'] for n in R['reported_contract_obligations']]
scopes=[[row['id'],n,1+bisect_right([10**5,10**6,50*10**6,200*10**6,500*10**6],n)]
        for n,row in zip(numbers,R['reported_contract_obligations'],strict=True)]
def elapsed(a,b):return (date.fromisoformat(b)-date.fromisoformat(a)).days
cutoffs=('2017-10-03','2017-10-13','2017-10-14')
windows=[]
for day in cutoffs:
    naive=sum(x['as_of']<=day for x in R['jacksonville_counts'])
    document=naive if R['jacksonville_article_date']<=day else 0
    windows.append([day,naive,document,0])
assert R['recipient_time'] is None and R['signed_net_declaration_obligations']==[]
out={'counterfactual_contract_bands_if_mistyped':scopes,'documentary_only_allowance':windows,
     'first_asof_to_article_calendar_days':elapsed('2017-10-02',R['jacksonville_article_date']),
     'report_cutoff_to_publication_calendar_days':elapsed(R['data_cutoff'],R['gao_report_date']),
     'declaration_candidates_not_funding_joins':[x['ref'] for x in R['decl_links']],
     'matched_signed_net_obligation_rows':0}
print(json.dumps(out,sort_keys=True,indent=2))
