"""Build the unexecuted appendix notebook; standard library only."""
from pathlib import Path
from hashlib import sha256
import json

PIN=sha256(Path('manifest.json').read_bytes()).hexdigest()
cells=[]
def add(kind,source):
    c=dict(cell_type=kind,id=f's-{len(cells)+1:02d}',metadata={},source=source.strip().splitlines(keepends=True))
    if kind=='code': c.update(outputs=[],execution_count=None)
    cells.append(c)
def md(s): add('markdown',s)
def code(s): add('code',s)

md("""
# Appendix S: Decision evidence and verification bounds
This clean replay is for the six-chapter **source revision**, not the earlier sealed review ZIP. It runs four fictional analyses from pinned inputs, verifies the documentary and browser claims against authenticated archived receipts, and reconstructs the selected numeric cells of Table S1. It does not re-fetch public documents, rerun the browser, train a model, access protected funding outcomes, or run a human study.
""")
code("""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import csv, io, json, subprocess, sys, tempfile

stage=Path('stage').resolve()
raw=Path('manifest.json').read_bytes()
assert sha256(raw).hexdigest()=='@@PIN@@', 'wrong manifest bytes'
spec=json.loads(raw)
assert len(spec['files'])==17
desc=list(stage.rglob('*'))
assert not any(p.is_symlink() for p in desc), 'symlink in evidence stage'
actual={p.relative_to(stage).as_posix() for p in desc if p.is_file()}
assert actual==set(spec['files']), 'missing or extra staged evidence'
for p,v in spec['files'].items():
    assert sha256((stage/p).read_bytes()).hexdigest()==v['sha256'], 'wrong evidence bytes: '+p

base='research/'
fund=base+'funding_rl/paired_verification_bounds/'
serial=base+'synthetic/serial_store/'
reserve=base+'synthetic/joint_reserve/'
follow=base+'followup_20261128/'
rq5=follow+'rq5_missing_inference/'

def read(p):
    assert p in spec['files']
    return (stage/p).read_bytes()

def run(program,*args):
    assert program in spec['files']
    return subprocess.check_output([sys.executable, '-B', '-I', str(stage/program), *map(str,args)],cwd=stage)

def dictrows(data):
    return list(csv.DictReader(io.StringIO(data.decode('utf-8'))))

print('17 pinned files accepted from '+spec['commit'][:7]+'.')
""".replace('@@PIN@@',PIN))
code("""
with tempfile.TemporaryDirectory() as temp:
    out=Path(temp)/'paired.csv'
    run(fund+'bounds.py',stage/(fund+'FIXTURE.csv'),out)
    assert out.read_bytes()==read(fund+'RESULTS.csv')
    paired={r['scenario']:r for r in dictrows(out.read_bytes())}
print('Monetary cases: 4; byte-identical to archived fictional results.')
""")
code("""
warning=read(follow+'ahero_warning_clock/REPORT.md').decode()
gauge=read(follow+'nyando_gauge/REPORT.md').decode()
assert '16:44' in warning and '4.57' in gauge
assert 'receipt' in warning and 'No gauge owner crosswalk' in gauge
print('Documentary receipts: 16:44 UTC encoded warning issue; 4.57 km same-code discrepancy. No bridge score.')
""")
code("""
physical=json.loads(run(serial+'verify.py'))
assert physical==json.loads(read(serial+'CHECK.json'))
assert (physical['bounded_one']['change_covered'],
        physical['bounded_one']['multi_candidate'],
        physical['storage_plus_minus_one']['change_covered'])==(180,35,145)
print('Serial-store comparison: independent product-kernel check matched 900 archived fictional entries.')
""")
code("""
with tempfile.TemporaryDirectory() as temp:
    run(reserve+'experiment.py',temp)
    for file in ('policies.csv','selection.csv'):
        assert (Path(temp)/file).read_bytes()==read(reserve+file)
    policies=dictrows((Path(temp)/'policies.csv').read_bytes())
    chosen=dictrows((Path(temp)/'selection.csv').read_bytes())
assert len(policies)==315
before=[r for r in chosen if r['rule']=='expected' and r['joint']=='1/4']
after=[r for r in chosen if r['rule']=='expected' and r['joint']=='7/20']
assert len(before)==1 and before[0]['depot']=='4' and before[0]['score']=='7/4'
assert len(after)==5 and all(r['depot']=='0' and r['score']=='2' for r in after)
preview=read(follow+'joint_reserve_view/verification.txt').decode()
assert '189 offline states' in preview and '2835 placements matched' in preview
print('Reserve: 315 fictional choices reproduced; browser archive records 189 states (not rerun here).')
""")
code("""
r=run(rq5+'run.py',stage/(rq5+'FIXTURE.csv'))
assert r==read(rq5+'RESULTS.csv')
missing={x['case']:x for x in dictrows(r)}['last_hybrid_missing']
assert F(missing['mean_lo'])>0 and F(missing['p_lo'])<F(1,20)<F(missing['p_hi'])
print('Paired test: positive descriptive range but one-sided p range crosses .05.')
""")
code("""
def dec(x):
    return f'{float(F(x)):.2f}'.replace('-','−')

v,c,t=(paired[k] for k in ('verified_only','certified_box','all_exact'))
rows=[
    ('RQ1/RQ3 · fictional monetary comparison',
     f"{dec(v['verified_episode_mean'])}; [{dec(v['finite_roster_lo'])}, {dec(v['finite_roster_hi'])}]; "
     f"[{dec(c['finite_roster_lo'])}, {dec(c['finite_roster_hi'])}]; {dec(t['finite_roster_lo'])}"),
    ('RQ2/RQ4 · documentary evidence only','16:44 UTC; 4.57 km; no bridge score'),
    ('RQ2 · fictional stores',f"{physical['bounded_one']['change_covered']}/180; "
     f"{physical['bounded_one']['multi_candidate']} ambiguous; {physical['storage_plus_minus_one']['change_covered']}/180"),
    ('RQ4 · fictional reserve and archived UI receipt',
     f"{before[0]['score']} versus {after[0]['score']} expected unmet; {len(after)} local ties; 189 archived view states"),
    ('RQ5 · fictional paired test',f"{missing['p_lo']} to {missing['p_hi']} one-sided p"),
]
for label,result in rows:
    print(label+' | '+result)
print('Table S1 numeric anchors reproduced; no rows pooled or promoted.')
""")

nb=dict(cells=cells,metadata=dict(kernelspec=dict(display_name='Appendix S',language='python',name='appendix-s')),nbformat=4,nbformat_minor=5)
Path('Appendix_S.ipynb').write_text(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
