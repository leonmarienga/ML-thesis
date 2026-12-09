"""Read source linkage and current archive edition evidence. Python stdlib."""
import hashlib, json, re, struct, subprocess
from pathlib import Path
from zipfile import ZipFile

def dbf(data):
    n,h,w=struct.unpack_from('<IHH',data,4)
    fields=[(data[p:p+11].split(b'\0',1)[0].decode(),data[p+16]) for p in range(32,h-1,32)]
    assert h==33+len(fields)*32 and 1+sum(v for _,v in fields)==w
    for i in range(n):
        off=h+i*w
        assert data[off:off+1]==b' '
        off+=1
        row={}
        for k,l in fields:
            row[k]=data[off:off+l].decode('latin1').strip()
            off+=l
        yield row

def read(root):
    html=(root/'index.html').read_text()
    manifest={p:sha for sha,p in map(str.split,(root/'publisher-sha256.txt').read_text().splitlines())}
    assert len(manifest)==8
    for p,sha in manifest.items():
        if hashlib.sha256((root/p).read_bytes()).hexdigest()!=sha:
            raise ValueError(f'unexpected input hash: {p}')
    entries={}
    for card in re.split('<h5 class="card-title">',html):
        t=re.search(r'Delivery: ([- :0-9]+)',card)
        if not t: continue
        links=re.findall(r'https://[^"\s]+/(EMSR605_AOI01_[^"\s]+?(?:\.pdf|_vector\.zip))"',card)
        if len(links)!=2: continue
        pdf,arc=links
        assert pdf.endswith('.pdf') and arc.endswith('_vector.zip')
        raw=subprocess.check_output(['pdftotext','-raw',root/pdf,'-'],text=True)
        layout=subprocess.check_output(['pdftotext','-layout',root/pdf,'-'],text=True)
        post,gsd=re.search(r'Post-event image:.*?acquired on\s*(\d\d/\d\d/\d{4} at \d\d:\d\d UTC), GSD ([0-9.]+) m',raw,re.S).groups()
        cover=re.search(r'Event\s+(\d+/\d+/\d+ \d+:\d+)\s+Situation as of\s+(\d+/\d+/\d+ \d+:\d+)',layout).groups()
        active,prod=re.search(r'Activation\s+(\d+/\d+/\d+ \d+:\d+)\s+Map production\s+(\d+/\d+/\d+)',layout).groups()
        out=dict(pdf=pdf,vector=arc,delivery_catalog=t[1],image_utc=post,gsd_m=float(gsd),map_event_utc=cover[0],map_situation_utc=cover[1],map_activation_utc=active,map_production_date=prod)
        if '_DEL_' in arc:
            with ZipFile(root/arc) as z:
                assert z.testzip() is None
                get=lambda pattern: z.read(next(n for n in z.namelist() if n.endswith(pattern)))
                sources={r['src_id']:r for r in dbf(get('_source_r1_v1.dbf'))}
                footprint=json.loads(get('_imageFootprintA_r1_v1.json'))
                event=json.loads(get('_observedEventA_r1_v1.json'))
                aoi=json.loads(get('_areaOfInterestA_r1_v1.json'))
                assert len(event['features'])==len(aoi['features'])==1
                attr=event['features'][0]['properties']
                k=str(attr['dmg_src_id'])
                linked=sources.get(k)
                r=re.search(r'^[ ]*Burnt area\s+ha\s+([\d ]+\.\d+)',layout,re.M)
                if not r: raise ValueError(pdf)
                value=float(r[1].replace(' ',''))
                assert abs(value-attr['area'])<=0.05
                out.update(map_area_ha=value,vector_attribute_area_ha=attr['area'],event_source_id=k,source_rows=len(sources),source_post_match=linked,source_pre_2=sources['2'],coverage_categories=[f['properties'] for f in footprint['features']],aoi=aoi['features'][0]['properties'])
        entries[arc]=out
    assert len(entries)==4
    return [entries[k] for k in sorted(entries)]
if __name__=='__main__':
    import sys
    print(json.dumps(read(Path(sys.argv[1])),sort_keys=True,indent=2))
