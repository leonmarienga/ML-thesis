"""No listeners: run fictional requests against the WSGI validator."""
from collections import Counter
from contextlib import closing
import io
from pathlib import Path
import sqlite3
import sys
import tempfile
from wsgiref.util import setup_testing_defaults
from wsgiref.validate import validator

sys.path.insert(0,str(Path(__file__).resolve().parent))
from gateway import AI, HUMAN, HYBRID, AssignedFixture, Gateway, decode, pins, wire

VARIANTS={"accept_all":("accept",)*3,
          "override_and_missing":((1,2),(1,0),None),
          "infeasible_first":((6,0),"accept",(1,1))}
ARMS=(HUMAN,AI,HYBRID)
HUMAN_PLAN=((2,2),(2,0),(1,1))
PACKETS=("RED","BLUE","GREEN")
BASE=(Path(__file__).resolve().parent/"inputs")

def main(path):
    refs={(v,a):AssignedFixture(i,a) for i,(v,a) in enumerate(
        ((v,a) for v in VARIANTS for a in ARMS),1)}
    new=lambda:Gateway(path,tuple(refs.values()))
    counts=Counter()
    responses=Counter()
    # Distinguish private state/audit from the public WSGI call.
    def render(g,ref,obj,code,keys):
        env={}
        setup_testing_defaults(env)
        raw=obj if isinstance(obj,bytes) else wire(obj).encode()
        env.update(REQUEST_METHOD="POST",PATH_INFO="/fixture",CONTENT_TYPE="application/json",
                   CONTENT_LENGTH=str(len(raw)),QUERY_STRING="")
        env["wsgi.input"]=io.BytesIO(raw)
        if ref is not None:
            env["rq5.assigned_fixture"]=ref
        meta=[]
        def start(s,h,exc_info=None):
            meta.extend((s,dict(h)))
            return lambda b:None
        result=validator(g)(env,start)
        try:
            body=decode(b"".join(result))
        finally:
            result.close()
        assert int(meta[0].split()[0])==code,(obj,meta,body)
        assert set(body)==set(keys) and set(meta[1])=={"Content-Type","Cache-Control","Content-Length"}
        assert meta[1]["Cache-Control"]=="private, no-store"
        assert not ({"scores","primary","weighted_delivered","ordinal","arm","draft"} & set(body))
        responses[str(code)]+=1
        return body
    def snapshot():
        with closing(sqlite3.connect(path)) as c:
            return (c.execute("SELECT * FROM sessions ORDER BY ordinal").fetchall(),
                    c.execute("SELECT * FROM terms ORDER BY ordinal,slot").fetchall())

    g=new()
    start=snapshot()
    ref=refs[("accept_all",HYBRID)]
    render(g,None,{"op":"state"},403,("error",))
    render(g,AssignedFixture(ref.ordinal,HYBRID),{"op":"state"},403,("error",))
    render(g,refs[("accept_all",AI)],{"op":"state"},403,("error",))
    render(g,ref,{"op":"state","arm":HUMAN},400,("error",))
    render(g,ref,b'{"op":"state","op":"state"}',400,("error",))
    render(g,ref,{"op":"initial","packet":"RED","q":[True,0]},400,("error",))
    render(g,ref,{"op":"missing","packet":"RED"},400,("error",))
    render(g,ref,{"op":"review","packet":"RED"},409,("error",))
    render(g,ref,{"op":"final","packet":"RED","q":[0,0]},409,("error",))
    assert snapshot()==start
    counts["unchanged_preflight_denials"]=9

    for i,packet in enumerate(PACKETS):
        for v,directives in VARIANTS.items():
            for arm in (HYBRID,HUMAN,AI):
                ref=refs[(v,arm)]
                g=new()
                if arm==AI:
                    a=g.private(ref,"compute",packet)
                    before=snapshot()
                    assert a[0]==200 and new().private(ref,"compute",packet)==a and snapshot()==before
                    counts["private_ai_closes"]+=1
                    continue
                state=render(g,ref,dict(op="state"),200,("packet","stock","phase"))
                assert state["packet"]==packet and state["phase"]=="initial"
                if i+1<len(PACKETS):
                    before=snapshot()
                    render(g,ref,dict(op="initial",packet=PACKETS[i+1],q=[0,0]),409,("error",))
                    assert snapshot()==before
                    counts["future_packet_denials"]+=1
                render(g,ref,dict(op="initial",packet=packet,q=[0,0]),200,("status",))
                g=new()
                r=render(g,ref,dict(op="review",packet=packet),200,
                         ("status","advice") if arm==HYBRID else ("status",))
                assert r["status"]=="second_look"
                counts["resumed_reviews"]+=1
                counts["hybrid_reviews" if arm==HYBRID else "unaided_reviews"]+=1
                q=(list(HUMAN_PLAN[i]) if arm==HUMAN else
                   (r["advice"] if directives[i]=="accept" else directives[i]))
                if q is None:
                    a=g.private(ref,"missing",packet)
                    before=snapshot()
                    assert a==(200,{"packet":packet,"status":"missing"})
                    assert new().private(ref,"missing",packet)==a and snapshot()==before
                    counts["private_missing_closes"]+=1
                else:
                    row=dict(op="final",packet=packet,q=list(q))
                    a=render(g,ref,row,200,("packet","status"))
                    before=snapshot()
                    variant_wire=("  "+wire(dict(reversed(list(row.items()))))+"  ").encode()
                    assert render(new(),ref,variant_wire,200,("packet","status"))==a
                    assert snapshot()==before
                    counts["manual_final_retries"]+=1
                    render(new(),ref,dict(row,q=[(q[0]+1)%21,q[1]]),409,("error",))
                    assert snapshot()==before
                    counts["changed_final_denials"]+=1
                before=snapshot()
                render(new(),ref,dict(op="review",packet=packet),409,("error",))
                assert snapshot()==before
                counts["closed_review_denials"]+=1

    sessions,terms=snapshot()
    observed={v:{} for v in VARIANTS}
    for (v,arm),ref in refs.items():
        rows=[decode(row[4]) for row in terms if row[0]==ref.ordinal]
        cursor=[row for row in sessions if row[0]==ref.ordinal]
        assert len(rows)==3 and cursor==[(ref.ordinal,arm,3,rows[-1]["after"],"done",None,None)]
        observed[v][arm]=rows
    assert observed==decode((BASE/"PLANS.json").read_text())
    assert counts==dict(unchanged_preflight_denials=9,future_packet_denials=12,resumed_reviews=18,
                       hybrid_reviews=9,unaided_reviews=9,private_missing_closes=1,private_ai_closes=9,
                       manual_final_retries=17,changed_final_denials=17,closed_review_denials=18)
    for arm in (AI,HUMAN):
        assert all(x[arm]==observed["accept_all"][arm] for x in observed.values())
    print(wire(dict(scope="fictional_request_fixture",counts=dict(counts),public_responses=dict(responses),
                    terminal_rows=len(terms),ledgers=observed)))

if __name__=="__main__":
    pins()
    with tempfile.TemporaryDirectory(prefix="rq5-sequence-") as d:
        main(Path(d)/"fixture.db")
