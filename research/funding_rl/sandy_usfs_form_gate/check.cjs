const rows = require("./forms.json");
function audit(rows) {
  const ids = new Set(rows.map(r=>r.id+":"+r.amendment));
  if (ids.size!==rows.length) throw new Error("duplicate instrument action");
  const dated=rows.filter(r=>r.federalApproval && r.postingDate && r.postingMarker==="IFMIS");
  const nominal=rows.reduce((n,r)=>n+r.amount,0);
  const exactFeatures=rows.filter(r=>r.exactPublicReceipt);
  const mature=rows.filter(r=>r.completeSignedChain);
  const plannedBeforePosting=dated.filter(r=>r.start && r.start<r.postingDate).map(r=>({
    instrument:r.id,days:(Date.parse(r.postingDate)-Date.parse(r.start))/86400000
  }));
  return {namedInstrumentAmountsTotalDiagnosticOnly:nominal,
   datedPostingActionIds:dated.map(r=>r.id),
   datedPostingActionDollars:dated.reduce((s,r)=>s+r.amount,0),
   exactDecisionTimeFeatureRows:exactFeatures.length,
   completeMatureInstrumentChains:mature.length,
   independentEpisodeLabels:0,plannedBeforePosting};
}
function test(rows) {
 const result=audit(rows);
 if(result.namedInstrumentAmountsTotalDiagnosticOnly!==2350000 ||
    result.datedPostingActionIds.join()!=="4085DR-NY-USFS-07" ||
    result.plannedBeforePosting[0]?.days!==8 ||
    result.completeMatureInstrumentChains!==0) throw new Error("archive mismatch");
 const edited=rows.map(r=>r.id.endsWith("-03") ? {...r,postingDate:r.federalApproval} : r);
 if(audit(edited).datedPostingActionIds.length!==1) throw new Error("approval date is not IFMIS evidence");
 const statusOnly=rows.map(r=>({...r,status:"IFMIS Closed"}));
 if(audit(statusOnly).datedPostingActionIds.length!==1) throw new Error("status is not posting evidence");
 let rejected=false;try{audit([...rows,rows[0]])}catch(e){rejected=true}
 if(!rejected) throw new Error("duplicate admitted");
 return result;
}
console.log(JSON.stringify(test(rows),null,2));
