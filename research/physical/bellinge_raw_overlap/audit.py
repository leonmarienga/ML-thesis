"""Return aggregated archived support; not a fit or a decision-time reconstruction."""
from collections import Counter
from datetime import datetime as D, timedelta
from hashlib import sha256
import json, math, re, struct, sys, zlib
from pathlib import Path
from zipfile import ZipFile
from zoneinfo import ZoneInfo

root=Path(sys.argv[1])
mask_out=Path(sys.argv[2]) if len(sys.argv)>2 else None
years=(2016,2017,2019)
blocks={y:(D(y,5,1),D(y,9,1)) for y in years}
rows={y:Counter() for y in years}
bases={y:Counter() for y in years}
states={y:Counter() for y in years}
levels={y:set() for y in years}
first={y:{} for y in years}
duplicate_days={y:set() for y in years}
tz=ZoneInfo('Europe/Copenhagen')
for y,(a,b) in blocks.items():
    assert all((a+timedelta(days=d)).replace(tzinfo=tz).utcoffset()==timedelta(hours=2) for d in range((b-a).days+1))
tag=b'G71F05R-D1-W1-BL2_M2-PV-SMO'
ranges=(49801737,78453092,773143712)
def lines():
    name=root/'range.raw'
    assert name.stat().st_size==ranges[1]-ranges[0]+1
    parser=zlib.decompressobj(-15);tot=crc=0;rest=b''
    h=sha256()
    with name.open('rb') as f:
        head=f.read(30); assert head[:4]==b'PK\x03\x04'
        assert struct.unpack_from('<H',head,8)==(8,)
        n,x=struct.unpack_from('<HH',head,26);extra=f.read(n+x)
        assert extra[:n]==b'2_raw_data/data-pG71F05R-D1-W1-BL2_M2-PV-SMO.txt'
        h.update(head+extra)
        for chunk in iter(lambda:f.read(128*1024),b''):
            h.update(chunk)
            plain=parser.decompress(chunk)
            crc=zlib.crc32(plain,crc);tot+=len(plain)
            buf=(rest+plain).split(b'\n')
            rest=buf.pop()
            yield from buf
    assert parser.eof and not parser.unused_data and not parser.unconsumed_tail
    assert not rest.strip()
    assert tot==398213202 and crc==0x8ede91c2
    raw.update(compressed_range_bytes=name.stat().st_size,uncompressed_bytes=tot,crc32=f'{crc:08x}',sha256=h.hexdigest())
raw={}
ls=lines();assert [x.strip() for x in next(ls).split(b';')]==[b'PNT_NAME',b'TIME',b'VALUE',b'BASE',b'STATE']
num_lines=0
for n in ls:
    if not n.strip(): continue
    num_lines+=1
    tag2,stamp,value,base,state=n.split(b';')
    assert tag2.strip()==tag
    stamp=stamp.strip();y=int(stamp[:4])
    if y not in years or not b'.04.30'<=stamp[4:10]<=b'.09.01':continue
    dt=D.fromisoformat(stamp.decode().replace('.','-'))-timedelta(hours=2)
    lower,upper=blocks[y]
    if not lower<=dt<upper: continue
    rows[y]['raw_records']+=1
    bases[y][base.strip().decode()]+=1
    states[y][state.strip().decode()]+=1
    if dt.second: rows[y]['non_minute_records']+=1
    m=(int((dt-lower).total_seconds())+59)//60
    if m>=(upper-lower).days*1440:continue
    v=float(value) if value.strip() else float('nan')
    if not math.isfinite(v) or not 0.1<=v<=150:
        rows[y]['out_of_range_or_empty_records']+=1
        continue
    rows[y]['numeric_range_ok_records']+=1
    if m in levels[y]:
        rows[y]['extra_valid_within_same_minute']+=1
        duplicate_days[y].add(dt.date().isoformat())
        old_stamp,old_value=first[y][m]
        rows[y]['extra_exact_timestamp_value' if (old_stamp,old_value)==(stamp,v) else 'extra_nonidentical_timestamp_or_value']+=1
    else:
        first[y][m]=(stamp,v)
    levels[y].add(m)
