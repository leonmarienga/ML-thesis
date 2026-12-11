"""Create a sibling offline viewer from the exact sealed viewer bytes."""
import hashlib
from pathlib import Path
import sys

BASE = "1516cbebdd6040838bc417b407849196b97b6beb5656f4e54fe54dc753710d01"
source, dest = map(Path,sys.argv[1:])
raw = source.read_bytes()
if hashlib.sha256(raw).hexdigest() != BASE:
    raise SystemExit("Refusing an unpinned base viewer")
s = raw.decode("utf8")


def replace(old,new):
    global s
    if s.count(old)!=1:
        raise SystemExit("Expected exactly one build anchor")
    s=s.replace(old,new)


replace('<a id="export" download="fictional-route-comparison.json">Download this comparison (JSON)</a>',
        '<a id="export" download="fictional-route-comparison-v1.json" aria-describedby="export-help">Download this comparison (JSON)</a>\n'
        '<p id="export-help" class="small">Version 1 includes the assumptions and scores needed to replay this fictional scenario offline.</p>')
replace("let downloadUrl;", '''const model = {
  assessmentUnit:"single dispatch to two fictional zones",
  quantityUnit:"fictional relief units",
  zones:[{id:"A",demand:10},{id:"B",demand:10}],
  sharedStock:10, stockCost:{protected:2,contingent:1}, protectedCapPerZone:2,
  dispatchRecourse:false, protectedArrivesInAllStates:true, contingentRequiresLocalRoute:true,
  halfNeedThreshold:{numerator:1,denominator:2},
  totalCoverage:"total delivered divided by total demand",
  leastZoneCoverage:"minimum delivered share of the two zone demands",
  probabilityDenominatorMeaning:"common denominator for all route-state weights",
  worstSupport:"all allowed joint opening probabilities at fixed route marginals",
  guaranteeSupport:"all four modeled route states, including zero-weight states"
};
let downloadUrl;''')
replace('studyCommit:"96db84bff3f642eee52efbfea56a720f00f4e6ef"};',
        'studyCommit:"96db84bff3f642eee52efbfea56a720f00f4e6ef",\n'
        '    schema:"thesis.fictional-route-comparison.v1", baseViewerSha256:"'+BASE+'",\n'
        '    model, scenarioOpen:[[false,false],[true,false],[false,true],[true,true]]};')
dest.write_bytes(s.encode("utf8"))
