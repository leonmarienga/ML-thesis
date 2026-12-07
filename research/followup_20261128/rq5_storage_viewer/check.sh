#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
request="${1:-../rq5_storage_app/wsgi_fixture.py}"
wsgi="${2:-../rq5_app_boundary/app.py}"
store="${3:-../rq5_storage_gate/storage.py}"
gateway="${4:-../rq5_advice_boundary/gateway.py}"
scorer="${5:-../rq5_common_score/score_dispatch.py}"
printf "%s  %s\n" de73fc06f4548bbb3feb508c956c316534bf9bd3a0a05496cac038299992b837 "$request" 09043ae8787e2813b30fea457f90b8b3cb6f6b2751504baa297ee4c7c40d01b6 "$wsgi" c82e417c37ed71297c2a151b2c1fe71784c957ac1ddbfce7a3cedb3cede5f35b "$store" 691b274ba5c30890d1c78879e8d4360f7387bb3bf26cccdcd693b0753aa1d4ca "$gateway" e9fd8c3ac52691944a07ff099f723675edda946f49a63c0e517cff341d5d913f "$scorer" | sha256sum -c - >&2
sha256sum -c PROTOCOL.sha256 >&2
tmpdir=$(mktemp -d)
trap 'rm -rf -- "$tmpdir"' EXIT
cp verify.py viewer.html "$tmpdir/"
cp "$request" "$tmpdir/wsgi_fixture.py"
cp "$wsgi" "$tmpdir/app.py"
cp "$store" "$tmpdir/storage.py"
cp "$gateway" "$tmpdir/gateway.py"
cp "$scorer" "$tmpdir/score_dispatch.py"
(cd "$tmpdir"; python -B -I -c 'import sys,runpy;sys.path.insert(0,".");runpy.run_path("verify.py",run_name="__main__")')
