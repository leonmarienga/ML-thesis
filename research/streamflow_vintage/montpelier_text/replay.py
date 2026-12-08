import csv
from datetime import datetime,timezone,timedelta
from hashlib import sha256
from itertools import product
import json,re,sys
from pathlib import Path
from urllib.parse import urlparse,parse_qs
from zoneinfo import ZoneInfo
from zipfile import ZipFile

P=Path(".")
tz=ZoneInfo("America/New_York")
Z=timezone.utc
def dig(x): return sha256(x).hexdigest()
def make(y,m,d,h,minute): return datetime(y,m,d,h,minute,tzinfo=tz)
def trans(d): return d.astimezone(Z).strftime("%Y%m%d%H%M")
def minute_delta(a,b):
    dt=lambda x:datetime.strptime(x,"%Y%m%d%H%M")
    return int((dt(b)-dt(a)).total_seconds()//60)
def exact(rx,s):
    result=re.findall(rx,s,re.M)
    assert len(result)==1,(rx,result)
    return result[0]
def text_forecast(s,h,archive_min):
    start=re.search(r"^\.ER MONV1 ",s,re.M)
    if not start: return None
    assert s.count(".ER MONV1 ")==1
    lines=[x for x in re.split(r"^:\*{8,}\s*$",s,flags=re.M) if ".ER MONV1 " in x]
    assert len(lines)==1
    b=lines[0]
    d,dc,dh=exact(r"^\.ER MONV1 (202307\d\d) E DC(\d{12})/DH(\d\d)/HGIFF/DIH6[ \t]*$",b)
    hh,mm,amp,day=exact(r"^(\d\d)(\d\d) (AM|PM) EDT \w{3} Jul (\d\d) 2023[ \t]*$",s)
    utc=trans(make(2023,7,int(day),int(hh)%12+(12 if amp=="PM" else 0),int(mm)))
    dcv=datetime.strptime(dc,"%Y%m%d%H%M").replace(tzinfo=tz)
    assert trans(dcv)==utc
    obs=re.findall(r"^:Latest Observed Value: (.*)$",b,re.M)
    crest=re.findall(r"^:Crest (.*)$",b,re.M)
    nums=[]
    for row in re.findall(r"^\.E\d+[^\n]*$",b,re.M):
        suffix=row.split(":",2)[2]
        nums.extend(re.findall(r"(?<!\w)-?\d+\.\d+",suffix))
    return dict(archive=archive_min,wmo=h,issue=utc,dc=dc,dh=dh,obs=obs,crest=crest,
                forecast_numeric=nums)
def text_warning(s,h,archive_min):
    matched=[b for b in s.split("$$") if re.search(r"^/MONV1\.",b,re.M)]
    assert len(matched)<=1
    if not matched: return None
    b=matched[0]
    assert b.count("/MONV1.")==1
    v=exact(r"^/O\.([A-Z]{3})\.KBTV\.FL\.([AWY])\.(\d{4})\.([0-9TZ-]+)/[ \t]*$",b)
    hv=exact(r"^(/MONV1\.[^/\n]+/)[ \t]*$",b)
    obs=re.findall(r"^  - At (.*)$",b,re.M)
    f=re.findall(r"^  - Forecast\.\.\.([^\n]*(?:\n    [^\n]*)*)",b,re.M)[:1]
    return dict(archive=archive_min,wmo=h,action=v[0],significance=v[1],event=v[2],validity=v[3],
                hvtec=hv,obs_start=obs,narrative_forecast_start=f)

def run():
    index=json.loads(Path("INDEX.json").read_text())
    axis=[("RVFBTV","KTAR"),("FLWBTV","KBTV"),("FLSBTV","KBTV")]
    assert [(r["pil"],r["center"],r["day"]) for r in index]==[(*a,d) for a,d in product(axis,range(9,13))]
    forecast,warning,members,offgrid,fail,segments=[],[],[],[],[],[]
    seen={}
    for r in index:
        p,c,d=r["pil"],r["center"],r["day"]
        u=urlparse(r["url"])
        assert (u.scheme,u.hostname,u.path)==("https","mesonet.agron.iastate.edu","/cgi-bin/afos/retrieve.py")
        assert parse_qs(u.query)==dict(pil=[p],center=[c],sdate=[f"2023-07-{d:02d}T00:00Z"],
            edate=[f"2023-07-{d+1:02d}T00:00Z"],fmt=["zip"],limit=["100"])
        base=Path("captures")/f"{p}-{d}"
        for what in ("headers","body"):
            f=base.with_suffix("."+what)
            expected=r[what+"_sha256"]
            assert (dig(f.read_bytes()) if f.exists() else None)==expected
        if r["status"]!="ok":
            fail.append(f"{p}-{d}"); continue
        expected_code={"RVFBTV":"FGUS51","FLWBTV":"WGUS41","FLSBTV":"WGUS81"}[p]
        with ZipFile(base.with_suffix(".body")) as z:
            assert z.testzip() is None and r["members"]==len(z.namelist())<100
            assert len(z.namelist())==len(set(z.namelist()))
            for name in sorted(z.namelist()):
                assert re.fullmatch(p+r"_202307[0-9]{6}\.txt",name)
                ts=name.split("_")[1].split(".")[0]
                if int(ts[6:8])!=d:
                    offgrid.append((p,d,name))
                    continue
                buf=z.read(name)
                s=buf.decode("ascii").replace("\r\n","\n")
                hdd,hm=exact(r"^"+expected_code+" "+c+r" (\d\d)(\d{4})(?: [A-Z]{3})?[ \t]*$",s)
                h=ts[:6]+hdd+hm
                assert name not in seen
                seen[name]=dig(buf)
                members.append(dict(name=name,wmo=h,sha256=seen[name]))
                item=text_forecast(s,h,ts) if p=="RVFBTV" else text_warning(s,h,ts)
                if item:
                    item["member"]=name
                    (forecast if p=="RVFBTV" else warning).append(item)
                    if p=="RVFBTV" and ts in {"202307101508","202307110755"}:
                        for part in re.split(r"^:\*{8,}\s*$",s,flags=re.M):
                            if ".ER MONV1 " in part:
                                segments.append(f"===== {name} =====\n"+s.splitlines()[1]+part+"\n")
                    if p!="RVFBTV":
                        b=next(b for b in s.split("$$") if re.search(r"^/MONV1\.",b,re.M))
                        pv=re.search(r"^/O\.[A-Z]{3}\.KBTV\.FL\.[AWY]\.",b,re.M)
                        segments.append(f"===== {name} =====\n"+s.splitlines()[1]+"\n"+b[pv.start():]+"\n")
    a=next(x for x in forecast if x["issue"]=="202307101508")
    b=next(x for x in forecast if x["issue"]=="202307110755")
    assert "19.8" in a["forecast_numeric"] and "20.3" in b["forecast_numeric"]
    assert (minute_delta(a["issue"],a["wmo"]),minute_delta(b["issue"],b["wmo"]))==(8,4)
    assert all(n in a["obs"][0] for n in ("12.13","10:45 am"))
    assert all(n in b["obs"][0] for n in ("20.33","03:45 am"))
    return dict(forecast=forecast,warning=warning,members=members,offgrid=offgrid,failed=fail,
                federal_chart_comparison=dict(bulletin_obs_ft="20.33",bulletin_obs_utc="202307110745",
                federal_chart_obs_ft="20.58",federal_chart_obs_utc="202307110945",obs_overlay_change_minutes=120),
                receipt_admitted=0), "".join(segments)

if __name__=="__main__":
    out,excerpts=run()
    print(excerpts,end="") if "--excerpts" in sys.argv else print(json.dumps(out,indent=2,sort_keys=True))
