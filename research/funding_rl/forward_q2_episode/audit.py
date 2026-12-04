"""Metadata-only deterministic replay; not a final roster or a feature generator."""
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path
from datetime import date
import io
import json

PIN = "6ef7d6120d8aeb86dd11ab6feeb3806738035f07f8abdfdc70cf0ac0cef7e622"
INPUT_FIELDS = "declaration jurisdiction declared_utc_date incident_begin_utc_date incident_end_utc_date incident_type title source_area_rows outcome_access review_clock maturity_floor_first_later_day conservative_purge_group cross_representation_status gis_incident_end_utc_date".split()
SELECTED = {"DR-4902-MT", "DR-4903-SD", "DR-4905-ID", "DR-4909-HI", "DR-4914-MT",
            "DR-4915-MT", "DR-4916-DE", "DR-4919-MA", "DR-4923-WI", "DR-4925-MI"}
PRESERVED = {"DR-4908-SC", "DR-4913-KY", "DR-4910-MP", "DR-4921-GU"}

def load(text, fields, key):
    r = csv.DictReader(io.StringIO(text), delimiter="\t")
    if r.fieldnames != fields:
        raise ValueError("projection schema mismatch")
    result = {}
    for row in r:
        if len(row) != len(fields) or None in row.values() or row[key] in result:
            raise ValueError("malformed or duplicate row")
        result[row[key]] = row
    return result

def overlay(roster, evidence, sources):
    if len(roster) != 27 or set(evidence) != SELECTED or not SELECTED <= roster.keys():
        raise ValueError("bad roster or selected declarations")
    out = []
    for k, r in sorted(roster.items()):
        d = date.fromisoformat(r["declared_utc_date"])
        if not (date(2026, 4, 1) <= d <= date(2026, 6, 30)) or r["outcome_access"] != "UNOPENED":
            raise ValueError("not the protected metadata projection")
        prior = r["conservative_purge_group"]
        if (prior != "UNADJUDICATED") != (k in PRESERVED):
            raise ValueError("prior groups differ")
        action, group, refs = "UNADJUDICATED", "", ""
        if k in evidence:
            if prior != "UNADJUDICATED" or r["cross_representation_status"] != "MATCHED":
                raise ValueError("overlay cannot overwrite earlier gate")
            e = evidence[k]
            action, group, refs = (e[x] for x in ("disposition", "set_id", "evidence_ids"))
            if action not in {"PURGE_TOGETHER", "HOLD_LINK_UNRESOLVED", "KEEP_COMPOSITE"} or not group:
                raise ValueError("invalid evidence disposition")
            if not refs or not set(refs.split(";")) <= sources.keys():
                raise ValueError("unknown provenance")
        if k in PRESERVED:
            action, group = "PRIOR_PURGE_RETAINED", prior
        out.append(dict(declaration=k, disposition=action, set_id=group, evidence_ids=refs,
                        source_status=r["cross_representation_status"], validation_eligible="NO"))
    counts = Counter(r["disposition"] for r in out)
    if counts != {"PURGE_TOGETHER": 6, "HOLD_LINK_UNRESOLVED": 3, "KEEP_COMPOSITE": 1,
                  "PRIOR_PURGE_RETAINED": 4, "UNADJUDICATED": 13}:
        raise ValueError("unexpected disposition totals")
    return out

def main():
    raw = Path("PROVISIONAL_FRAME.tsv").read_bytes()
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("wrong pinned label-free roster")
    roster = load(raw.decode(), INPUT_FIELDS, "declaration")
    evidence = load(Path("EVIDENCE.tsv").read_text(), "declaration disposition set_id evidence_ids".split(), "declaration")
    sources = load(Path("SOURCES.tsv").read_text(), "id url local_capture meaning".split(), "id")
    print(json.dumps(overlay(roster, evidence, sources), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
