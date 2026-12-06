"use strict";
function minuteUTC(value) {
  if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:00Z$/.test(value)) return NaN;
  const parsed = Date.parse(value);
  return Number.isFinite(parsed) && new Date(parsed).toISOString().replace(".000Z","Z") === value ? parsed : NaN;
}
function admitted(record, cutoff, context) {
  const received = minuteUTC(record.receipt?.utc);
  const boundary = minuteUTC(cutoff);
  return record.receipt?.verified === true &&
    typeof context === "string" && context.length > 0 &&
    record.receipt.context === context &&
    typeof record.receipt.provenance === "string" && record.receipt.provenance.trim().length > 0 &&
    Number.isFinite(received) && Number.isFinite(boundary) && received <= boundary;
}
if (typeof module !== "undefined") module.exports = {admitted};
