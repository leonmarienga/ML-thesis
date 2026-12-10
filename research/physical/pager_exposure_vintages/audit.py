"""Plan or reduce exact USGS PAGER exposures, not the outcome/loss estimates."""
import csv
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import sys
from urllib.parse import urlparse

IDS=('us2000ar20','us6000f65h','us7000kufc')
URL="https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&eventid={}&producttype=losspager&includesuperseded=true"
ROOT=Path(sys.argv[1])
MODE=sys.argv[2]


def read(filename):
    data=(ROOT/filename).read_bytes()
    return json.loads(data),len(data),sha256(data).hexdigest()


def main():
    provenance=[]
    selected=[]
    unique={}
    for id in IDS:
        name=id+'.json'
        d,n,digest=read(name)
        provenance.append([name,URL.format(id),n,digest])
        p=d['properties']
        assert d['type']=='Feature' and d['id']==id and id in p['ids'].split(',')
        t=p['time']
        rows=sorted(p['products']['losspager'],key=lambda x:x['updateTime'])
        assert all(x['status']=='UPDATE' and x['type']=='losspager' for x in rows)
        assert {(x['source'],x['code']) for x in rows}=={('us',id)}
        assert len({x['updateTime'] for x in rows})==len(rows)
        assert all(x['updateTime'] > t for x in rows)
        eligible=lambda mins:[x for x in rows if x['updateTime']<=t+60000*mins]
        marks=[x for x in rows if x['properties'].get('release')=='true']
        assert len(marks)==1
        e60,e1440=eligible(60),eligible(1440)
        assert e60 and e1440
        picks=(('first_archived',rows[0]),('marked_release',marks[0]),('at_60min',e60[-1]),
               ('at_24h',e1440[-1]),('latest_archive',rows[-1]))
        for role,x in picks:
            clock=x['updateTime']
            a=x['contents']['json/exposures.json']
            url=a['url']
            assert urlparse(url).netloc=='earthquake.usgs.gov'
            assert f'/product/losspager/{id}/us/{clock}/' in url
            file=f'{id}-{clock}.json'
            unique[file]=(url,a['length'])
            selected.append((id,role,t,len(rows),len(eligible(15)),x,file))
    writer=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    if MODE=='plan':
        writer.writerows((file,url) for file,(url,_) in unique.items())
        return
    assert MODE in ('manifest','ledger')
    cache={}
    for file,(url,length) in unique.items():
        body,n,digest=read(file)
        assert length==n
        provenance.append([file,url,n,digest])
        p=body['population_exposure']
        mmi=p['mmi']
        assert mmi==list(range(1,11))
        aggregate=p['aggregated_exposure']
        countries={c['country_code']:c['exposure'] for c in p['country_exposures']}
        assert len(countries)==len(p['country_exposures'])
        for x in [aggregate,*countries.values()]:
            assert len(x)==len(mmi) and all(type(a) is int and a>=0 for a in x)
        residual=[a-sum(c[j] for c in countries.values()) for j,a in enumerate(aggregate)]
        cache[file]=(aggregate,residual,len(countries))
    if MODE=='manifest':
        writer.writerow(['filename','url','bytes','sha256'])
        writer.writerows(provenance)
        return
    writer.writerow(['event','role','origin_ms','edition_ms','archive_editions','within_15min','released_flag',
                     'encoded_alert','country_rows','sum_residual','max_abs_bin_residual',
                     *(f'mmi_{i}' for i in range(1,11)),'pop_vii_plus','pop_viii_plus'])
    for id,role,t,n,n15,x,file in selected:
        a,r,k=cache[file]
        writer.writerow([id,role,t,x['updateTime'],n,n15,x['properties'].get('release',''),
                         x['properties'].get('alertlevel',''),k,sum(r),max(map(abs,r)),*a,sum(a[6:]),sum(a[7:])])


if __name__=='__main__':
    main()
