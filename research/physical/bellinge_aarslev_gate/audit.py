"""Static decode of one pinned archival payload; no pickle execution."""
import collections, datetime as dt, hashlib, json, math, pickletools, struct, sys, zipfile
from pathlib import Path

root, mask = map(Path, sys.argv[1:3])
years = (2016, 2017, 2019)
member = 'DMI_meterologicalstation/dmi_precip_past10min_2016-01-01-2021-01-01.p'
archive = (root/'station.zip').read_bytes()
assert len(archive) == 23512827 and hashlib.md5(archive).hexdigest() == '9c914bfaa04a801721160851ba0371cd'
assert hashlib.sha256(archive).hexdigest() == 'af7de6e81ee7cd40971eed7310abc3c5358b67ce8af39fc7a4c060797709bef8'
with zipfile.ZipFile(root/'station.zip') as z:
    m = z.getinfo(member)
    assert m.CRC == 0x1e45c71c and m.file_size == 7548443
    payload = z.read(m)
assert hashlib.sha256(payload).hexdigest() == '5d796ad2ab65f208c4ade4b3a2476f0e20ff763d3ae20572d2a2c44ca700f276'
ops = collections.Counter()
bins = {}
naive_tz_asserted = False
for op, arg, pos in pickletools.genops(payload):
    if op.name == 'BINBYTES':
        bins[pos] = arg
    if op.name == 'SHORT_BINUNICODE':
        ops[arg] += 1
    if pos == 2082450:
        naive_tz_asserted = op.name == 'NONE'
n = 260214
assert naive_tz_asserted and ops['06126'] == n and ops['precip_past10min'] == 1
assert ops['stationId'] == ops['value'] == ops['parameterId'] == ops['time'] == 1
assert sorted(bins) == [632, 2082616, 3123551, 5466432]
def unpack(key, spec):
    assert len(bins[key]) == n * struct.calcsize(spec)
    return [x[0] for x in struct.iter_unpack(spec, bins[key])]
stamp_list = unpack(632, '<q')
codes = unpack(2082616, '<i')
assert len(set(stamp_list)) == n and sorted(codes) == list(range(n))
assert len(bins[3123551]) == n and not any(bins[3123551])
values = unpack(5466432, '<d')
t0 = dt.datetime(1970, 1, 1)
by_ns = {stamp_list[i]: v for i,v in zip(codes,values)}
assert len(by_ns) == n
def ns(t):
    return ((t - t0).days*86400 + (t-t0).seconds)*10**9
station = json.loads((root/'dmi-station.json').read_bytes())['features']
assert len(station)==3 and all(
    f['properties']['stationId']=='06126' and f['geometry']['coordinates']==[10.4398,55.3088]
    and 'precip_past10min' in f['properties']['parameterId'] for f in station)
assert all(f['properties']['validTo']==g['properties']['validFrom'] for f,g in zip(station,station[1:]))
epochs = [[f['properties'][p] for p in ('validFrom','validTo','anemometerHeight','barometerHeight')] for f in station]
utc_check = {}
for y in years:
    day=dt.datetime(y,7,1)
    rows=[f['properties'] for f in json.loads((root/f'dmi-{y}.json').read_bytes())['features']]
    api={}
    created_year=set()
    for q in rows:
        assert q['observed'].endswith('Z') and q['stationId']=='06126' and q['parameterId']=='precip_past10min'
        t=dt.datetime.fromisoformat(q['observed'][:-1]); assert day<=t<day+dt.timedelta(days=1)
        k=ns(t); assert k not in api
        api[k]=q['value']; created_year.add(int(q['created'][:4]))
    assert len(api)==144
    match={h:sum(by_ns.get(k+h*3600*10**9)==v for k,v in api.items()) for h in (-2,0,2)}
    utc_check[y]=dict(exact_matches_by_added_hours=match, api_positive_count=sum(v>0 for v in api.values()), api_created_year=sorted(created_year))
# These probes establish archived key alignment conditionally; they are not availability receipts.
assert all(q['exact_matches_by_added_hours'][0]==144 and q['exact_matches_by_added_hours'][0]>max(q['exact_matches_by_added_hours'][i] for i in (-2,2)) for q in utc_check.values())
assert hashlib.sha256(mask.read_bytes()).hexdigest() == "8fbea4af5828f4fe6ba8ea46a8a9099feede2cf7d9c6e9117db3b06feb642c2e"
levs = json.loads(mask.read_bytes())
data={}
private={}
for y in years:
    a,b=ns(dt.datetime(y,5,1)),ns(dt.datetime(y,9,1))
    units=600*10**9
    slots=(b-a)//units
    assert slots==17712 and levs[str(y)]['n']==10*slots
    level=set(levs[str(y)]['l'])
    assert len(level)=={2016:174731,2017:176367,2019:165238}[y]
    cnt=collections.Counter()
    valid={}
    for t,v in by_ns.items():
        if not a<=t<b:continue
        k,r=divmod(t-a,units)
        if r:cnt['offgrid']+=1;continue
        if not math.isfinite(v):cnt['nonfinite']+=1;continue
        if v<0:cnt['negative']+=1;continue
        valid[k]=int(v>0)
    cnt['absent_grid_rows']=slots-(len(valid)+cnt['negative']+cnt['nonfinite'])
    cnt['zero']=len(valid)-sum(valid.values())
    cnt['positive']=sum(valid.values())
    cnt['duplicate']=0  # unique archive-level time keys asserted above
    anchors={k for k in range(5,slots-1) if k*10 in level and (k+1)*10 in level}
    rain=set(valid); positive={k for k,w in valid.items() if w}
    windows={}
    rosters=[]
    for lag in range(3):
        eligible={k for k in anchors if all(k-lag-i in rain for i in range(3))}
        wet={k for k in eligible if any(k-lag-i in positive for i in range(3))}
        rosters.append(eligible)
        windows[lag*10]={'complete':len(eligible),'wet':len(wet)}
    data[y]=dict(grid_10min=slots,counts=dict(sorted(cnt.items())),eligible_grid_before_level=slots-6,
                 level_anchors=len(anchors),lags=windows,complete_all_lags=len(set.intersection(*rosters)))
    private[y]={'n':slots,'lev':sorted(level),'valid':sorted(rain),'wet':sorted(positive)}
report={'source':dict(member=member,crc32='1e45c71c',rows=n,stored_time_zone=None,
                      station_metadata_epochs=epochs,utc_probes=utc_check),
        'limitations':'Archived support only. No operational release/receipt, forecast score, or flood outcome.',
        'years':data}
if len(sys.argv)>3:
    Path(sys.argv[3]).write_text(json.dumps(private,separators=(',',':')))
print(json.dumps(report,indent=2))
