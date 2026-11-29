"""Arithmetic and provenance guard for printed cargo totals (not shipment validation)."""
import csv
import json
from decimal import Decimal
from pathlib import Path

with (Path(__file__).parent / "claims.tsv").open() as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
assert len(rows) == 23
by_id = {row["id"]: row for row in rows}
assert len(by_id) == len(rows)
for row in rows:
    assert all(row.values())
    assert row["url"].startswith("https://logcluster.org/")
    assert Decimal(row["value"]) > 0

def value(key, unit="metric_ton"):
    row = by_id[key]
    assert row["unit"] == unit
    return Decimal(row["value"])

assert value("monthly-overview-total") == value("monthly-overview-head-air-mass") + value("monthly-overview-road")
assert value("infographic-total") == sum(value(f"infographic-{mode}") for mode in ("air", "road", "drone"))
assert value("monthly-overview-requests", "service_requests") == value("monthly-overview-consignments", "consignments")
assert value("monthly-overview-head-air-count", "rotations") != value("monthly-overview-body-air-count", "rotations")
assert value("sep25-road-dhunche") > value("monthly-overview-body-road-dhunche")
assert value("infographic-air") == value("nov03-air-mass")
print(json.dumps({
    "printed_claims": len(rows),
    "matched_arithmetic_totals": 2,
    "do_not_join": ["request_and_consignment_counts", "overview_air_scopes", "dhunche_road_scopes", "october_november_air_totals"],
    "unit_of_record": "published_summary_claim",
}, indent=2))