raw['records_in_full_member']=num_lines

rain={y:set() for y in years}
dups={y:0 for y in years}
skipped={y:set() for y in years}
name=root/'#3a_Raingauges.zip'
h=sha256(name.read_bytes()).hexdigest()
assert __import__('hashlib').md5(name.read_bytes()).hexdigest()=='a77f4103c814fb5cfa484097e911cab1'
pat=re.compile(r'^\s*(\d{8}) (\d\d:\d\d)\s+(\d{8}) (\d\d:\d\d)')
n_interval=[]
with ZipFile(name) as z:
    for suff in ('missing_data','planned_closing_and_not_accepted_data'):
        a=z.read('#3a_Raingauges/5425_'+suff+'.txt').decode('latin1').splitlines()
        spans=[pat.match(s) for s in a if re.match(r'^\s*\d{8}',s)]
        assert all(spans);n_interval.append(len(spans))
        for q in spans:
            a,b,c,d=q.groups()
            lo=D.strptime(a+' '+b,'%Y%m%d %H:%M')
            hi=D.strptime(c+' '+d,'%Y%m%d %H:%M')
            assert lo<=hi
            for y,(lower,upper) in blocks.items():
                low=max(lo,lower); high=min(hi,upper-timedelta(minutes=1))
                if low<=high:
                    skipped[y].update(range(int((low-lower).total_seconds())//60,1+int((high-lower).total_seconds())//60))
    with z.open('#3a_Raingauges/5425_ts.txt') as f:
        assert f.readline().startswith(b'Rainfall Intensity[mu-m/sec]')
        assert f.readline().strip()==b'Time;5425_data'
        for l in f:
            if not l.strip():continue
            stamp,value=l.strip().split(b';')
            yr=int(stamp[:4]); 
            if yr not in years:continue
            dt=D.fromisoformat(stamp.decode())
            lo,hi=blocks[yr]
            if not lo<=dt<hi or dt.second:continue
            v=float(value) if value else float('nan')
            if not math.isfinite(v) or v<0:continue
            k=int((dt-lo).total_seconds())//60
            if k in rain[yr]:dups[yr]+=1
            rain[yr].add(k)
report={}
masks={}
for y,(a,b) in blocks.items():
    n=(b-a).days*1440
    lev=levels[y]; qa=skipped[y]
    r0=rain[y]-qa
    r1={i+1 for i in r0 if i+1<n}
    level_t_and_future={i for i in lev if i+10 in lev}
    def fullwindow(r):
        count=run=0
        for i in range(n):
            run=run+1 if i in r else 0
            count+=int(run>=30 and i in level_t_and_future)
        return count
    report[y]=dict(grid_minutes=n,raw_counts=dict(sorted(rows[y].items())),base_counts=dict(sorted(bases[y].items())),
                    state_counts=dict(sorted(states[y].items())),duplicate_source_utc_days=sorted(duplicate_days[y]),level_minutes=len(lev),
                    candidate_level_t_to_t10=len(level_t_and_future),rain_label_minutes=len(rain[y]),rain_extra_duplicate_rows=dups[y],
                    rain_QA_excluded_grid_minutes=len(qa),rain_numeric_labels_removed_by_QA=len(rain[y]&qa),
                    eligible_rain_label_minutes=len(r0),joined_level_rain_0=len(lev&r0),joined_level_rain_1=len(lev&r1),
                    candidate_both_level_endpoints_and_past30rain_0=fullwindow(r0),
                    candidate_both_level_endpoints_and_past30rain_1=fullwindow(r1))
    masks[y]={'n':n,'l':sorted(lev),'r':sorted(r0)}
if mask_out is not None:
    mask_out.write_text(json.dumps(masks,separators=(',',':')))
print(json.dumps(dict(raw_member=raw,rain_archive_sha256=h,rain_sidecar_intervals=n_interval,
                      release_clock='unknown; one-minute shift is sensitivity only',
                      years=report),indent=2))
