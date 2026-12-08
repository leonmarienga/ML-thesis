"""Document-clock tests and synthetic fail-closed evidence controls. No event scoring."""
import csv
from datetime import datetime
from decimal import Decimal
from pathlib import Path
import json
import re

root=Path(__file__).resolve().parent
def tsv(p):
    with p.open(newline="") as f:
        return list(csv.DictReader(f,delimiter="\t"))
def decode(s):
    clean=s.rstrip("*")
    if not re.fullmatch(r"(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d+)?",clean):
        raise ValueError("Not a displayed Spanish number")
    return Decimal(clean.replace(".","").replace(",","."))
def admit(x,cutoff):
    if x["role"]!="native_observation":
        return "wrong_record_role"
    if not x["exact_epoch"] or not x["exact_revision"]:
        return "identity_or_version_unverified"
    if not x["time_basis"]:
        return "unverified_time_basis"
    if x["sample"] is None or x["receipt"] is None:
        return "missing_sample_or_receipt"
    times=[datetime.fromisoformat(x[k]) for k in ("sample","receipt")]+[datetime.fromisoformat(cutoff)]
    if any(t.utcoffset() is None for t in times):
        return "unverified_time_basis"
    obs,seen,when=times
    if obs>seen:
        return "inconsistent_clocks"
    if seen>when:
        return "not_available_at_cutoff"
    return "eligible"
def main():
    rec=tsv(root/"RECORDS.tsv")
    sources=tsv(root/"SOURCES.tsv")
    records={r["id"]:r for r in rec}
    assert len(rec)==len(records)==8 and len({r["id"] for r in sources})==6
    assert {r["source"] for r in rec}<={r["id"] for r in sources}
    end,stage,note,email=(records[name] for name in ("poyo-terminal","poyo-terminal-stage","terminal-note","pm-email"))
    assert end["time_token"]==stage["time_token"]==note["time_token"]=="18:55"
    assert end["amount_token"].endswith("*") and stage["amount_token"].endswith("*")
    assert [decode(x["amount_token"]) for x in (end,stage,note,email)]==[
        Decimal("2282.90"), Decimal("4.899"), Decimal("2282"), Decimal("1686")]
    assert decode(end["amount_token"])-decode(note["amount_token"])==Decimal(".90")
    assert records["noon-email"]["time_token"]!="12:07" and records["noon-sample-label"]["date_token"].startswith("ambiguous")
    assert records["noon-email"]["amount_token"]==records["noon-sample-label"]["amount_token"]
    strict={r["id"]:admit(dict(role=r["role"]), "2024-10-29T20:00:00+01:00") for r in rec}
    assert set(strict.values())=={"wrong_record_role"}
    obs=dict(role="native_observation",exact_epoch=True,exact_revision=True,time_basis=True,
             sample="2001-01-01T12:00:00+01:00",receipt="2001-01-01T12:05:00+01:00")
    cut="2001-01-01T11:05:00+00:00"
    cases=[
        ({},cut,"eligible"),
        ({"receipt":"2001-01-01T12:05:01+01:00"},cut,"not_available_at_cutoff"),
        ({"receipt":"2001-01-01T12:05:00"},cut,"unverified_time_basis"),
        ({"receipt":None},cut,"missing_sample_or_receipt"),
        ({"sample":None},cut,"missing_sample_or_receipt"),
        ({"exact_epoch":False},cut,"identity_or_version_unverified"),
        ({"exact_revision":False},cut,"identity_or_version_unverified"),
        ({"time_basis":False},cut,"unverified_time_basis"),
        ({"sample":"2001-01-01T12:06:00+01:00"},cut,"inconsistent_clocks"),
        ({"role":"backfilled_simulation"},cut,"wrong_record_role"),
        ({},"2001-01-01T11:04:59+00:00","not_available_at_cutoff"),
    ]
    for patch,cutoff,expected in cases:
        assert admit(obs|patch,cutoff)==expected,(patch,cutoff)
    summary=dict(document_rows=len(rec),source_register_rows=len(sources),native_decision_time_admitted=0,
                 preliminary_terminal_discharge_m3_per_s=str(decode(end["amount_token"])),
                 preliminary_terminal_stage_m=str(decode(stage["amount_token"])),last_report_label="18:55",
                 event_peak_certified=False,printed_noon_value_matches_but_join_allowed=False,
                 teaching_controls=len(cases),
                 record_role_dispositions=strict)
    print(json.dumps(summary,sort_keys=True,indent=2))
if __name__=="__main__":main()
