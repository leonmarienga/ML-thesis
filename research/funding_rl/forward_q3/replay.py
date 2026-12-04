"""Rebuild strictly projected FY2026 calendar-Q3 declaration frame."""
from collections import Counter
from datetime import date,datetime,timedelta,timezone
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import csv
import gzip
import json
import sys

P=Path(__file__).resolve().parent
KEYS=('disasterNumber','femaDeclarationString','state','fyDeclared','declarationType',
      'declarationDate','incidentType','declarationTitle','incidentBeginDate','incidentEndDate')
FILTER="fyDeclared eq 2026 and declarationType eq 'DR' and declarationDate ge 2026-07-01T00:00:00Z and declarationDate lt 2026-10-01T00:00:00Z"
START,STOP=date(2026,7,1),date(2026,10,1)

def utc(v):
    if type(v) is int:
        d=datetime(1970,1,1,tzinfo=timezone.utc)+timedelta(milliseconds=v)
    else:
        d=datetime.fromisoformat(v)
    if d.utcoffset()!=timedelta():
        raise ValueError('UTC required')
    return d

def normalize(r):
    if set(r)!=set(KEYS):
        raise ValueError('unexpected fields')
    n,key,state,fy,typ,decl,kind,title,begin,end=(r[k] for k in KEYS)
    if type(n) is not int or type(fy) is not int or fy!=2026 or typ!='DR' or key!=f'DR-{n}-{state}':
        raise ValueError('not in authorized frame')
    when,a=utc(decl),utc(begin)
    b=utc(end) if end is not None else None
    if not START<=when.date()<STOP or a>when or (b and b<a):
        raise ValueError('bad declaration or incident dates')
    return n,key,state,when,kind,title,a,b

def capture(name):
    expected=dict(reversed(line.split()) for line in (P/'CAPTURE_SHA256.txt').read_text().splitlines())
    b=gzip.decompress((P/(name+'.json.gz')).read_bytes())
    if sha256(b).hexdigest()!=expected[name+'.json']:
        raise ValueError('bad capture digest')
    return json.loads(b)

def capture_rows():
    j,gis=capture('openfema_full'),capture('gis')
    r,meta=j['DisasterDeclarationsSummaries'],j['metadata']
    if tuple(x.strip() for x in meta['select'].split(','))!=KEYS or meta['filter']!=FILTER or meta['skip']!=0 or not 0<len(r)==meta['count']<meta['top']:
        raise ValueError('wrong cohort or incomplete source')
    if gis.get('exceededTransferLimit') or 'error' in gis:
        raise ValueError('incomplete GIS representation')
    c=Counter(map(normalize,r))
    g=[normalize(row['attributes']) for row in gis['features']]
    if len(c)!=len({r[0] for r in c}) or len(g)!=len({r[0] for r in g}):
        raise ValueError('repeated declaration conflict')
    return c, {r[1]:r for r in g}

def main():
    rows, gis = capture_rows()
    primary = {row[1]:row for row in rows}
    if set(gis)-set(primary):
        raise ValueError('unexpected corroborating-only IDs')
    disagreement = [k for k,r in primary.items() if gis.get(k)!=r]
    if disagreement and sys.argv[1:] != ['--provisional']:
        raise SystemExit('strict cross-source gate failed: '+', '.join(sorted(disagreement)))
    claims={r['declaration']:r['conservative_purge_group'] for r in csv.DictReader((P/'PURGE_GROUPS.tsv').open(),delimiter='\t')}
    if not set(claims)<={r[1] for r in rows}:
        raise ValueError('invalid grouping key')
    out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    out.writerow('declaration jurisdiction declared_utc_date incident_begin_utc_date incident_end_utc_date incident_type title source_area_rows outcome_access review_clock maturity_floor_first_later_day conservative_purge_group cross_representation_status gis_incident_end_utc_date'.split())
    for k,m in sorted(rows.items()):
        _,key,state,decl,kind,title,begin,end=k
        dd=decl.date()
        out.writerow((key,state,dd,begin.date(),end.date() if end else '',kind,title,m,
                      'UNOPENED','UNVERIFIED',dd.replace(year=dd.year+3)+timedelta(days=91),claims.get(key,'UNADJUDICATED'),
                      'GIS_MISSING' if key not in gis else 'GIS_DIFFERS' if gis[key]!=k else 'MATCHED',
                      gis[key][7].date() if key in gis and gis[key][7] else ''))

if __name__=='__main__':
    main()
