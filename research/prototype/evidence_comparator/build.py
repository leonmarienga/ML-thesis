"""Build the static evidence review module from exact pinned analysis ledgers."""
import hashlib
import json
from pathlib import Path
import sys

NASH = "47e4aa1b9683363d24006653d1a9a64214955ea02cca77c007fe96ccb2a4ad1c"
NYANDO = "6d85495874d1d4c0b16d7783033c043e69b260fbbbb3430b322c4017c2fda4af"

def load(path, pin):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != pin:
        raise ValueError(f"Source hash mismatch: {path.name}")
    return json.loads(raw)

def main(nash, nyando, dest):
    stage, funds = load(nash, NASH), load(nyando, NYANDO)
    assert len(funds) == 15 and all(row["public_at"] is None for row in funds)
    gh = "https://github.com/leonmarienga/ML-thesis/blob/"
    nash_report = gh + "51e3ba75d49540938ccd4f73e07efc9071549b6b/research/streamflow_vintage/nashville_202103/REPORT.md"
    warnings = [{
        "kind": "warning_edition", "scope": "NAST1 • event " + w["event"],
        "authored": w["issued_utc"], "disposition": w["action"],
        "forecast": [w["archival_threshold_ft"], w["text_crest_ft"], w["crest_time_utc"]],
        "archive": w["member"], "digest": w["sha256"], "source": nash_report,
    } for w in stage["comparisons"]]
    gauges = [{
        "kind": "subsequently_verified_stage", "scope": "USGS 03431500 • local stage",
        "stage": [stage["entry"], stage["sampled_peak"], stage["stage_rows"]],
        "source": "https://waterdata.usgs.gov/monitoring-location/USGS-03431500/"
    }]
    payload = {"nashville": warnings + gauges, "nyando": funds}
    src = Path(__file__).resolve().parent
    template = (src / "template.html").read_text()
    for mark, replacement in {
        "@@GATE@@": (src / "gate.js").read_text(),
        "@@DATA@@": json.dumps(payload, sort_keys=True, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c"),
    }.items():
        if template.count(mark) != 1:
            raise ValueError("Missing or repeated template marker")
        template = template.replace(mark, replacement)
    raw = template.encode()
    dest.write_bytes(raw)
    print(hashlib.sha256(raw).hexdigest())

if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
