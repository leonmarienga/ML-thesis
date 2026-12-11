"""Fictional request adapter only; no real identities, timing or listeners."""
import hashlib
import importlib
import json
from pathlib import Path
import sqlite3
import sys
from contextlib import closing
from dataclasses import dataclass

ROOT=Path(__file__).resolve().parent
PINS={
    "cards.json":"0e3f4ad7e2726c51f4e86a36f3fe1f2d7e4d0d9f802cd1aabba52cbe2f88a738",
    "policy.py":"9a817deface1f3124ed55e2e9b3df2cc1a133dd0c60d8bb57fb2a0403e82a7bc",
    "score_dispatch.py":"e9fd8c3ac52691944a07ff099f723675edda946f49a63c0e517cff341d5d913f",
    "PLANS.json":"41e530cffb3de014be5951532576de55911c77c19ad0fd8c428c80b383633545",
}
HUMAN="human_only"
HYBRID="hybrid"
AI="ai_only"
FIELDS={"state":{"op"},"initial":{"op","packet","q"},
        "review":{"op","packet"},"final":{"op","packet","q"}}
HEADERS=[("Content-Type","application/json; charset=utf-8"),
         ("Cache-Control","private, no-store")]
INITIAL=8

def pins():
    for f,h in PINS.items():
        if hashlib.sha256((ROOT/"inputs"/f).read_bytes()).hexdigest()!=h:
            raise ValueError(f"unverified fixture input: {f}")

