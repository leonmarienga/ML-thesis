"""Exercise WSGI call boundary directly: no web server, sockets, people or network."""
import io
import json
from concurrent.futures import ThreadPoolExecutor
from app import TabletopApp
from gateway import FixtureGateway

def harness():
    fixture = FixtureGateway()
    ticks = {k:0 for k in fixture.sessions}
    app = TabletopApp(ticks.__getitem__, fixture)

    def request(key, doc=None, raw=None, **env):
        raw = json.dumps(doc).encode() if raw is None else raw
        fields = {"PATH_INFO":"/fictional/dispatch","REQUEST_METHOD":"POST",
                  "CONTENT_TYPE":"application/json","CONTENT_LENGTH":str(len(raw)),
                  "wsgi.input":io.BytesIO(raw)}
        if key is not None:
            fields["thesis.fictional_fixture"] = key
        fields.update(env)
        state = {}
        def begin(status, headers):
            state["status"], state["headers"] = status, dict(headers)
        body = b"".join(app(fields,begin))
        assert int(state["headers"]["Content-Length"]) == len(body)
        assert state["headers"]["Cache-Control"] == "no-store, private"
        return int(state["status"].split()[0]),json.loads(body)
    return fixture,ticks,request

H,X = "fixture-H","fixture-X"
fixture,ticks,request = harness()
review = {"action":"review"}
initial = {"action":"initial","shipments":[[1,2]]}
final = {"action":"final","shipments":[[1,2]]}
checks = [
    (403, request(None,review,HTTP_THESIS_FICTIONAL_FIXTURE=X)),
    (403, request("other",review)),
    (404, request(H,review,QUERY_STRING="arm=hybrid")),
    (405, request(H,review,REQUEST_METHOD="GET")),
    (415, request(H,review,CONTENT_TYPE="text/plain")),
    (400, request(H,raw=b'{"action":"review","action":"initial"}')),
    (400, request(H,raw=b'{"action":"initial","shipments":[[0,NaN]]}')),
    (400, request(H,raw=b'\xff')),
    (400, request(H,raw=b'{}',CONTENT_LENGTH="9")),
    (413, request(H,raw=b'{}',CONTENT_LENGTH="4097")),
    (400, request(H,{"action":"review","arm":"hybrid"})),
    (400, request(H,{"action":"review","timestamp":30000})),
    (400, request(H,{"action":"review","fixture":X})),
]
for expected,response in checks:
    assert response[0]==expected and "recommendation" not in response[1] and len(response[1])==1

for k in (H,X):
    assert request(k,initial)==(200,{"status":"initial_recorded"})
    ticks[k]=29999
    assert request(k,review)==(200,{"status":"review_locked"})
    ticks[k]=30000
    for _ in range(3):
        code,body=request(k,review)
        assert code==200 and body["status"]=="review"
        assert ("recommendation" in body)==(k==X)
    if k==H:
        # Header is ignored even when the actual trusted context is human-only.
        assert request(k,review,HTTP_THESIS_FICTIONAL_FIXTURE=X)==(200,{"status":"review"})
    assert request(k,final)==(200,{"status":"final_recorded"})
    assert request(k,review)==(200,{"status":"already_closed"})
assert fixture.outcome(H)==fixture.outcome(X)
assert fixture.outcome(H)["primary"]==[1,3]

fixture,ticks,request = harness()
request(H,initial)
ticks[H]=60000
assert request(H,final)==(200,{"status":"timed_out"})
assert fixture.outcome(H)["primary"] is None
fixture,ticks,request = harness()
request(H,initial)
ticks[H]=30000
with ThreadPoolExecutor(4) as pool:
    outputs=list(pool.map(lambda _: request(H,final)[1]["status"],range(16)))
assert outputs.count("final_recorded")==1 and outputs.count("already_closed")==15
print(f"{len(checks)} malformed or unavailable requests; matched arms; {len(outputs)} concurrent retries; distinct timeout")
