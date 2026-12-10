"""Verify inherited manuscript blocks and six independently pinned evidence rows."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1
from pathlib import Path
import csv
import json
import sys

HERE=Path(__file__).resolve().parent
raw=Path(sys.argv[1])


def csv_rows(filename, delim=','):
    with (raw/filename).open(newline='',encoding='utf-8') as f:
        return list(csv.DictReader(f,delimiter=delim))


def find(rows, **criteria):
    matches=[r for r in rows if all(r[k]==v for k,v in criteria.items())]
    assert len(matches)==1,criteria
    return matches[0]


def nodes(data):
    if isinstance(data,dict):
        if 't' in data:
            yield data
        for x in data.values():
            yield from nodes(x)
    elif isinstance(data,list):
        for x in data:
            yield from nodes(x)


def plain(block):
    return ' '.join(x['c'] for x in nodes(block) if x['t']=='Str')


def main():
    with (HERE/'EVIDENCE.tsv').open(newline='',encoding='utf-8') as f:
        manifest=list(csv.DictReader(f,delimiter='\t'))
    assert len(manifest)==6
    for entry in manifest:
        b=(raw/entry['local_name']).read_bytes()
        digest=sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
        assert digest==entry['git_blob'],entry['path']
    old,new=(json.loads(Path(x).read_text(encoding='utf-8')) for x in sys.argv[2:4])
    assert old['meta']==new['meta']
    i=0
    extra=[]
    for j,b in enumerate(new['blocks']):
        if j==1:
            assert 'Evidence units and validation revision,' in plain(b)
            assert 'Evidence admissibility revision,' in plain(old['blocks'][1])
            i+=1
        elif i<len(old['blocks']) and b==old['blocks'][i]:
            i+=1
        else:
            extra.append(b)
    assert i==len(old['blocks'])==598 and len(extra)==10
    assert [len([x for x in nodes(d) if x['t']=='Image']) for d in (old,new)]==[11,11]
    chapters=[plain(b) for b in new['blocks'] if b['t']=='Header' and plain(b).startswith('Chapter ')]
    assert [int(x.split()[1]) for x in chapters]==list(range(1,7))
    table=[b for b in extra if b['t']=='Table']
    assert len(table)==1 and 'T29.' in plain(table[0])
    proof=plain(table[0])
    row_links=[x['c'][-1][0] for x in nodes(table[0]) if x['t']=='Link']
    assert len(row_links)==6 and len(set(row_links))==6 and all('github.com/leonmarienga/ML-thesis/blob/' in x for x in row_links)
    rh=json.loads((raw/'RHODES.json').read_text(encoding='utf-8'))
    assert sum(1380<=p['acq_minutes']<=1500 for p in rh['pairs'])==8
    assert sum(p['from_delivery_minutes']<0 for p in rh['pairs'])==2
    assert rh['summary']['matching_any_24h_image_from_current_delivery']==[]
    assert 'All 8 adjacent' in proof and '0 matching image times' in proof
    al=[r for r in csv_rows('ALLOC.csv') if r['role']=='independent']
    values=[F(int(r['expected_min_fill_times_320']),320) for r in al]
    assert len(al)==21 and all(r['gap_times_320']=='0' for r in al)
    assert (min(values),max(values))==(F(1,2),F(3,4)) and '50% to 75%' in proof
    ga=csv_rows('GAO.csv')
    assert find(ga,location='printed_total')['mixed_scope_sum_kusd']=='558894'
    assert [find(ga,location='FL')[k+'_band_if_mistyped'] for k in ('dod','usace','mixed')]==['4','5','6']
    assert '$558.894M' in proof and 'band 4, 5 or 6' in proof
    ro=csv_rows('RUNOFF.csv')
    assert [find(ro,world=w,method='difference_only')['covered'] for w in ('beyond','changing','shifted_rates')]==['30','24','18']
    assert find(ro,world='shifted_rates',method='independent_wide')['covered']=='24'
    assert all(k in proof for k in ('30/30','24/30','18/30'))
    pa=csv_rows('PAGER.tsv','\t')
    assert len({r['event'] for r in pa})==3 and all(r['within_15min']=='0' for r in pa)
    assert [find(pa,event='us7000kufc',role=w)['pop_viii_plus'] for w in ('marked_release','at_60min','at_24h')]==['2956','1','119098']
    assert all(k in proof for k in ('2,956','1 at the 60-minute','119,098'))
    rq=csv_rows('RQ5.csv')
    assert [F(find(rq,world='heterogeneous',pairs=n,scenarios='1')['p_nonpositive']) for n in ('8','64')]==[F(1,2)]*2
    x=F(find(rq,world='heterogeneous',pairs='64',scenarios='64')['p_nonpositive'])
    assert f'{100*float(x):.2f}%'=='0.76%' and '0.76%' in proof
    kinds=Counter(x['t'] for b in extra for x in nodes(b))
    print(json.dumps(dict(inherited_blocks=597,author_line_replaced=1,new_blocks=10,
                          chapters=6,figures_unchanged=11,table_links=len(row_links),
                          evidence_objects=len(manifest),new_math=kinds['Math']),sort_keys=True))


if __name__=='__main__':
    main()