def wire(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"))

def unique(pairs):
    result={}
    for name,value in pairs:
        if name in result:
            raise ValueError("duplicate field")
        result[name]=value
    return result

def decode(text):
    return json.loads(text,object_pairs_hook=unique)
def enc(row):
    return wire(row)

@dataclass(frozen=True)
class AssignedFixture:
    ordinal: int
    arm: str

class Gateway:
    def __init__(self,path,assignments):
        pins()
        if str(ROOT/"inputs") not in sys.path:
            sys.path.insert(0,str(ROOT/"inputs"))
        self.policy=importlib.import_module("policy")
        self.cards=json.loads((ROOT/"inputs"/"cards.json").read_text())
        self.by_packet={c["name"]:i for i,c in enumerate(self.cards)}
        self.assignments={id(ref):ref for ref in assignments}
        self.path=path
        with closing(sqlite3.connect(path)) as c, c:
            c.execute("""CREATE TABLE IF NOT EXISTS sessions (
              ordinal INTEGER PRIMARY KEY, arm TEXT NOT NULL, slot INTEGER NOT NULL,
              stock INTEGER NOT NULL CHECK(stock>=0), phase TEXT NOT NULL,
              draft TEXT, advice TEXT)""")
            c.execute("""CREATE TABLE IF NOT EXISTS terms (
              ordinal INTEGER NOT NULL, slot INTEGER NOT NULL, receipt TEXT NOT NULL,
              request TEXT NOT NULL, row TEXT NOT NULL, PRIMARY KEY(ordinal,slot))""")
            for ref in assignments:
                c.execute("INSERT OR IGNORE INTO sessions VALUES (?,?,0,?,'initial',NULL,NULL)",
                          (ref.ordinal,ref.arm,INITIAL))
                if c.execute("SELECT arm FROM sessions WHERE ordinal=?",(ref.ordinal,)).fetchone()!=(ref.arm,):
                    raise ValueError("fixture assignment changed")
    def resolve(self,ref):
        return self.assignments.get(id(ref)) is ref and type(ref) is AssignedFixture
    def __call__(self,env,start):
        ref=env.get("rq5.assigned_fixture")
        def response(code,data):
            labels={200:"OK",400:"Bad Request",403:"Forbidden",409:"Conflict"}
            body=wire(data).encode()
            start(f"{code} {labels[code]}",[*HEADERS,("Content-Length",str(len(body)))])
            return [body]
        if not self.resolve(ref) or ref.arm==AI:
            return response(403,{"error":"not_assigned"})
        if (env.get("REQUEST_METHOD")!="POST" or env.get("PATH_INFO")!="/fixture"
                or env.get("QUERY_STRING") or env.get("CONTENT_TYPE")!="application/json"):
            return response(400,{"error":"request"})
        try:
            n=int(env.get("CONTENT_LENGTH",""))
            if not 0<n<=256:
                raise ValueError("length")
            raw=env["wsgi.input"].read(n)
            if len(raw)!=n:
                raise ValueError("length")
            obj=decode(raw.decode())
            if type(obj) is not dict or type(obj.get("op")) is not str or set(obj)!=FIELDS.get(obj["op"]):
                raise ValueError("fields")
            if "packet" in obj and (type(obj["packet"]) is not str or obj["packet"] not in self.by_packet):
                raise ValueError("packet")
            if "q" in obj and (type(obj["q"]) is not list or len(obj["q"])!=2
                               or any(type(q) is not int or not 0<=q<=20 for q in obj["q"])):
                raise ValueError("quantity")
        except (ValueError, KeyError):
            return response(400,{"error":"request"})
        code,result=self.step(ref,obj)
        return response(code,result)

    def private(self,ref,op,packet):
        if not self.resolve(ref) or not ((ref.arm==AI and op=="compute") or
                                         (ref.arm in (HUMAN,HYBRID) and op=="missing")):
            raise ValueError("invalid fixture harness invocation")
        return self.step(ref,dict(op=op,packet=packet))

    def step(self,ref,obj):
        with closing(sqlite3.connect(self.path,isolation_level=None)) as c:
            c.execute("BEGIN IMMEDIATE")
            try:
                answer=self.transition(c,ref,obj)
                c.execute("COMMIT")
                return answer
            except Exception:
                c.execute("ROLLBACK")
                raise
    def transition(self,c,ref,obj):
        slot,stock,phase,draft,advice=c.execute(
            "SELECT slot,stock,phase,draft,advice FROM sessions WHERE ordinal=?",(ref.ordinal,)).fetchone()
        op=obj["op"]
        if op=="state":
            return 200,dict(packet=None if slot==len(self.cards) else self.cards[slot]["name"],
                            stock=stock,phase=phase)
        index=self.by_packet[obj["packet"]]
        if op in ("final","compute","missing"):
            old=c.execute("SELECT request,receipt FROM terms WHERE ordinal=? AND slot=?",
                          (ref.ordinal,index)).fetchone()
            if old:
                return (200,json.loads(old[1])) if old[0]==enc(obj) else (409,{"error":"conflict"})
        if index!=slot:
            return 409,{"error":"packet"}
        args=(ref.ordinal,)
        if op=="initial":
            if phase!="initial":
                return 409,{"error":"phase"}
            c.execute("UPDATE sessions SET phase='review',draft=? WHERE ordinal=?",(enc(obj["q"]),*args))
            return 200,{"status":"draft_saved"}
        card=self.cards[slot]
        if op=="review":
            if phase not in ("review","final"):
                return 409,{"error":"phase"}
            if phase=="review":
                advice=list(self.policy.choose(card,stock,"point")) if ref.arm==HYBRID else None
                c.execute("UPDATE sessions SET phase='final',advice=? WHERE ordinal=?",(enc(advice),*args))
            else:
                advice=json.loads(advice)
            result={"status":"second_look"}
            if ref.arm==HYBRID:
                result["advice"]=advice
            return 200,result
        if (op=="final" and phase!="final") or (op=="compute" and phase!="initial"):
            return 409,{"error":"phase"}
        if op=="missing":
            q,status=None,"missing"
        else:
            q=obj["q"] if op=="final" else list(self.policy.choose(card,stock,"point"))
            feasible=self.policy.score(self.policy.case(card,stock,card["upper"]),
                                       self.policy.submitted(q))["feasible"]
            status="dispatched" if feasible else "infeasible"
        after=stock-sum(q) if status=="dispatched" else stock
        receipt={"packet":card["name"],"status":status}
        row=dict(receipt,before=stock,after=after,requested=q,review_advice=json.loads(advice) if advice else None)
        next_phase="done" if slot+1==len(self.cards) else "initial"
        c.execute("INSERT INTO terms VALUES (?,?,?,?,?)",(ref.ordinal,slot,enc(receipt),enc(obj),enc(row)))
        c.execute("UPDATE sessions SET slot=?,stock=?,phase=?,draft=NULL,advice=NULL WHERE ordinal=?",
                  (slot+1,after,next_phase,ref.ordinal))
        return 200,receipt
