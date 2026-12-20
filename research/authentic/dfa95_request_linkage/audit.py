"""Read the known, target-free roster member only; publish aggregate metadata."""
import csv, hashlib, io, json, re, sys
from pathlib import Path
from zipfile import ZipFile

PIN = "b7ab868f07a79694e7816136733e800e779c14267aab6ba5d00c942d96a078f9"
MEMBER = "initial_requirement_cost_study/inputs/requirements_roster_target_free.csv"
FIELDS = ("review_id", "maId", "disasterNumber", "fyDeclared", "landmark", "initial_plan_days",
          "domain", "specific_responsibility", "cluster", "episode", "init_received",
          "reissue_or_continuation", "cost_share_partition", "federal_share_explicit")

def require(ok, reason):
    if not ok: raise ValueError(reason)

def assignment_key(s):
    require(bool(re.fullmatch(r"[A-Za-z0-9 -]+", s)), "invalid assignment format")
    return re.sub(r"[- ]", "", s).upper()

def summarize(reader):
    require(tuple(reader.fieldnames or ()) == FIELDS, "unexpected roster fields")
    rows = list(reader)
    require(len(rows) == 95 and all(2013 <= int(x["fyDeclared"]) <= 2024 for x in rows),
            "roster size or embargo gate failed")
    pairs = {(x["disasterNumber"], assignment_key(x["maId"])) for x in rows}
    require(len(pairs) == 95, "duplicate mission key")
    require(len({x["review_id"] for x in rows}) == 95, "duplicate review id")
    maui = [x for x in rows if x["disasterNumber"] == "4724"]
    return dict(
        roster_rows=len(rows), declaration_count=len({k for k, _ in pairs}),
        declared_fy_min=min(int(x["fyDeclared"]) for x in rows),
        declared_fy_max=max(int(x["fyDeclared"]) for x in rows),
        declaration_DR4338_rows=sum(k == "4338" for k, _ in pairs),
        declaration_DR4724_rows=len(maui),
        exact_DR4724_POD09_rows=int(("4724", assignment_key("4724DR-HI-COE-POD-09")) in pairs),
        same_day_power_scope_candidates=sum(x["specific_responsibility"]=="generator_installation" and
            x["init_received"]=="2023-08-10" for x in maui),
        september13_facilities_scope_candidates=sum(x["specific_responsibility"]=="public_facilities_delivery" and
            x["init_received"]=="2023-09-13" for x in maui),
        roster_has_resource_request_number=False,
        matched_original_resource_requests=0,
    )

def main(path):
    raw = Path(path).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == PIN, "wrong archive")
    with ZipFile(io.BytesIO(raw)) as z:
        require(z.namelist().count(MEMBER)==1, "ambiguous member")
        with z.open(MEMBER) as f:
            print(json.dumps(summarize(csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig"))), sort_keys=True, indent=2))
if __name__ == "__main__":
    try: main(sys.argv[1])
    except (ValueError, OSError, IndexError) as e: sys.exit(str(e))
