"""Reconcile the exact Joplin viewer's copied JSON, without the viewer or network."""
import csv
from datetime import time
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import sys

COMMIT = '517244c4a611d67f27e089dcf1c2b985024d1ec2'
RULE = 'Filter on issue minute; original receipt is unverified.'
CASE = 'Joplin, Missouri, 22 May 2011'
AUDIT = f'https://github.com/leonmarienga/ML-thesis/blob/{COMMIT}/research/followup_20261128/joplin_warning_gate/REPORT.md'
NWS = 'https://www.weather.gov/media/publications/assessments/Joplin_tornado.pdf#page=23'
BASE = Path(__file__).resolve().parent
PINS = {
    'WARNING_LEDGER.csv': '5ea444fdd93bc9fd1b92c7f6f89e9f9ba19c6d277e3c5ac8db66d3b3219b8a33',
    'SOURCE_TIMES.tsv': '9c4e36eae602998b126fedf66c2d469d36c48917ee430dee8ff99abf02bfbb5f',
}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def unique(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, 'duplicate JSON field')
        out[key] = value
    return out

def ledger(name, delimiter):
    content = (BASE / name).read_bytes()
    require(sha256(content).hexdigest() == PINS[name], 'pinned ledger mismatch')
    return list(csv.DictReader(StringIO(content.decode()), delimiter=delimiter))

def minute(raw):
    require(isinstance(raw, str) and len(raw) == 5 and raw[2] == ':', 'invalid cutoff minute')
    t = time.fromisoformat(raw)
    return t.hour * 60 + t.minute

def convert(raw):
    s = json.loads(raw, object_pairs_hook=unique)
    require(isinstance(s,dict) and s.get('mode') in ('issued','review'), 'unknown mode')
    review = s['mode']=='review'
    keys = {'case','evidence_commit','cutoff_utc','mode','rule','issued_products'}
    require(set(s)==keys | ({'retrospective'} if review else set()), 'unexpected snapshot fields')
    require(s['evidence_commit']==COMMIT and s['case']==CASE and s['rule']==RULE,'case/claim/version mismatch')
    k=minute(s['cutoff_utc'])
    require(1320<=k<=1380, 'cutoff outside archive window')
    rows=ledger('WARNING_LEDGER.csv',',')
    def issue(row):
        t=row['wmo_issue']
        return t[2:4]+':'+t[4:6]
    issued=[r for r in rows if minute(issue(r))<=k]
    require(s['issued_products']==issued, 'issued row IDs, order or values differ from the pinned cutoff')
    record={
        'schema':'joplin-issue-snapshot-reconciliation-v1',
        'case':CASE, 'archive_evidence_commit':COMMIT, 'audit':AUDIT,
        'copied_snapshot_sha256':sha256(raw).hexdigest(),
        'cutoff_utc':'2011-05-22T'+s['cutoff_utc']+':00Z',
        'mode':s['mode'], 'cutoff_basis':'archive_issue_minute',
        'recipient_receipt_status':'unverified', 'decision_time_lead_minutes':None,
        'event_attribution_at_cutoff':'not_established_by_archive_issue',
        'issued_count':len(issued), 'issued_ids':[r['archive_id'] for r in issued],
    }
    if review:
        events=ledger('SOURCE_TIMES.tsv','\t')
        r=s['retrospective']
        require(isinstance(r,dict) and set(r)=={'classification','source','event_interpretation','issue_to_nws_events_minutes','events'}, 'unexpected retrospective fields')
        classification='0030 addressed a different storm circulation; 0031 is attributed to the target tornado.'
        require(r['classification']==classification and r['source']==NWS and r['event_interpretation']=='Later investigation material, not decision-time inputs.' and r['events']==events, 'retrospective provenance or values differ')
        birth,=[row for row in rows if row['vtec'].startswith('O.NEW.KSGF.TO.W.0031.')]
        start=issue(birth)
        endpoints=[dict(e, minutes_after_archive_issue=minute(e['utc'])-minute(start)) for e in events if e['source']=='NWS service assessment']
        expected=[e['minutes_after_archive_issue'] for e in endpoints]
        require(json.dumps(r['issue_to_nws_events_minutes'])==json.dumps(expected), 'retrospective interval mismatch')
        record['later_assessment_only']={
            'classification':classification, 'use':'retrospective_only',
            'original_archive_issue_utc':start, 'nws_source':NWS,
            'original_target_warning_in_issued_list':birth in issued,
            'nws_endpoint_intervals':endpoints,
            'other_source_events':[e for e in events if e['source']!='NWS service assessment'],
        }
    return record

if __name__=='__main__':
    print(json.dumps(convert(Path(sys.argv[1]).read_bytes()),ensure_ascii=False,sort_keys=True,indent=2))
