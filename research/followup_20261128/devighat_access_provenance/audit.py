"""Audit archived transport-report text and map vintages for a single crossing."""
from datetime import datetime, timezone, timedelta
import hashlib, html, json, re, subprocess, sys
from pathlib import Path
from shapely.geometry import shape
from shapely import wkt

ROOT=Path(__file__).resolve().parent
P=Path(sys.argv[1])

def pin():
    for l in (ROOT/"SOURCE_SHA256SUMS").read_text().splitlines():
        h,n=l.split()
        if hashlib.sha256((P/n).read_bytes()).hexdigest()!=h:
            raise ValueError(f"Source digest changed: {n}")

def obj(n): return json.loads((P/n).read_bytes())
def norm(s): return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", s)).split())

pin()
pdf=" ".join(subprocess.check_output(["pdftotext","-layout",str(P/"08.pdf"),"-"],text=True).split())
assert re.search(r"Tadi River Bridge at Debighat.+?was washed away",pdf)
day9,day10=(norm((P/(day+".html")).read_text()) for day in ("09","10"))
assert "14:00 hrs NPT on 09 September 2026" in day9
assert re.search(r"installation over the Tadi River at Devighat.{0,100}15 bays",day9)
assert "14:00 hrs NPT on 10 September 2026" in day10
assert re.search(r"installation over the Tadi River at Devighat.{0,100}now open for public",day10)
way={r["version"]:r for r in obj("way.history.json")["elements"]}
assert way[8]["tags"]["destroyed:bridge"]=="yes" and way[9]["tags"]["bridge"]=="yes"
assert way[7]["nodes"]==way[8]["nodes"]==way[9]["nodes"]
assert way[9]["tags"]["name"]=="devighat-Tadi bridge"
d=datetime(2026,9,10,14,tzinfo=timezone(timedelta(hours=5,minutes=45))).astimezone(timezone.utc)
t8,t9=(datetime.fromisoformat(way[i]["timestamp"]) for i in (8,9))
assert t8 < d < t9
coords=[]
for n in way[9]["nodes"]:
    changes=obj(f"node-{n}.json")["elements"]
    e=max((x for x in changes if datetime.fromisoformat(x["timestamp"])<=d),key=lambda x:x["version"])
    coords.append([e["lon"],e["lat"]])
fc=obj("bridges.geojson")
hits=[f for f in fc["features"] if f["properties"]["name"] and f["properties"]["name"].casefold()=="devighat-tadi bridge"]
assert len(hits)==1 and hits[0]["properties"]["id"]=="way/168199206"
match=hits[0]
assert match["geometry"]["coordinates"]==coords
g=shape(match["geometry"])
snapshot=obj("bridges.stac.json")["properties"]["oex:snapshot"]
assert datetime.fromisoformat(snapshot)>t9
c=obj("emsr927.json")["results"][0]; assert c["code"]=="EMSR927"
aoi=[(x["number"],x["name"]) for x in c["aois"] if wkt.loads(x["extent"]).covers(g)]
products=[(p["id"],p["version"]["number"],p["version"]["deliveryTime"])
          for x in c["aois"] for p in x["products"] if wkt.loads(p["extent"]).covers(g)]
assert aoi==[(3,"Bidur")] and {p[0] for p in products}=={2855,2868}
print(json.dumps({
    "entity":"Tadi River road crossing at Devighat, Galchhi–Trishuli section",
    "report_2026_09_08":"original bridge washed away; replacement in progress",
    "report_2026_09_09_0815z":"replacement still reported under construction; public passability not stated",
    "report_2026_09_10_0815z":"replacement installation complete and public passage reported open",
    "exact_opening_utc":None,"verified_public_first_seen_utc":None,"capacity":None,"corridor_status":None,
    "osm_feature":"way/168199206","osm_at_open_report_version":8,
    "osm_version8_timestamp":way[8]["timestamp"],"osm_version9_timestamp":way[9]["timestamp"],
    "report_to_osm_tag_change_seconds":int((t9-d).total_seconds()),"hot_snapshot":snapshot,
    "hot_status":match["properties"]["status"],"cems_extent_covering_aois":aoi,
    "cems_extent_covering_product_id_version_delivery":products,
    "training_or_operational_use":False},sort_keys=True,indent=2))
