"""Seal the sampling and allocation revision from the exact prior ZIP plus pinned stage."""
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

hash_bytes = lambda x: sha256(x).hexdigest()
prior, stage, out = map(Path, sys.argv[1:])
assert hash_bytes(prior.read_bytes()) == "cf7507548b7b7db49fd527b1aa9bbbfb3dc4f24cb7d026e7ef8a82c143a24541"
with ZipFile(prior) as z:
    assert len(z.namelist()) == len(set(z.namelist())) == 381
    before = {n:z.read(n) for n in z.namelist()}
retired = {"SHA256SUMS", "Thesis_Warning_Clock_And_Gauge_Evidence.docx",
           "Thesis_Warning_Clock_And_Gauge_Evidence.pdf"}
assert retired <= before.keys()
files = {k:v for k,v in before.items() if k not in retired}
pins = {n:h for h,n in (line.split("  ",1) for line in
        Path(__file__).with_name("ADDITIONS_SHA256SUMS").read_text().splitlines())}
paths = {p.relative_to(stage).as_posix() for p in stage.rglob("*") if p.is_file()}
assert set(pins) == paths, "unexpected staged roster"
for k in sorted(paths):
    assert str(PurePosixPath(k)) == k and ".." not in PurePosixPath(k).parts
    assert not (stage/k).is_symlink()
    data = (stage/k).read_bytes()
    assert hash_bytes(data) == pins[k], k
    files[k] = data
assert files["sampling-revision/parent.md"] == before["Manuscript_Source.md"]
assert hash_bytes(files["Manuscript_Source.md"]) == "6c089c750b161ad2c1ed828e3f38a60fba612aee07d7909b9fba34608c2ddcbe"
sealed = ("viewer-", "prototype-rq5.", "appendix-s/", "appendix-t/", "appendix-u/", "appendix-v/")
protected = [k for k in before if k.startswith(sealed)]
assert len(protected) == 182 and all(files[n] == before[n] for n in protected)
manifest = "".join(f"{hash_bytes(data)}  {n}\n" for n,data in sorted(files.items())).encode()
with ZipFile(out, "x", compression=ZIP_DEFLATED, compresslevel=9) as z:
    for n,data in sorted({**files, "SHA256SUMS":manifest}.items()):
        info = ZipInfo(n,(2026,12,7,0,0,0))
        info.compress_type = ZIP_DEFLATED
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        z.writestr(info,data,compress_type=ZIP_DEFLATED,compresslevel=9)
print(json.dumps({"archive_sha256":hash_bytes(out.read_bytes()),"bytes":out.stat().st_size,
                  "checked_members":len(files),"staged":len(paths),"protected_unchanged":len(protected),
                  "prior_unchanged":sum(k in before and before[k]==v for k,v in files.items())}, sort_keys=True))
