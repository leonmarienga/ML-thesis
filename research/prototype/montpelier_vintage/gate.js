"use strict";
const decisions = (() => {
  function instant(s) {
    if (typeof s !== "string" || !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$/.test(s)) return NaN;
    const v = Date.parse(s);
    return Number.isFinite(v) && new Date(v).toISOString().replace(".000Z","Z") === s ? v : NaN;
  }
  function admission(r, c) {
    if (!r || !c || !["historical", "synthetic_test"].includes(c.world) ||
        !c.context || !c.station || !c.edition || !c.recipient ||
        r.world !== c.world || r.context !== c.context || r.station !== c.station) return "wrong_context";
    const sample = instant(r.sample), cutoff = instant(c.cutoff);
    if (!Number.isFinite(sample) || !Number.isFinite(cutoff)) return "unknown_clock";
    if (sample > cutoff) return "after_cutoff";
    if (!r.version || !Array.isArray(c.allow) || !c.allow.includes(r.version) ||
        r.role !== "source_observation" || r.edition !== c.edition) return "wrong_version";
    if (r.parameter!=="00065" || r.unit!=="ft" || typeof r.value!=="string" ||
        !/^-?\d+(?:\.\d+)?$/.test(r.value) || !Number.isFinite(Number(r.value))) return "invalid_value";
    const t = r.receipt;
    if (!t || t.kind !== "verified_receipt" || !t.evidence || t.recipient !== c.recipient ||
        t.version !== r.version || t.world !== c.world || t.context !== c.context) return "no_exact_receipt";
    const received = instant(t.at);
    if (!Number.isFinite(received) || received < sample) return "invalid_receipt_clock";
    if (received > cutoff) return "receipt_after_cutoff";
    return "eligible";
  }
  function feature(records, context) {
    const rows = records.map(r => ({version: r.version, code: admission(r, context)}));
    const eligible = records.filter((r, i) => rows[i].code === "eligible");
    return {rows, code: eligible.length === 1 ? "eligible" :
      eligible.length === 0 ? "abstain" : "unresolved_versions",
      value: eligible.length === 1 ? eligible[0].value : null};
  }
  return Object.freeze({instant, admission, feature});
})();
if (typeof module !== "undefined") module.exports = decisions;
