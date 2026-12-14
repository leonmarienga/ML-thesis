"""Exact synthetic admission checks and an archival classification of five documents."""
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

MAIN, DETOUR = "Migori River Bridge", "Kiringi Bridge"

def timestamp(s):
    d = datetime.fromisoformat(s)
    if d.tzinfo is None:
        raise ValueError("timestamp needs offset")
    return d.astimezone(timezone.utc)

def state(events, asset, cutoff, scenario):
    t = timestamp(cutoff)
    # A known received-at clock and a known effective clock must both pass.
    admitted = [e for e in events if e['scenario']==scenario and e['asset']==asset
        and e.get('received_at') and e.get('effective_at')
        and max(timestamp(e['received_at']),timestamp(e['effective_at']))<=t
        and e['kind'] in ('authority_closure','authority_reopening')]
    # A reliable chronology requires an unambiguous latest effective instruction;
    # a newly received older action cannot override a later effective instruction.
    keys=[timestamp(e['effective_at']) for e in admitted]
    if not keys:
        return 'unknown'
    kinds={e['kind'] for k,e in zip(keys,admitted,strict=True) if k==max(keys)}
    if len(kinds)!=1:
        return 'conflicting_authority_instructions'
    return 'closed_by_notice' if next(iter(kinds))=='authority_closure' else 'reopened_by_notice'

def fictional(kind,asset=MAIN,effective='09:00',received='09:00'):
    stamp=lambda h: f'2040-01-01T{h}:00+03:00'
    return dict(scenario='fictional',kind=kind,asset=asset,
                effective_at=stamp(effective),received_at=stamp(received))

def check():
    historical=list(csv.DictReader(Path(__file__).with_name('evidence.csv').open()))
    assert len(historical)==5 and not any(r['received_at'] for r in historical)
    c=fictional('authority_closure')
    r=fictional('authority_reopening',effective='10:00',received='11:00')
    p=fictional('construction_plan',effective='09:30',received='09:30')
    w=fictional('reported_works',effective='09:45',received='09:45')
    a=fictional('advised_alternate',DETOUR)
    obs=fictional('reported_detour',DETOUR,effective='10:00',received='10:00')
    k=fictional('authority_reopening',DETOUR,effective='10:00',received='10:00')
    replay=lambda es,h,asset=MAIN,sc='fictional': state(es,asset,f'2040-01-01T{h}:00+03:00',sc)
    checks=[
      ('before_notice',replay([c],'08:59'),'unknown'),
      ('exact_notice_boundary',replay([c],'09:00'),'closed_by_notice'),
      ('plan_and_works_do_not_reopen',replay([c,p,w],'10:30'),'closed_by_notice'),
      ('issued_but_not_received',replay([c,r],'10:59'),'closed_by_notice'),
      ('fictional_reopening_received',replay([c,r],'11:00'),'reopened_by_notice'),
      ('alternate_does_not_prove_status',replay([a,obs],'12:00',DETOUR),'unknown'),
      ('other_asset_does_not_override',replay([c,k],'12:00'),'closed_by_notice'),
      ('conflicting_exact_effective_time',replay([c,fictional('authority_reopening')],'12:00'),'conflicting_authority_instructions'),
      ('delayed_old_closure',replay([fictional('authority_closure',received='12:00'),r],'12:00'),'reopened_by_notice'),
      ('historical_scope_isolated',replay([*historical,c,r],'12:00',sc='historical'),'unknown'),
      ('effective_after_receipt',replay([c,fictional('authority_reopening',effective='10:00',received='09:30')],'09:59'),'closed_by_notice'),
      ('equivalent_utc_clock',state([c],MAIN,'2040-01-01T06:00:00Z','fictional'),'closed_by_notice')]
    for name,actual,expected in checks:
        if actual != expected:
            raise AssertionError((name,actual,expected))
    authority = max((r for r in historical if r["asset"] == MAIN and r["kind"].startswith("authority_")), key=lambda r: r["record_day"])
    return dict(archival_records=len(historical),historical_exact_clock_records=0,
                historical_last_located_authority_record=authority["id"],
                physical_access='unmeasured',truck_capacity='unverified',
                fictional_checks={name:value for name,value,_ in checks})

if __name__=='__main__':
    print(json.dumps(check(),sort_keys=True,indent=2))
