"use strict";
(() => {
  const get = id => document.getElementById(id);
  const traces = JSON.parse(get("embedded-traces").textContent);
  const arm = get("arm"), next = get("advance"), reset = get("reset");
  const audit = get("audit"), toggle = get("audit-toggle"), timeline = get("timeline");
  let shown = 1;
  let open = false;
  const append = (parent, tag, text) => {
    const child = document.createElement(tag);
    if (text !== undefined) child.textContent = text;
    parent.appendChild(child);
    return child;
  };
  const allocation = (parent, matrix, zones) => {
    const list = append(parent, "ul");
    matrix[0].forEach((units, i) => append(list, "li", zones[i]+": "+units+" kits shipped"));
  };
  const reason = {
    availability_unverified:"no verified availability time",after_cutoff:"available after cutoff",
    not_verified_as_state:"plan, not verified route state",superseded:"earlier eligible version superseded"
  };
  function render() {
    const trace = traces[arm.value];
    const e = trace.events[0].evidence;
    timeline.replaceChildren();
    const label = {assisted:"Assisted script",unaided:"Unaided script",automated:"Automated comparator"};
    get("status").textContent = label[arm.value] + " • Phase " + shown + " of " + trace.events.length;
    for (const step of trace.events.slice(0,shown)) {
      const section = append(timeline, "section");
      if (step.type === "evidence_locked") {
        append(section,"h2","Fixed evidence and cutoff");
        append(section,"p", e.scenario+" • Available no later than "+e.cutoff_utc);
        append(section,"p",e.fictional_priority);
        const ul = append(section,"ul");
        const c = e.case_input;
        e.zones.forEach((zone,i) => append(ul,"li",zone+": need "+c.need[0][i]+" kits, route capacity "+c.route[i]+
          ", "+(c.arrival_bp[0][i]/100)+"% in-horizon arrival in this fictional case"));
        append(section,"p","Total stock: "+c.stock[0]+" kits; handling limit: "+c.handling+".");
        const dl = append(section,"details");
        append(dl,"summary","Included evidence and availability");
        e.sources.forEach(row=>append(dl,"p",row.id+" • "+row.available_utc+" • verified within fictional case"));
        append(dl,"code",step.evidence_sha256);
      } else if (step.type === "scripted_initial_commitment") {
        append(section,"h2","Scripted initial commitment");
        append(section,"p","This fictional initial plan precedes the assisted recommendation.");
        allocation(section,step.submission.shipments,e.zones);
      } else if (step.type === "optimizer_recommendation") {
        append(section,"h2","Optimizer recommendation");
        append(section,"p","Bounded exact search; not a trained AI model. Maximize minimum coverage, then weighted delivered service under the same constraints.");
        allocation(section,step.submission.shipments,e.zones);
      } else if (step.type === "scripted_override") {
        append(section,"h2","Scripted override reason");
        append(section,"p",step.reason);
        append(section,"p","A fictional preference, not new route evidence or an observed human decision.");
      } else if (step.type === "selected_dispatch") {
        append(section,"h2","Selected dispatch (simulated only)");
        allocation(section,step.submission.shipments,e.zones);
        const p = step.score;
        const frac = pair => pair[1] === 1 ? String(pair[0]) : pair.join("/");
        append(section,"p","Feasibility: "+(p.feasible?"passes":"fails")+" • Minimum coverage: "+frac(p.primary)+
          " • Weighted service units delivered: "+frac(p.weighted_delivered));
        append(section,"p",step.score_note);
      }
    }
    next.disabled = shown === trace.events.length;
    toggle.hidden = !next.disabled;
    audit.hidden = !next.disabled || !open;
    toggle.setAttribute("aria-expanded",String(!audit.hidden));
    toggle.textContent = audit.hidden ? "Show excluded-evidence audit" : "Hide excluded-evidence audit";
    audit.replaceChildren();
    if (!audit.hidden) {
      append(audit,"h2","Reviewer audit only");
      append(audit,"p","These records did not affect the case, recommendation or score. No excluded values are displayed.");
      const ul = append(audit,"ul");
      trace.review_only_excluded_evidence.forEach(row=>append(ul,"li",row.id+" • "+reason[row.excluded_because]));
    }
  }
  next.addEventListener("click",()=>{ if (!next.disabled) shown++; render(); });
  reset.addEventListener("click",()=>{ shown=1; open=false; render(); });
  arm.addEventListener("change",()=>{ shown=1; open=false; render(); });
  toggle.addEventListener("click",()=>{ if (!toggle.hidden) open=!open; render(); });
  render();
})();
