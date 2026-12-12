#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${CHROMIUM_PATH:?Set absolute path to pinned Chromium executable}"
: "${GATEWAY_PATH:=$(realpath ../rq5_sequential_gateway)}"
export GATEWAY_PATH
echo "1f698044a68e18c1ce0cce74be25413f176806f19f15a44de5bb02cd578996af  $CHROMIUM_PATH" | sha256sum -c - >&2
(cd "$GATEWAY_PATH" && sha256sum -c SHA256SUMS >&2)
node check.cjs
