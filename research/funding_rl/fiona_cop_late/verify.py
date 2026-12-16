"""Recompute the descriptive Fiona vintage audit; no network or training."""
import datetime as dt
import json
from pathlib import Path

here = Path(__file__).resolve().parent
raw = json.loads((here / "transcription.json").read_text())
date = dt.date.fromisoformat
stamp = dt.datetime.fromisoformat
assert raw["declaration"] == "DR-4671-PR"
assert len(raw["vintages"]) == len(raw["displayed_total_vectors"]) == 3
previous = raw["march"]
out = []
for snap, open_rows in zip(raw["vintages"], raw["displayed_total_vectors"], strict=True):
    assert stamp(previous["ifmis"]) < stamp(snap["ifmis"]) < stamp(snap["edition"])
    assert snap["receipt"] is None and snap["signed_chain"] is None
    assert len(snap["agency_cells"]) == len(open_rows) == 4
    assert (snap["original"], snap["agencies"]) == (60, 23)
    open_sum = sum(open_rows)
    out.append(dict(
        day=(stamp(snap["ifmis"]).date() - date(raw["declared"])).days,
        edition_lag_days=(stamp(snap["edition"]).date() - stamp(snap["ifmis"]).date()).days,
        open_sum=open_sum,
        summary_less_open=snap["obligated"] - open_sum,
        delta_obligated=snap["obligated"] - previous["obligated"],
        delta_expended=snap["expended"] - previous["expended"],
    ))
    previous = snap
assert out == json.loads((here / "result.json").read_text())
assert out[-1]["delta_obligated"] < 0 < out[-1]["delta_expended"]
assert len({x["open_sum"] for x in out}) == 1
print("All three vintages agree with the independent arithmetic and timing checks.")
