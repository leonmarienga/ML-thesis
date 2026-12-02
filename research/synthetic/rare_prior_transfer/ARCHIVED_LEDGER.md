# Materialize the full exact count ledger

To avoid a large text blob, the Git checkpoint contains the byte-preserving gzip edition of `evidence/count_ledger.csv`. The original experiment manifest is unaltered and pins the decompressed CSV.

    gzip -dc evidence/count_ledger.csv.gz > evidence/count_ledger.csv
    sha256sum -c SHA256SUMS
    tmp=$(mktemp -d)
    ./replay.sh "$tmp/rebuilt"
    diff -r --exclude=count_ledger.csv.gz evidence "$tmp/rebuilt"

No recomputation or reformatting is necessary to recover the exact originally verified CSV. The sealed results concern the fictional iid fixture only.
