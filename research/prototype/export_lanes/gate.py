"""Offline research-type and timestamp gate, not a provenance authenticator."""
import argparse
from datetime import datetime
import json
import re
from pathlib import Path

KINDS = {
    'event_brief': ('historical_event_brief', {'physical', 'access'}),
    'simulation': ('fictional_policy_comparison', {'fictional'}),
    'archive': ('retrospective_archive', {'physical', 'access', 'funding', 'need'}),
}
UTC = re.compile(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z\Z')


def timestamp(s):
    if not isinstance(s, str) or not UTC.fullmatch(s):
        raise ValueError('noncanonical UTC time')
    return datetime.fromisoformat(s[:-1] + '+00:00')


def check(bundle):
    lane = bundle['view']
    label, types = KINDS[lane]
    all_records = bundle['records']
    requested = bundle['selected']
    if not isinstance(all_records, list) or not isinstance(requested, list):
        raise ValueError('records and selection must be lists')
    if not requested or len(set(requested)) != len(requested):
        raise ValueError('missing or duplicate selection')
    ids = {}
    for row in all_records:
        if not isinstance(row['id'], str) or not row['id'] or row['id'] in ids:
            raise ValueError('empty or duplicate record identifier')
        ids[row['id']] = row
    done, stack = set(), set()
    cutoff = timestamp(bundle['cutoff']) if lane == 'event_brief' else None

    def walk(ref):
        if ref in stack:
            raise ValueError('cyclic evidence')
        if ref in done:
            return
        r = ids[ref]
        if r['kind'] not in types:
            raise ValueError('incompatible evidence type')
        parents = r.get('sources', [])
        if not isinstance(parents, list) or len(set(parents)) != len(parents):
            raise ValueError('invalid dependencies')
        if lane == 'event_brief':
            if r.get('population') != 'historical' or r.get('domain') != 'supported':
                raise ValueError('ineligible population or unsupported domain')
            release = timestamp(r['released'])
            receipt = timestamp(r['receipt'])
            if not release <= receipt <= cutoff:
                raise ValueError('receipt not established by cutoff')
            if not isinstance(r['version'], str) or not r['version'] or r['version'] != r['received_version']:
                raise ValueError('version mismatch')
            if r.get('form') not in ('observation', 'forecast', 'derived'):
                raise ValueError('unknown statement form')
            if r['form'] == 'observation' and not timestamp(r['valid']) <= release:
                raise ValueError('observation after release')
            if (r['form'] == 'derived') != bool(parents):
                raise ValueError('derived record requires parents; terminal record cannot have parents')
            for source in parents:
                if timestamp(ids[source]['receipt']) > release:
                    raise ValueError('source not received when derivative released')
        elif r.get('population') != ('synthetic' if lane == 'simulation' else 'historical'):
            raise ValueError('population/view mismatch')
        stack.add(ref)
        for source in parents:
            walk(source)
        stack.remove(ref)
        done.add(ref)

    for ref in requested:
        walk(ref)
    return {'export_type': label, 'selected': requested, 'dependencies': sorted(done.difference(requested)),
            'decision_time': lane == 'event_brief', 'operational_recommendation': False}


def gate(bundle):
    try:
        return {'status': 'admit', **check(bundle)}
    except (TypeError, KeyError, ValueError, AttributeError, RecursionError) as exc:
        return {'status': 'withhold', 'reason': str(exc), 'operational_recommendation': False}


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('bundle', type=Path)
    try:
        r = gate(json.loads(p.parse_args().bundle.read_text()))
    except (OSError, ValueError):
        r = {'status': 'withhold', 'reason': 'unreadable evidence bundle', 'operational_recommendation': False}
    print(json.dumps(r, sort_keys=True))
    raise SystemExit(0 if r['status'] == 'admit' else 2)
