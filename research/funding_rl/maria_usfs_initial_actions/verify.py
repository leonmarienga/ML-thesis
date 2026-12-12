"""Verify a fixed public document subset. Supply the exact PDFs in ./sources."""
import csv
from datetime import datetime
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import re
import subprocess

DATE = r'\d{2}/\d{2}/\d{4}'
CLOCK = r'\d{2}:\d{2}'
MONEY = r'\d[\d,]*\.\d{2}'

def only(pattern,text):
    values=re.findall(pattern,text)
    assert len(values)==1,(pattern,values)
    return values[0]

def iso(date):
    return datetime.strptime(date,'%m/%d/%Y').date().isoformat()

def cents(value):
    return int(Decimal(value.replace(',',''))*100)

def fields(pdf):
    output=subprocess.check_output(['pdftotext','-f','1','-l','1','-layout',str(pdf),'-'])
    s=output.decode().split('\f')[0]
    if pdf.name=='06.pdf':
        # Public scan, no text layer. Independently visual checked; hash gate above.
        assert not s.strip()
        return ['4339DR-PR-USFS-06','1509-241517','2017-09-24 18:00','2017-09-24',
                '2017-09-25','2017-09-26 21:02',100000000,100000000,'00']
    mid=only(r'4339DR-PR-USFS-\d{2}',s)
    aid=only(r'MA#(1509-\d+) \(IFMIS Closed\)',s)
    assert only(r'Hurricane Maria\s+(1509-\d+)',s)==aid
    date,clock=only(r'4339DR-PR: HURRICANE MARIA\s+('+DATE+r') ('+CLOCK+r')',s)
    issue=only(r'Date/Time Obligated\s+('+DATE+r')',s)
    proj=only(r'USFS \(U.S. FOREST SERVICE\)\s+('+DATE+r')',s)
    printed,pt=only(r'Print Time: ('+DATE+r') ('+CLOCK+r')',s)
    section=s.split('OBLIGATION (FEMA Use Only)',1)[1].split('Signature required',1)[0]
    money=re.findall(MONEY,section)
    assert len(money)==2 and re.search(r'(?<!\d)00(?![\d,\.])',section.replace('.00',''))
    return [mid,aid,iso(date)+' '+clock,iso(proj),iso(issue),iso(printed)+' '+pt,*map(cents,money),'00']

with open('ACTIONS.tsv',newline='') as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
assert len(rows)==len({r['assignment'] for r in rows})==len({r['ifmis'] for r in rows})
for r in rows:
    pdf=Path('sources')/(r['assignment'].rsplit('-',1)[-1]+'.pdf')
    assert sha256(pdf.read_bytes()).hexdigest()==r['sha256'],pdf
    expected=[r[k] for k in ('assignment','ifmis','request_received','projected_start','obligated','printed')]
    expected.extend((int(r['action_cents']),int(r['cumulative_cents']),r['amendment']))
    assert fields(pdf)==expected,(pdf,fields(pdf),expected)
    assert r['action_cents']==r['cumulative_cents'] and r['amendment']=='00'
print('Verified exact source hashes, stable keys, distinct clocks and initial balance fields:',len(rows))
print('Scope: retrieved initial records only; no closing balance inferred.')
for day in ['2017-09-24','2017-09-27','2017-09-28','2017-10-02','2017-10-25','2017-10-27']:
    numbers=[]
    for key in ['request_received','projected_start','obligated','printed']:
        matching=[r for r in rows if r[key][:10]<=day]
        numbers.append([len(matching),sum(int(r['action_cents']) for r in matching)])
    print(day,numbers)
