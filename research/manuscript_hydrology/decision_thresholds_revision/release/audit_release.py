"""Independently audit the predecessor, new archive and a closed file roster."""
from hashlib import sha1, sha256
import json
from pathlib import Path, PurePosixPath
from stat import S_ISREG
import sys
from zipfile import ZipFile

H = lambda b: sha256(b).hexdigest()


def read(path):
    with ZipFile(path) as z:
        assert z.testzip() is None
        names = z.namelist()
        assert len(names) == len(set(names)) and names == sorted(names)
        for n in names:
            i, p = z.getinfo(n), PurePosixPath(n)
            assert S_ISREG(i.external_attr >> 16) and i.date_time == (2026, 12, 8, 0, 0, 0)
            assert str(p) == n and not p.is_absolute() and ".." not in p.parts and chr(92) not in n
        files = {n:z.read(n) for n in names}
    manifest = [line.split("  ",1) for line in files.pop("SHA256SUMS").decode().splitlines()]
    assert len(manifest) == len(files) and {n for _, n in manifest} == files.keys()
    assert all(H(files[n]) == h for h, n in manifest)
    return files


def main(old, new):
    assert H(old.read_bytes()) == "d711c8f674d59d77657aa7832419077e4c322e018312d319b0dc29ae1240e98e"
    a, b = read(old), read(new)
    assert (len(a),len(b)) == (431,466)
    old_stem, new_stem = "Thesis_Reference_Sensitivity_And_Durable_Review", "Thesis_Evidence_Thresholds_Revision"
    assert a.keys()-b.keys() == {old_stem+".docx", old_stem+".pdf"}
    changes = {n for n in a.keys()&b.keys() if a[n]!=b[n]}
    assert changes == {"Manuscript_Source.md", "reading-copy.html", "READ_FIRST.txt",
        "format-receipt.json", "THESIS_COMPLETION_CHECKLIST.md", "replay-portable.py", "reader-build/README.txt", "demo-checks/README.txt"}
    add = {"thresholds-revision/"+n for n in (
        "build.py verify.py INSERTIONS.md SOURCES.tsv REPORT.md EVIDENCE_THRESHOLDS.patch CHECK.json "
        "parent.md replay-parent.py adapt_replay.py").split()}
    add |= {"thresholds-revision/evidence/"+n for n in
        "funding.json oig.json vintage.json guard.json commodity.json proxy.json clocks.tsv".split()}
    add |= {"thresholds-revision/format/"+n for n in
        "REPORT.md adapt_word.py render.sh verify_format.py compare_rebuild.py BUILD.json REBUILD.json VISUAL.json".split()}
    add |= {"reader-build/thresholds/"+n for n in
        "adapt_reader.py check_reader.cjs check_content.py check_mutations.py BUILD.json BROWSER.json CONTENT.json MUTATIONS.json REPORT.md SHA256SUMS".split()}
    add |= {new_stem+".docx", new_stem+".pdf"}
    assert len(add)==37 and b.keys()-a.keys() == add
    kept = {n for n in a.keys()&b.keys() if a[n]==b[n]}
    assert len(kept)==421 and all(n in kept for n in a if n.startswith("reviewer-exhibit/"))
    protected = {n for n in a if n.startswith(("viewer-", "prototype-rq5.", "appendix-s/", "appendix-t/", "appendix-u/", "appendix-v/"))}
    assert len(protected)==182 and protected<=kept
    demos = sorted(n for n in protected if n.endswith(".html") and "/" not in n)
    notebooks = sorted(n for n in protected if n.endswith(".ipynb") and "executed" in n.lower())
    assert len(demos)==6 and len(notebooks)==4
    assert b["thresholds-revision/parent.md"]==a["Manuscript_Source.md"]
    assert b["thresholds-revision/replay-parent.py"]==a["replay-portable.py"]
    tsv = b["thresholds-revision/SOURCES.tsv"].decode().splitlines()
    assert len(tsv) == 8
    for row in tsv[1:]:
        name, commit, source, want = row.split("\t")
        raw = b["thresholds-revision/evidence/"+name]
        assert len(commit)==40 and source.startswith("research/")
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==want
    r = json.loads(b["format-receipt.json"])
    assert H(b[new_stem+".docx"])==r["word_sha256"] and H(b[new_stem+".pdf"])==r["pdf_sha256"]
    assert (r["pdf_pages_a4"],r["word_native_math_objects"],r["word_tables"]) == (69,132,35)
    assert H(b["reading-copy.html"])==json.loads(b["reader-build/thresholds/BUILD.json"])["html_sha256"]
    assert H(b["Manuscript_Source.md"])==json.loads(b["thresholds-revision/CHECK.json"])["revision_sha256"]
    assert b"143 reserved FY2025 outcomes remain unopened" in b["Manuscript_Source.md"]
    assert b"830 correct classifications in 912 cases (91.01%)" in b["Manuscript_Source.md"]
    print(json.dumps(dict(archive_sha256=H(new.read_bytes()), checked_members=len(b), prior_unchanged=len(kept),
        protected=len(protected), demos=demos, notebooks=notebooks, exact_source_receipts=7, new=len(add), changed=sorted(changes)),indent=2,sort_keys=True))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
