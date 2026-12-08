"""Build an offline, fixture-only proof consuming the archived export gate."""
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
GATE_DIR = ROOT.parent / 'export_lanes'
if not GATE_DIR.is_dir():
    GATE_DIR = ROOT.parent / 'export-lanes'  # workspace naming
sys.path.insert(0, str(GATE_DIR))
from gate import gate

FIXTURE_SHA = 'd04bddcb5237f0ffa769415da9efb7fbe344c134279ab1c22753e5cba663131a'
CUT = '2024-08-01T09:10:00Z'
CASES = (
    ('At-cutoff copy', 'event_brief', ['demo-forecast']),
    ('Later correction', 'event_brief', ['demo-correction']),
    ('Post-event survey', 'archive', ['demo-survey']),
    ('Fictional policy', 'simulation', ['demo-policy']),
    ('Mixed brief', 'event_brief', ['demo-forecast','demo-policy']),
)
LABEL = {
    'historical_event_brief': 'Historical brief structure (fixture)',
    'retrospective_archive': 'Retrospective archive structure (fixture)',
    'fictional_policy_comparison': 'Fictional policy comparison',
}

def render(raw):
    digest = sha256(raw).hexdigest()
    if digest != FIXTURE_SHA:
        raise ValueError('registry does not match the pinned fixture')
    data = json.loads(raw)
    parts = []
    for i, (name,lane,ids) in enumerate(CASES):
        r = gate({**data,'view':lane,'selected':ids,'cutoff':CUT})
        clean = {'status':r['status'],'registry_sha256':digest,'lane_requested':lane,
                 'operational_recommendation':False,'fixture_only':True}
        if r['status']=='admit':
            clean.update(export_type=r['export_type'], selected=r['selected'],dependencies=r['dependencies'])
            msg=LABEL[r['export_type']]
        else:
            clean['reason']=r['reason']
            msg='Withheld: '+r['reason']
        payload=escape(json.dumps(clean,indent=2,sort_keys=True))
        parts.append(f'<details><summary>{escape(name)} <small>{escape(msg)}</small></summary>'
                     f'<pre id="manifest-{i}">{payload}</pre></details>')
    return """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Evidence export review</title>
<style>
body{margin:auto;padding:1.2rem;max-width:44rem;background:#f5f7f9;color:#152544;font:1rem/1.5 system-ui,sans-serif}
aside{padding:1rem;background:#fff2d6;border-left:.3rem solid #806214}
details{background:white;margin:.8rem 0;border:1px solid #a9b5c6;border-radius:.45rem}
summary{cursor:pointer;padding:.75rem;font-weight:700}summary:focus-visible{outline:.2rem solid #006bb3}
small{font-weight:400;display:block}pre{white-space:pre-wrap;overflow-wrap:anywhere;margin:.75rem}
</style>
<main><h1>Evidence export review</h1>
<aside><strong>Fictional test records only.</strong> No operational recommendation, real outcome or verified public receipt.</aside>
<p>Historical brief cutoff in this example: <time>09:10:00 UTC</time>. Expand a row to inspect its export manifest.</p>
""" + '\n'.join(parts) + '</main></html>\n'

if __name__=='__main__':
    print(render((ROOT/'fixtures.json').read_bytes()), end='')
