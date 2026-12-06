"""Compare authored Nashville warning versions to sampled local gauge stages."""
from datetime import datetime,timedelta,timezone
from decimal import Decimal
import csv,gzip,hashlib,re,json,sys
from pathlib import Path
from zipfile import ZipFile
def sha(b):return hashlib.sha256(b).hexdigest()
raw=gzip.decompress(Path("USGS.json.gz").read_bytes())
assert sha(raw)=="eb6783525b440ac37dd66d6f8e49b5fe12cfec8facf9aa61fd0c676281941c10"
j=json.loads(raw)
features=[x["properties"] for x in j["features"]]
assert len(features)==j["numberReturned"]==241
assert "next" not in {l["rel"] for l in j["links"]}
start=datetime(2021,3,27,tzinfo=timezone.utc)
stages=[]
for i,row in enumerate(features):
    assert (row["monitoring_location_id"],row["time_series_id"],row["parameter_code"],row["statistic_id"],row["unit_of_measure"],row["approval_status"],row["qualifier"])==(
        "USGS-03431500","050690da40c2403caba67006be8e4d6e","00065","00011","ft","Approved",None)
    t=datetime.fromisoformat(row["time"])
    assert t==start+timedelta(minutes=30*i)
    stages.append((t,Decimal(row["value"])))
ge=[i for i,(_,v) in enumerate(stages) if v>=40]
assert len(ge)==77 and ge==list(range(ge[0],ge[-1]+1))
before,begin,end,after=[stages[i] for i in (ge[0]-1,ge[0],ge[-1],ge[-1]+1)]
peak=max(stages,key=lambda x:x[1])
assert sum(v==peak[1] for _,v in stages)==1

def hm(t):
    return None if t=="000000T0000Z" else datetime.strptime(t,"%y%m%dT%H%MZ").replace(tzinfo=timezone.utc)
def key(t):
    return t.isoformat().replace("+00:00","Z") if t else None
def interval(t,low,high):
    return [mins(t-low),mins(t-high)]
def mins(t):
    n=t.total_seconds()
    assert n%60==0
    return int(n//60)
output=[]
with ZipFile("NAST1-members.zip") as z:
    assert len(set(z.namelist()))==len(z.namelist())==12
    for name in z.namelist():
        b=z.read(name)
        pil,stamp,short=name[:-4].split("_")
        assert sha(b).startswith(short)
        m=b.decode()
        authored=datetime.strptime(stamp,"%Y%m%d%H%M").replace(tzinfo=timezone.utc)
        assert re.search(r"(?m)^WGUS\d\d KOHX "+authored.strftime("%d%H%M")+r"(?:\s|$)",m)
        sections=[s for s in m.split("$$") if re.search(r"(?m)^/NAST1\.",s)]
        assert len(sections)==1
        s=sections[0]
        v=re.search(r"/O\.([A-Z]{3})\.KOHX\.FL\.([WY])\.(\d{4})\.",s)
        h=re.search(r"/NAST1\.([1N])\.ER\.(\w+)\.(\w+)\.(\w+)\.NO/",s)
        assert v and h
        a,c,e=map(hm,h.groups()[1:])
        f=re.search(r"(?mis)^\* Forecast\.\.\.(.*?)(?=^\*|^&&|\Z)",s)
        narrative=" ".join(f[1].split()) if f else ""
        crest=re.search(r"crest of ([0-9.]+) feet",narrative)
        threshold=re.search(r"Flood stage is ([0-9.]+) feet",s)
        assert not threshold or Decimal(threshold[1])==40
        output.append(dict(member=name,sha256=sha(b),pil=pil,issued_utc=key(authored),
            action=v[1],significance=v[2],event=v[3],flood_begin_utc=key(a),crest_time_utc=key(c),flood_end_utc=key(e),
            text_crest_ft=crest[1] if crest else None,archival_threshold_ft=threshold[1] if threshold else None,
            first_sample_transition_phase="before_start_bracket" if authored<before[0] else "after_start_bracket" if authored>=begin[0] else "within_start_bracket",
            authored_to_first_transition_bounds_min=[mins(before[0]-authored),mins(begin[0]-authored)],
            admitted_as_prewarning_comparison=(v[2]=="W" and v[3]=="0021" and a is not None and authored<a<before[0])))
        row=output[-1]
        if row["admitted_as_prewarning_comparison"]:
            assert threshold is not None and c and e and crest
            row.update(forecast_begin_minus_observed_bracket_min=sorted(interval(a,before[0],begin[0])),
                forecast_crest_minus_sampled_peak_min=mins(c-peak[0]),forecast_crest_minus_sampled_peak_ft=str(Decimal(crest[1])-peak[1]),
                forecast_end_minus_observed_bracket_min=sorted(interval(e,end[0],after[0])))
output.sort(key=lambda x:(x["issued_utc"],x["significance"],x["member"]))
assert [x["issued_utc"] for x in output if x["admitted_as_prewarning_comparison"]]==["2021-03-28T08:25:00Z","2021-03-28T15:40:00Z"]
summary=dict(archive_members=len(output),stage_rows=len(stages),sampled_at_or_above=77,
    entry=[(key(t),str(v)) for t,v in (before,begin)],exit=[(key(t),str(v)) for t,v in (end,after)],
    sampled_peak=(key(peak[0]),str(peak[1])),comparisons=[x for x in output if x["admitted_as_prewarning_comparison"]])
print(json.dumps(summary,indent=2,sort_keys=True))
with open(sys.argv[1],"w",newline="") as f:
    columns=[k for k in output[0] if not isinstance(output[0][k],list)]
    w=csv.DictWriter(f,fieldnames=columns,extrasaction="ignore",lineterminator="\n")
    w.writeheader();w.writerows(output)
