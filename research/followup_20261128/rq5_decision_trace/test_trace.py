"""Subprocess and invariant tests for the actual replay CLI and generated viewer."""
from copy import deepcopy
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import trace

def cli(*args, expect=True):
    result = subprocess.run([sys.executable,"-I","-S",str(trace.HERE/"trace.py"),*args],capture_output=True,text=True,timeout=30)
    assert (result.returncode==0) == expect, result.stderr
    return json.loads(result.stdout) if expect else result.stderr

class Spy:
    calls = 0
    def __init__(self,base):
        self.base=base
    def solve(self,case):
        self.calls+=1
        return self.base.solve(case)

def main():
    scorer, optimizer = trace.dependencies(trace.COMMON)
    fixture = json.loads((trace.HERE/"fixture.json").read_bytes())
    out = {arm:cli("--arm",arm,"--review-exclusions") for arm in trace.ARMS}
    arm_types = {arm:[e["type"] for e in o["events"]] for arm,o in out.items()}
    assert arm_types=={
        "unaided":["evidence_locked","selected_dispatch"],
        "automated":["evidence_locked","optimizer_recommendation","selected_dispatch"],
        "assisted":["evidence_locked","scripted_initial_commitment","optimizer_recommendation","scripted_override","selected_dispatch"]
    }
    assert all(o["participants"]==0 and o["synthetic_only"] is True for o in out.values())
    assert len({o["events"][0]["evidence_sha256"] for o in out.values()})==1
    o=out["assisted"]
    assert o["events"][0]["evidence"]["case_input"]["route"]==[3,4,0]
    assert "2030-01-15T12:00:00Z" in [r["available_utc"] for r in o["events"][0]["evidence"]["sources"]]
    for arm,t in out.items():
        for i in range(1,len(t["events"])+1):
            partial=cli("--arm",arm,"--through",str(i))
            assert partial["events"]==t["events"][:i]
            assert "review_only_excluded_evidence" not in partial
    assert "full arm replay" in cli("--arm","assisted","--through","2","--review-exclusions",expect=False)
    assert "out of range" in cli("--arm","unaided","--through","3",expect=False)
    selected={a:t["events"][-1]["submission"]["shipments"][0] for a,t in out.items()}
    assert selected=={"unaided":[3,2,0],"automated":[3,3,0],"assisted":[2,4,0]}
    scores={a:t["events"][-1]["score"] for a,t in out.items()}
    expected={"unaided":[9,2],"automated":[21,4],"assisted":[5,1]}
    assert all(s["weighted_delivered"]==expected[a] and s["primary"]==[0,1] and s["feasible"] is True for a,s in scores.items())
    assert o["events"][2]==out["automated"]["events"][1] and o["events"][3]["not_evidence_update"] is True
    excluded={r["id"]:r["excluded_because"] for r in o["review_only_excluded_evidence"]}
    assert set(excluded.values())=={"availability_unverified","after_cutoff","not_verified_as_state"}
    assert all("value" not in r for r in o["review_only_excluded_evidence"])
    new=deepcopy(fixture)
    for r in new["evidence"]:
        if r["id"] in excluded:
            r["value"]=1_000_000
    assert all(trace.produce(new,a,scorer,optimizer)["events"]==t["events"] for a,t in out.items())
    changed=deepcopy(fixture)
    changed["evidence"]=[r for r in changed["evidence"] if r["id"]!="island-closure"]
    try:
        trace.snapshot(changed)
    except ValueError as e:
        assert "no dispatch trace" in str(e)
    else:
        raise ValueError("Missing route evidence did not fail closed")
    same_time=deepcopy(fixture)
    for r in same_time["evidence"]:
        if r["id"]=="hill-untimed-report":
            r["available_utc"]="2030-01-15T12:00:00Z"
    try:
        trace.snapshot(same_time)
    except ValueError as e:
        assert "Ambiguous" in str(e)
    else:
        raise ValueError("Ambiguous evidence did not fail closed")
    spy=Spy(optimizer)
    trace.produce(fixture,"unaided",scorer,spy)
    trace.produce(fixture,"automated",scorer,spy,1)
    trace.produce(fixture,"assisted",scorer,spy,2)
    assert spy.calls==0
    trace.produce(fixture,"assisted",scorer,spy,3)
    assert spy.calls==1
    edited_override=deepcopy(fixture)
    edited_override["scripts"]["assisted"]["selected"]=[[1,4,0]]
    assert trace.produce(edited_override,"unaided",scorer,optimizer)==out["unaided"]
    assert trace.produce(edited_override,"automated",scorer,optimizer)==out["automated"]
    assert trace.produce(edited_override,"assisted",scorer,optimizer,3)["events"]==out["assisted"]["events"][:3]

    with TemporaryDirectory(dir=trace.HERE,prefix="trace-test-") as d:
        temp=Path(d)
        for name in trace.PINS:
            shutil.copy2(trace.COMMON/name,temp/name)
        with (temp/"score_dispatch.py").open("a") as f:
            f.write("\n# deliberate tamper test\n")
        assert "Unrecognized dependency hash" in cli("--dependencies",str(temp),expect=False)
        target=temp/"fresh.html"
        subprocess.run([sys.executable,"-I","-S",str(trace.HERE/"build_viewer.py"),str(target)],check=True,capture_output=True,timeout=30)
        assert target.read_bytes()==(trace.HERE/"index.html").read_bytes()
        payload=re.search(r'<script id="embedded-traces" type="application/json">(.*?)</script>',target.read_text())[1]
        assert json.loads(payload)==out
        staged = temp/"research"/"followup_20261128"/"rq5_decision_trace"
        staged.mkdir(parents=True)
        common = staged.with_name("rq5_common_score")
        common.mkdir()
        for name in ("trace.py","build_viewer.py","viewer_template.html","viewer.js","fixture.json"):
            shutil.copy2(trace.HERE/name,staged/name)
        for name in trace.PINS:
            shutil.copy2(trace.COMMON/name,common/name)
        gh_cli=subprocess.check_output([sys.executable,"-I","-S","trace.py","--arm","assisted","--review-exclusions"],
                                      cwd=staged,text=True,timeout=30)
        assert json.loads(gh_cli)==out["assisted"]
        subprocess.run([sys.executable,"-I","-S","build_viewer.py","index.html"],
                       cwd=staged,check=True,capture_output=True,timeout=30)
        assert (staged/"index.html").read_bytes()==target.read_bytes()
        node=shutil.which("node")
        viewer=subprocess.check_output([node,str(trace.HERE/"test_viewer.cjs"),str(target)],text=True,timeout=30).strip() if node else "not run: Node unavailable"
    receipt={"scope":"fictional trace only","participants":0,"cli_prefixes_tested":sum(len(x["events"]) for x in out.values()),
             "evidence_sha256":o["events"][0]["evidence_sha256"],"selected_dispatch":selected,"scored_outputs":scores,
             "exclusion_reasons":excluded,"passed":["cutoff equality","late/planned/unverified values cannot alter decisions",
             "fails closed without timely verified record or with ambiguous same-time evidence","no advice before commitment",
             "unaided and automated unchanged after assisted override change","source digest rejects tampering","identical viewer rebuild","fresh GitHub-style underscore paths"],"viewer":viewer}
    print(json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2))

if __name__=="__main__":
    main()
