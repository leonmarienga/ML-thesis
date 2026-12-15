# Road-map vintage: equal arrival rates can hide different decisions

**RQ4, synthetic and deterministic.** This extends the route-evidence work by testing map availability and actual route state as separate inputs to retrospective scoring. It does not revisit the archived policy reproductions. See [fixed protocol](PROTOCOL.md), [full ledger](ledger.csv), and [summary](summary.json).

| Map ingestion lag | Cases | Latest-map advice depends on unseen road | Arrived, cached / latest | Arrived only cached / only latest | Both arrived: latest minus cached travel time |
|---|---:|---:|---:|---:|---|
| 0 minutes | 32 | 24 | 16 / 16 | 6 / 6 | −6 min ×4; −2 min ×2; 0 ×4 |
| 30 minutes | 32 | 32 | 16 / 16 | 8 / 8 | −6 min ×6; −2 min ×2 |

The equally weighted exhaustive masks make the marginal arrival counts equal by construction: each road is open in four of eight masks. That single metric misses 28 paired arrival reversals and 56 cases of dependence on a road absent from the planner's cached edition. Faster travel among the paired arrivals does **not** rescue those results as decision-time evidence. It conditions on both policies succeeding and still includes unavailable geometry. Conversely, the vintage-aware planner also sends vehicles toward some blocked roads: map visibility alone does not establish access. No frequencies estimate a real risk or comparative policy effect.

Two named regression checks: replacing one way ID with two does not remove the physical path when the physical segments remain the same; crossing lines at coincident coordinates do not establish connectivity when they have distinct junction nodes. The fixture provides its own known physical correspondence; actual mapping requires audited lineage, which this experiment does not automate.

## Authentic evidence admission

The [HOT campaign record](https://wiki.openstreetmap.org/wiki/Humanitarian_OSM_Team/Open_Mapping_Hub_Eastern_and_Southern_Africa/Kenya_Floods_2026_HOT_Activation) supports coordinated Kenya mapping starting March 16, 2026. The candidate [Tasking Manager road project](https://tasking.hotosm.org/projects/46800) was inaccessible in web retrieval and returned an HTTP/2 protocol error in the cloud browser on December 15, 2026. The campaign page did not independently confirm that project number. This is an access/provenance hold, not evidence that the project does not exist; no substitute area or OSM outcome was selected and no map archive bytes were read.

[ohsome v2](https://docs.ohsome.org/ohsome-api/v2/reference/api.html) documents snapshot extraction; the [data model](https://docs.ohsome.org/ohsome-api/stable/reference/data_model.html) exposes edit timestamps and separate version geometry. A real pilot must first pin the authoritative area of interest and dates, provider extraction/replication metadata and licensing, consistent clipping, complete-key and topology/geometry checks including node edits and split/merge candidates. A timestamp in the archive is not a dispatcher's receipt timestamp. Physical road passability requires separate contemporaneous evidence. No inference here about Nairobi road access, Ahero, Migori, actual delivery, or FEMA obligations.

## Reproduce

Run `python replay.py && python audit.py && sha256sum -c SHA256SUMS` using Python 3 and standard library only. Two runs produced byte-identical ledger and summary; the separate checker reconstructed all 64 rows' outcome fields from a lookup table independent of graph traversal. No Track A or FY2025 data, people, field routes, or paid computation.
