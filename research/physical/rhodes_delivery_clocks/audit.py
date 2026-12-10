"""Check the published Rhodes edition/clock and vector linkage, no forecast scoring."""
import csv,hashlib,io,json,struct,sys
from datetime import datetime as D
from pathlib import Path
from zipfile import ZipFile

def sha(b): return hashlib.sha256(b).hexdigest()

def dbf(d):
    n,h,w=struct.unpack_from('<IHH',d,4)
    fs=[(d[p:p+11].split(b'\0')[0].decode(),d[p+16]) for p in range(32,h-1,32)]
    assert h==33+32*len(fs) and w==1+sum(ln for _,ln in fs)
    for i in range(n):
        c=h+i*w
        assert d[c:c+1]==b' '
        c+=1
        x={}
        for k,l in fs:
            x[k]=d[c:c+l].decode('latin1').strip()
            c+=l
        yield x

def config(root):
    manifest={p:code for code,p in (l.split(maxsplit=1) for l in (root/'MANIFEST.txt').read_text().splitlines())}
    def read(name):
        b=(root/name).read_bytes()
        if sha(b)!=manifest[name]: raise ValueError('input checksum mismatch: '+name)
        return b
    return manifest,read

def main(root):
    manifest,read=config(root)
    a,=json.loads(read('rhodes-api.json'))['results']
    assert a['code']=='EMSR675' and len(a['aois'])==1
    sal,=a['aois']
    p=sorted((x for x in sal['products'] if x['type']=='DEL'),key=lambda x:x['monitoringNumber'])
    assert len(sal['products'])==11 and [x['monitoringNumber'] for x in p]==list(range(9))
    obs=[]
    for n,e in enumerate(p):
        image,=e['images']
        layer,=[x for x in e['layers'] if '_observedeventa_' in x['name'].lower()]
        public=json.loads(read(f'maps/{n:02d}.json'))
        note=e['version']
        line=dict(n=n,version=note['number'],image_time=image['acquisitionTime'],
             sensor=image['sensorName'],image_filename=image['fileName'],
             expected=e['expectedDelivery'],delivery=note['deliveryTime'],revision_note=note['reason'],
             vector_url=layer['json'],zip_url=e['downloadPath'])
        with ZipFile(io.BytesIO(read(f'archives/{n}.zip'))) as z:
            assert z.testzip() is None
            names=z.namelist()
            target=lambda flag:next(i for i in names if flag in i.rsplit('/',1)[-1] and i.endswith(('.dbf' if flag=='_source_' else '.json')))
            vector=json.loads(z.read(target('_observedEventA_')))
            aoi=json.loads(z.read(target('_areaOfInterestA_')))
            source={row['src_id']:row for row in dbf(z.read(target('_source_')))}
            pairs=lambda v:sorted((x['properties']['dmg_src_id'],x['properties']['area']) for x in v['features'] if x['properties']['notation']=='Burnt area')
            pairs_zip,pairs_public=pairs(vector),pairs(public)
            assert pairs_zip==pairs_public and len(pairs_zip)==len(vector['features'])==len(public['features'])
            links=sorted({l for l,_ in pairs_zip})
            found=[source.get(str(l)) for l in links]
            line.update(features=len(pairs_zip),aoi_count=len(aoi['features']),reported_ha=e['stats']['Burnt area']['None']['total'],
                        vector_ha=sum(v for _,v in pairs_zip),source_ids=links,linked_sources=found)
            assert abs(line['vector_ha']-line['reported_ha'])<=.05
            # Source IDs stay local to a specific product package, never joined across dates.
            line['source_clock_match']=all(s and s['eventphase']=='Post-event'
               and D.strptime(s['src_date']+' '+s['source_tm'],'%d/%m/%Y T%H:%M:%SZ') == D.fromisoformat(line['image_time'])
               for s in found)
        obs.append(line)
    delta=lambda a,b:int((D.fromisoformat(b)-D.fromisoformat(a)).total_seconds()/60)
    pairs=[]
    for l,r in zip(obs,obs[1:]):
        pairs.append(dict(anchor=l['n'],target=r['n'],acq_minutes=delta(l['image_time'],r['image_time']),
                 from_expected_minutes=delta(l['expected'],r['image_time']),from_delivery_minutes=delta(l['delivery'],r['image_time'])))
    summary=dict(
        redelivered=[x['n'] for x in obs if x['version']>1],
        geometry_linked_post_clocks=[x['n'] for x in obs if x['source_clock_match']],
        apparent_24h_imagery_pairs=sum(abs(x['acq_minutes']-1440)<=60 for x in pairs),
        veto_if_exact_current_edition_required=sum(x['from_delivery_minutes']<0 for x in pairs),
        expected_clock_would_admit_all=sum(x['from_expected_minutes']>=0 for x in pairs),
        matching_any_24h_image_from_current_delivery=[(l['n'],r['n']) for l in obs for r in obs if abs(delta(l['delivery'],r['image_time'])-1440)<=60])
    if not len(manifest)==19: raise ValueError('wrong inventory')
    print(json.dumps(dict(activation='EMSR675',episode_count=1,records=obs,pairs=pairs,summary=summary),sort_keys=True,indent=2))

if __name__=='__main__': main(Path(sys.argv[1]))
