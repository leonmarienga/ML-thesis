"""Add bounded evidence from the pinned post-release studies."""
import csv, io, json, re, sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

PARENT='593cfc10dbb56be7e7e419507f0e71cfbed60cfa42008627bfba32bb64b3f036'
SPEC=Path(__file__).with_name('evidence.json')
def main(source,stage,out):
    src=source.read_bytes()
    if sha256(src).hexdigest()!=PARENT:
        raise ValueError('wrong sealed-source version')
    spec=json.loads(SPEC.read_text())
    data={}
    for k,e in spec['evidence'].items():
        file=stage/e['path']
        b=file.read_bytes()
        if sha256(b).hexdigest()!=e['sha256']:
            raise ValueError(f'wrong evidence bytes: {k}')
        data[k]=b.decode('utf8')
    def link(k,label):
        return f"[{label}](https://github.com/leonmarienga/ML-thesis/blob/{spec['commit']}/{spec['evidence'][k]['path']})"
    def need(k,s):
        if s not in data[k]:
            raise ValueError(f'missing expected evidence token: {k} {s}')
    def rec(k,col,key):
        rows=[r for r in csv.DictReader(io.StringIO(data[k])) if r[col]==key]
        if len(rows)!=1:
            raise ValueError(f'non-unique evidence row {k}: {key}')
        return rows[0]
    def dec(s):
        return f'{float(F(s)):.2f}'.replace('-','−')
    def span(row,a,b):
        return f"[{dec(row[a])}, {dec(row[b])}]"
    p=rec('paired','scenario','verified_only')
    cert=rec('paired','scenario','certified_box')
    full=rec('paired','scenario','all_exact')
    before=rec('reserve','joint','1/4')
    after=[r for r in csv.DictReader(io.StringIO(data['reserve'])) if r['rule']=='expected' and r['joint']=='7/20']
    m=rec('rq5','case','last_hybrid_missing')
    if before['depot']!='4' or len(after)!=5 or any(r['depot']!='0' for r in after):
        raise ValueError('reserve contrast missing')
    need('ahero','16:44')
    need('nyando','4.57')
    need('serial','145/180')
    need('serial','35/180')
    need('viewer','189 offline states')

    methods="""### 3.17 Fixed denominators, identification bounds and decision objectives

A prospective monetary comparison fixes the independent episode roster and both predictions before verifying the common target. Average the candidate-minus-baseline absolute error first within episode, then across episodes. The row difference is monotone between the two predictions and flat outside them, so a wholly missing target contributes a difference between minus and plus the prediction gap. If a logically certified envelope bounds that same target and vintage, its endpoints narrow the interval. This is a finite-roster identification interval, not sampling uncertainty; exact-only summaries use a different denominator. A prespecified screening stratum cannot depend on the unseen target.

Physical admission also requires a consistent station identity, deployment period, datum, quantity and availability. The Ahero audit compares the encoded warning and regional gauge documentation without assuming a matched observation at the bridge. The conceptual distinction is the same as in the two-store sensitivity: an observable can fit more than one internal mechanism. A threshold from a plotted upstream gauge is not a substitute for a local measured series.

The reserve-location fixture prepositions fixed stock before two possible demand surges, then dispatches with the realized demand revealed. Each marginal is held at one half, and only the probability of simultaneous surges changes. The offline prototype presents expected shortfall, worst-case loss and worst-case regret separately. In the independent paired human-only versus hybrid design rehearsal, a positive descriptive mean is distinct from a robust randomization decision. For the prespecified one-sided exact sharp-null test with fair paired assignment, increasing any signed pair difference cannot increase the tail count. Valid completion bounds can therefore give an upper p-value without imputing an unobserved score. AI-only remains a separate descriptive benchmark, not a third randomized human arm.

"""
    results="""### 4.17 Results with incomplete verification or unchanged marginal forecasts

Appendix S gives explicit no-score and sensitivity results. The Ahero warning footprint includes the bridge sampling point, but the later published Muhoroni chart and ambiguous gauge identifiers do not establish a bridge hydrograph or lead time. The independent-store diagnostic shows that outlet agreement does not identify storage order. In the constructed examples, the monetary complete-case comparison can reverse on its full roster; reserve placement changes despite identical marginal forecasts; and the exact test cannot always reject even when every compatible descriptive mean favors the hybrid arm. These are not new independent funding, physical forecast, field delivery or participant effects.

"""
    discussion="""### 5.10 Limits of what a subset, a curve or a single score can tell us

Document authenticity does not by itself establish the use of a variable at a decision cutoff. An observed regional river-stage rise is not a bridge-level forecast verification point; and numerical ranges from a different target, revision or datum cannot narrow the analysis. A licensed or formally requested archive, if later obtained, still needs a station crosswalk, comparable native rows and explicit observation and receipt clocks.

Selection objectives must remain visible in the prototype. Holding the same marginal probabilities does not preserve joint shortage, minimizing worst-case absolute unmet units is not minimizing regret, and equal total shortage can conceal very different service by zone. For funding, proposed data acquisition can prioritize influential *missing records* on the fixed roster, not selectively reframe the analysis or promote a candidate. For human comparison, completion bounds do not authorize reconstruction of withdrawn scores or relax institutional approval. The directional rehearsal is not a weak-null test or a two-sided extension.

"""
    ending="""The post-review evidence adds three practical safeguards: preserve fixed episode and session denominators when scores are missing, require the same physical station and measurement clock before scoring, and expose joint demand assumptions and competing objectives in the prototype. The studies diagnose rather than remove those limitations. Frozen Track A remains a retrospective anchor, the 143 reserved FY2025 outcomes remain unopened, and the proposed human study and operational deployment remain unevaluated.

"""
    appendix=f"""## Appendix S Evidence when verification is incomplete

**Table S1. Bounded comparisons and admissibility decisions.** The rows have different units, scopes and estimands; they are not pooled.

| Workstream | Audited result | Interpretation boundary | Exact evidence |
| --- | --- | --- | --- |
| RQ1/RQ3: monetary comparison | Exact-only mean {dec(p['verified_episode_mean'])}; initial full-roster range {span(p,'finite_roster_lo','finite_roster_hi')}; certified range {span(cert,'finite_roster_lo','finite_roster_hi')}; full score {dec(full['finite_roster_lo'])} | Nine fictional declarations in six episodes; positive sign favors baseline. No independent funding or promotion claim. | {link('paired','Fixed-roster scores')} |
| RQ2/RQ4: warning and gauge | Native KMD encoded issue 18 March 2026 at 16:44 UTC; WRA lists two positions for code 1GD03 about 4.57 km apart | Regional rainfall alert and river stage are not a bridge-level observation or original receipt. No physical score. | {link('ahero','Warning footprint')}; {link('nyando','Gauge admission')} |
| RQ2: internal-process identification | Correctly bounded internal anchor covers 180/180 with 35 ambiguous; forcing a nearest fit under ±1 perturbation covers 145/180 | Invented two-store dynamics; cases include equal-rate controls. No field or intervention forecast. | {link('serial','Exact process ledger')} |
| RQ4: reserve location | At 25% joint risk all depot minimizes expected unmet ({before['score']} units); at 35% all five local splits tie ({after[0]['score']} units); 189 offline view states checked | Marginal surge risks both 50%; synthetic service and aggregate loss are not equitable or observed service. | {link('reserve','Archived decision grid')}; {link('viewer','Browser reproduction')} |
| RQ5: paired test with missing score | Six fictional pairs, one missing hybrid score: mean remains positive, exact one-sided p ranges from {m['p_lo']} to {m['p_hi']} | Sharp no-effect null only, direction fixed before scoring; no effect estimate for actual people and no participant evidence. | {link('rq5','Complete and incomplete cases')} |

These results support the next evidence checks, not expanded deployment. They should be read alongside the earlier admission checks and the original comparison controls rather than treated as new empirical validation.
"""
    text=src.decode('utf8')
    for anchor,block in (
        ('## Chapter 4 Results',methods),('## Chapter 5 Discussion and limitations',results),
        ('## Chapter 6 Conclusion',discussion),('## References',ending)):
        if text.count('\n'+anchor+'\n')!=1:
            raise ValueError(anchor)
        text=text.replace('\n'+anchor+'\n','\n'+block+anchor+'\n')
    text=text.rstrip('\n')+'\n\n'+appendix
    out.write_text(text,encoding='utf8')

if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
