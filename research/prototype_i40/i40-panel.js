(function () {
  "use strict";
  const snapshots = Object.freeze({
    initial: "NCDOT reported closure after Hurricane Helene washed out part of the corridor in September 2024. No exact closure hour is established here.",
    restricted: "The temporary March 1 opening provided one lane each way. On the NC side, NCDOT posted 35 mph, allowed standard 18-wheelers and excluded wide loads.",
    reclosed: "TDOT reported both directions closed after a June 18 slide. Its eastbound closure point was TN mile marker 447, and its westbound closure point was NC mile marker 7."
  });
  function evaluate(phase, load, dir) {
    if (!Object.hasOwn(snapshots, phase) || !["east", "west"].includes(dir))
      return ["Not authorized: evidence is missing.", "No verified state or direction for this selection."];
    if (phase !== "restricted")
      return ["Blocked: corridor closed to traffic.", snapshots[phase]];
    if (load === "standard")
      return ["Eligible under the reported temporary restrictions.", snapshots[phase]];
    if (load === "wide")
      return ["Blocked: wide loads were excluded.", snapshots[phase]];
    return ["Not authorized: vehicle class is unverified.", snapshots[phase]];
  }
  const ids = ["i40-phase", "i40-load", "i40-dir"];
  const fields = ids.map(id => document.getElementById(id));
  function update() {
    const [result, detail] = evaluate(...fields.map(field => field.value));
    document.getElementById("i40-result").textContent = result;
    document.getElementById("i40-detail").textContent = detail;
  }
  fields.forEach(field => field.addEventListener("change", update));
  update();
})();
