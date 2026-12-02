#!/bin/sh
set -eu
root=$(CDPATH="" cd -- "$(dirname -- "$0")" && pwd)
if [ "$1" != "--locked" ]; then
    exec flock -n -E 75 "$root/.replay.lock" "$root/replay.sh" --locked "$1"
fi
dest="$2"
case "$dest" in /*) ;; *) echo 'Use an absolute output path' >&2; exit 2 ;; esac
cd "$root"
sha256sum -c protocol.sha256 >&2
python -B run.py "$dest"
python -B verify.py "$dest"
