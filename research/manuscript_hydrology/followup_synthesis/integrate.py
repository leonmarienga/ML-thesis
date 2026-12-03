"""Add a source-only thesis revision; write an exact Markdown edition."""
from collections import Counter
import csv
from fractions import Fraction as F
from hashlib import sha1, sha256
import io
import json
from pathlib import Path
import sys

base, stage, out = (Path(p) for p in sys.argv[1:])
m = json.loads(Path(__file__).with_name('evidence.json').read_text())
blobs = []
for e in m['files']:
    b = (stage / e['path']).read_bytes()
    assert sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()==e['sha'], e['path']
    blobs.append(b)
raw = base.read_bytes()
assert sha256(raw).hexdigest()=='f166e6d50af4ca483fa667345590541013c17e8e6d5daa074c6254ec52611ece'
s = raw.decode()
def tsv(i):
    return list(csv.DictReader(io.StringIO(blobs[i].decode()),delimiter='\t'))
def link(i,label):
    return f"[{label}](https://github.com/leonmarienga/ML-thesis/blob/{m['commit']}/{m['files'][i]['path']})"
def add(before, text):
    global s
    assert s.count(before)==1, before
    s = s.replace(before,text.rstrip()+'\n\n'+before)

fr, cuts, adaptive, audit=map(tsv,(0,1,4,5))
coast, models, reserve=(json.loads(blobs[i]) for i in (2,3,6))
assert {r['outcome_access'] for r in fr}=={'UNOPENED'}
assert {r['review_clock'] for r in fr}=={'UNVERIFIED'}
assert all(r['verified_live_receipt']=='0' for r in cuts)
assert all(r['original_model_series'] is None for r in models)
n,d,e=sum(int(r['source_area_rows']) for r in fr),len(fr),len({r['episode'] for r in fr})
decm='%0.3f'
def g(mix,rule):
    return F(next(r['true_hit_episodes'] for r in adaptive if
        (r['sensor'],r['mixture'],r['quota'],r['rule'])==('perfect',mix,'2',rule)))
def pct(f):
    return f'{100*f:.2f}%'
silent=next(r for r in audit if (r['audit_n'],r['observed_misses'])==('32','0'))
def res(r,y,s,l):
    return next(x for x in reserve if (x['reserve'],x['yield_quarters'],x['signal'],x['evaluation'])==(r,y,s,l))
def coverage(r):
    return F(r['coverage_numerator'],r['coverage_denominator'])
def total(r):
    return F(r['total_numerator'],r['total_denominator'])

add('## Chapter 4 Results', '''### 3.15 Separating acquisition, verification, and delayed actions

The forward funding frame uses date and declaration type before examining amounts, then groups records by incident and retains separate administrative, documentary and receipt clocks. The coastal audit compares a fixed gauge and fixed windows across distinct episodes, without substituting one cadence or product for the other. A forecast edition requires a numerical run and a timestamp appropriate to the intended decision; plotted comparisons with later adjustments do not qualify for arrival-time evaluation.

The fictional follow-up evaluates two different uses of verification. A staged screen receives a flag and chooses another case within the same workload; a fixed-size audit samples unalerted episodes uniformly without replacement to bound otherwise unknown misses. The allocation model acts before demand is known and can reserve stock for a second action after a limited report. It compares this option with immediate dispatch and caps in-horizon service at demand. Policy fitting in the constructed demand law and fixed-policy evaluation under a shifted law are kept separate. Appendix Q records the evidence scope and units.''')
add('## Chapter 5 Discussion and limitations', '''### 4.15 Follow-up evidence and decision stress tests

The forward funding screen found one independent winter-storm episode. Separate announcement material supported documentary cutoff rules but did not authenticate receipt at those cutoffs. The tsunami audit found materially different NOAA measurements at matched minutes and excluded time-shifted model displays from arrival scoring. In the hypothetical verification studies, a dependence error reversed a staged-screening gain, a complete audit of alerts did not identify recall, and partial demand verification did not improve on immediate dispatch. Table Q1 reports each comparison in its own unit. None changes the funding or operational evaluation.''')
add('## Chapter 6 Conclusion', '''### 5.8 Verification has different costs and estimands

A request, approval, first publication and actual receipt are different records, even when their dates agree. This distinction also applies to sensor samples and model presentation. Knowing that a plot was shifted after the fact is enough to disqualify that plot as an untouched timing comparator; exact original outputs would be needed to reopen it.

Verification can change either decisions or the quality of their evaluation. Selective reviews discover some cases but do not establish how many were missed. Partial information can improve a policy given the same reserve and still fail to justify waiting, because waiting reduces in-horizon service. In a decision display, report the comparison with immediate action, the population and verification scheme behind any recall bound, and the assumed dependence rather than showing an undifferentiated improvement score.''')
add('## References','''These follow-up results strengthen the design of a future validation rather than change the main thesis conclusion. Retain an immediate-action comparator when checking the value of information, independently verify missed cases before asserting recall, and require original physical model editions before scoring lead or arrival. The new studies provide neither a comparable mature funding ledger nor participant or observed service outcomes.''')

