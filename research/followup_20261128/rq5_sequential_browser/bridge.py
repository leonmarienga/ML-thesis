"""Single WSGI request in a fresh process. Only the local harness supplies assignment."""
import io
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from gateway import AssignedFixture, Gateway, HUMAN, HYBRID

refs=[AssignedFixture(1,HUMAN),AssignedFixture(2,HYBRID)]
app=Gateway(sys.argv[2],refs)
raw=sys.stdin.buffer.read(257)
headers={}
def start(status,pairs):
    headers.update(status=int(status.split()[0]), headers=dict(pairs))
ref=refs[{"unaided":0,"advised":1}[sys.argv[3]]]
body=b"".join(app({"rq5.assigned_fixture":ref,"PATH_INFO":"/fixture","REQUEST_METHOD":"POST",
                   "CONTENT_TYPE":"application/json","CONTENT_LENGTH":str(len(raw)),"wsgi.input":io.BytesIO(raw)}, start))
headers["body"]=json.loads(body)
print(json.dumps(headers))
