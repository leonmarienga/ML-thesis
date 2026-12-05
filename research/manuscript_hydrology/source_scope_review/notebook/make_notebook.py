"""Regenerate the editable Appendix T notebook using standard-library JSON."""
import json
from pathlib import Path

cells=[]
def cell(kind,key,src):
    a=dict(cell_type=kind,id=key,metadata={},source=src.strip().splitlines(keepends=True))
    if kind=="code":
        a.update(execution_count=None,outputs=[])
    cells.append(a)
def md(key,src): cell("markdown",key,src)
def code(key,src): cell("code",key,src)
md("scope", """
# Appendix T: Geographic support and service thresholds
This verification reassembles Table T1 from a closed roster at Git checkpoint
`f5eaecc17abe1bf01ad6206ac9ee4443e865a4a5`. It reads documentary classification
and browser receipts, replays date/scope and dispatch checks, and recomputes
seed-level summary statistics from an archived synthetic ledger. It does not
rerun live searches, refit swath models, test the browser again, infer real
relief effectiveness, or access the 143 reserved FY2025 outcomes.
""")
code("admission", """
from pathlib import Path
from collections import Counter
import csv, hashlib, json, statistics, subprocess, sys
stage=Path('stage')
pin=dict(line.split('\\t') for line in Path('MANIFEST.tsv').read_text().splitlines())
actual={p.relative_to(stage).as_posix() for p in stage.rglob('*') if p.is_file()}
assert actual==pin.keys() and len(pin)==16
def read(rel):
    b=(stage/rel).read_bytes()
    assert hashlib.sha1(f'blob {len(b)}\\0'.encode()+b).hexdigest()==pin[rel],rel
    return b
for path in sorted(pin):
    read(path)
def text(path):
    return read(path).decode()
def rows(path,sep=','):
    return list(csv.DictReader(text(path).splitlines(),delimiter=sep))
def py(path,*args):
    return subprocess.check_output([sys.executable,'-B','-I','-S',str(stage/path),*map(str,args)])
print('Verified all 16 exact artifact bytes before replay.')
""")
md("funding-scope","## Funding: an identifier is not an obligation\nThis checks the archived admissibility ledger, not a freshly retrieved signed action.")
code("funding", """
prefix='research/funding_rl/early_assignment_documents/'
typed=rows(prefix+'TYPES.tsv','\\t')
fund=json.loads(text(prefix+'CHECK.json'))
assert len(typed)==fund['typed_evidence_records']==10 and fund['eligible_labels']==0
classes=Counter(r['status'] for r in typed)
assert classes=={'metadata':3,'locator':1,'noncomparable':6}
assert [r['evidence'] for r in typed if r['status']=='locator']==['USGS-002']
print('DR-1008-CA USGS-002: record locator, not an amount. Ten records typed; zero eligible labels.')
""")
md("survey-scope","## Tornado surveys: match date and support separately\nThe standard-library replay verifies NWS WMO and local timestamps, document hashes, path labels, and the earlier DAT snapshot receipt.")
code("survey", """
prefix='research/physical/tornado_survey_clock/'
dat=stage/'research/physical/tornado_dat_vintages/HISTORY.tsv'
got=py(prefix+'replay.py',dat)
assert got==read(prefix+'SCREEN.tsv')
s=rows(prefix+'SCREEN.tsv','\\t')
d17=[r for r in s if r['cutoff_utc']=='2021-12-17']
assert len(s)==12 and [r['product'] for r in d17 if r['issued_by_cutoff']=='1' and r['dat_present']=='no']==['meg-13','meg-16']
pah,=[r for r in d17 if r['product']=='pah-15']
assert (pah['miles'],pah['dat_miles'],pah['support'])==('128','165.6503','segment')
assert {r['recipient_availability'] for r in s}=={'unknown'}
print('Four issue clocks, twelve comparisons: 128-mile survey segment vs 165.6503-mile DAT line.')
""")
md("swath-scope","## Fictional swath: average and peak can move in opposite directions")
code("swath", """
s=rows('research/synthetic/swath_survey_transfer/RESULT.csv')
assert len(s)==576 and len({tuple(r[k] for k in ('seed','ntrain','law','mask','method')) for r in s})==576
assert {r['nheld'] for r in s}=={'64'}
ss=[r for r in s if (r['ntrain'],r['law'],r['mask'])==('8','concealed_core','edge')]
def summary(method,metric):
    r=[q for q in ss if q['method']==method]
    assert len({q['seed'] for q in r})==len(r)==8
    return f"{statistics.median(float(q[metric]) for q in r):.3f}"
avg=[summary(m,'missing_mae') for m in ('direct','hybrid')]
peak=[summary(m,'peak_mae') for m in ('direct','hybrid')]
assert avg==['1.008','0.612'] and peak==['1.167','2.753']
print('Eight-seed medians: missing-cell MAE', ' to '.join(avg), '; peak MAE', ' to '.join(peak))
""")
md("dispatch-scope","## Fictional dispatch: distinguish basic, mixed and full service\nRebuild all fixed decisions and check them separately with closed-form probabilities.")
code("dispatch", """
prefix='research/synthetic/service_threshold_routing/'
ledger=prefix+'results.csv'
assert py(prefix+'replay.py')==read(ledger)
assert '576' in py(prefix+'verify.py',stage/ledger).decode().splitlines()[-1]
r=[q for q in rows(ledger) if (q['p'],q['q'])==('80','70')]
def span(x,t):
    p=[int(q['both']) for q in r if (q['x'],q['t1'],q['t2'])==(x,*t)]
    return [min(p),max(p)]
assert [span(x,('1','1')) for x in '012']==[[50,70],[80,100],[50,70]]
assert [span(x,('2','2')) for x in '012']==[[50,70]]*3
assert {q['unmet'] for q in r}=={'1'}
print('Basic joint: split 80–100%, dedicated 50–70%. Full joint: all 50–70%. One expected unmet crate.')
""")
code("offline-receipt", """
prefix='research/followup_20261128/service_threshold_view/'
report=text(prefix+'REPORT.md')
digest=hashlib.sha256(read(prefix+'service-thresholds.html')).hexdigest()
assert digest in report and '576 displayed rows' in report and '1180, 390 and 320' in report
print('Verified exact offline explorer and pinned receipt: 576 display rows at each of three widths (not rerun here).')
""")
code("boundary", """
print('PASS: Table T1 evidence identity, date/scope, synthetic peak-vs-average and routing results; no field or outcome claims.')
""")
Path("Appendix_T.ipynb").write_text(json.dumps(dict(cells=cells,metadata=dict(
  kernelspec=dict(display_name="Python 3",language="python",name="python3"),
  language_info=dict(name="python")),nbformat=4,nbformat_minor=5),ensure_ascii=False,indent=1)+"\n")