diff=f"{coast[0]['max_abs_difference_mm']} / {coast[1]['max_abs_difference_mm']} mm"
shift=f"+{models[0]['comparison_shift_minutes_exact_station']} min (Maule); Tōhoku exact Honolulu shift unknown"
left=float(g('0','stage-independent')-g('0','fixed-known'))
right=float(g('1','stage-independent')-g('1','fixed-known'))
ins=res(4,2,'a','nominal')
base_policy=res(0,4,'none','nominal')
sub=f"{pct(coverage(ins))} vs {pct(coverage(base_policy))}; {total(ins)} vs {total(base_policy)} met units"

s=s.rstrip()+f'''

## Appendix Q Further evidence on what was available to decide

**Table Q1. Follow-up source admission and fictional control results.** Rows are not pooled. Both coastal windows use Honolulu station 1612340; they are different generating episodes and share one gauge.

| Question | Selected result | Boundary | Evidence |
| --- | --- | --- | --- |
| Forward funding frame | {n} source area rows → {d} declarations → {e} storm | No funding outcomes or verified live receipt; not independent tail validation | {link(0,'Frozen label-free frame')}; {link(1,'Documentary cutoff checks')} |
| Coastal observation compatibility | {diff} largest difference at common minutes, Chile / Japan | Preliminary one-minute vs verified six-minute; raw gauge elevation, not run-up or detided wave | {link(2,'CO-OPS measurement ledger')} |
| Coastal model edition | {shift} | Pacific comparison panels were shifted; two timing-score exclusions | {link(3,'NOAA product receipts')} |
| Staged review at quota two | {left:+.3f} if independent; {right:+.3f} if nested | Same independent-assumption policy versus best fixed in each fictional law; expected true-hit episodes | {link(4,'Exact staged review ledger')} |
| Recall with unverified nonalerts | {pct(F(silent['exact_recall_floor']))} lower bound after {silent['audit_n']} random audits and no observed misses | Conditional fictional finite-roster calculation; requires complete correct verification | {link(5,'Finite audit ledger')} |
| Reserve aid to verify one zone | {sub} | Fictional four-unit reserve with half arriving in time vs immediate dispatch under the nominal law | {link(6,'Exact allocation policies and scores')} |

### Q.1 Consequences for the next evaluation

For funding, widen the independent episode frame without opening the reserved FY2025 outcomes; require target maturity and the measured decision-time vintage. For physical validation, retain cadence, gauge deployment, units, datum, missingness, model edition and receipt provenance. For alerting, design an outcome-complete unalerted audit or report bounds with assumptions. For allocation, compare limited and full information separately and show the in-horizon cost of waiting. Do not present these modeled service quantities as observed deliveries or expand the approved scope of human evaluation.
'''
out.write_text(s)
