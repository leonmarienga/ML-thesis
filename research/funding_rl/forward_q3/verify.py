"""Independent SQL summary of the frozen label-free captures."""
from collections import Counter
from datetime import datetime, timezone
import csv, gzip, hashlib, json, re, sqlite3, sys
from pathlib import Path

p=Path(__file__).resolve().parent
pr=lambda name: list(csv.DictReader((p/name).open(),delimiter="\t"))
data=(p/"Q2_PROVISIONAL_FRAME.tsv").read_bytes()
assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()=="68b55ef70fdb6b3b3c0beebbddc5abb36160ce8c"
q2=pr("Q2_PROVISIONAL_FRAME.tsv"); q3=pr("PROVISIONAL_FRAME.tsv")
raw=json.loads(gzip.decompress((p/"openfema_full.json.gz").read_bytes()))["DisasterDeclarationsSummaries"]
gis=json.loads(gzip.decompress((p/"gis.json.gz").read_bytes()))
assert gis["features"]==[] and not gis.get("error") and not gis.get("exceededTransferLimit")
a=json.loads((p/"gis_two_exact.json").read_bytes())["features"]
assert len(a)==1
row=a[0]["attributes"]
assert row["femaDeclarationString"]=="DR-4927-LA" and row["fyDeclared"]==2026
assert datetime.fromtimestamp(row["incidentEndDate"]/1000,timezone.utc).date().isoformat()=="2026-06-18"
with sqlite3.connect(":memory:") as s:
    s.execute("create table p(k text, d text, b text, e text)")
    s.executemany("insert into p values(?,?,?,?)",[(r["femaDeclarationString"],r["declarationDate"][:10],
                    r["incidentBeginDate"][:10],r["incidentEndDate"][:10]) for r in raw])
    assert all(r["fyDeclared"]==2026 and r["declarationType"]=="DR" for r in raw)
    assert s.execute("select count(*) from p where d<'2026-07-01' or d>='2026-10-01'").fetchone()==(0,)
    assert s.execute("select k,d,b,e,count(*),date(d,'+3 years','+91 days') from p group by k,d,b,e order by k").fetchall()==[
        (r["declaration"],r["declared_utc_date"],r["incident_begin_utc_date"],r["incident_end_utc_date"],
         int(r["source_area_rows"]),r["maturity_floor_first_later_day"]) for r in q3]
    s.execute("create table q(k,b,e)")
    s.executemany("insert into q values(?,?,?)",[(r["declaration"],r["incident_begin_utc_date"],
                   r["incident_end_utc_date"]) for r in q2])
    cross=s.execute("select distinct p.k,q.k from p join q on p.b<=q.e and q.b<=p.e order by p.k,q.k").fetchall()
    within=s.execute("select distinct l.k,r.k from p l join p r on l.k<r.k and l.b<=r.e and r.b<=l.e").fetchall()
    pre=s.execute("select count(distinct k) from p where b<'2026-07-01'").fetchone()[0]
assert (len(raw),len(q3),len(q2))==(231,17,27)
assert len({r["declaration"] for r in q3+q2})==44
assert Counter(r["outcome_access"] for r in q3)=={"UNOPENED":17}
assert Counter(r["review_clock"] for r in q3)=={"UNVERIFIED":17}
assert Counter(r["cross_representation_status"] for r in q3)=={"GIS_MISSING":17}
assert Counter(r["conservative_purge_group"] for r in q3)=={"UNADJUDICATED":16,"E202606-ARTHUR":1}
assert ("DR-4930-MS","DR-4927-LA") in cross

if len(sys.argv)==2:
    doc=Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(doc).hexdigest()=="015afd7f6993233aa98033e16ac29cbf3d768bb1de8361c3b95f69fd8cdc1250"
    chunks=re.split(r"\[Internal Agency Docket No\. FEMA-([0-9]+)-DR\]",doc.decode())
    sections=[(k," ".join(v.split())) for k,v in zip(chunks[1::2],chunks[2::2],strict=True)]
    expected=[
        ("4927","Louisiana; Major Disaster","June 17 to June 18, 2026","issued June 30, 2026"),
        ("4927","Louisiana; Amendment No. 2","June 17 to June 24, 2026","issued August 3, 2026"),
        ("4930","Mississippi; Major Disaster","June 18 to June 20, 2026","issued August 3, 2026"),
    ]
    assert all(any(k==target and section.startswith(title) and span in section
                   and stamp in section and ("Amendment" in title or "Tropical Storm Arthur" in section) for k,section in sections)
               for target,title,span,stamp in expected)
    print("Three notice sections and exact document digest verified.",file=sys.stderr)
print(json.dumps(dict(primary_rows=len(raw),q3_declarations=len(q3),gis_projected=0,pre_q3_incident_starts=pre,
      q3_dated_overlap_pairs=len(within),q2_q3_dated_overlap_pairs=cross,exact_gis_control="DR-4927-LA only"),
      indent=2,sort_keys=True))
