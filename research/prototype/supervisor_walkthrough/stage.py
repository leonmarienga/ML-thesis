"""Stage the launcher with only the exact reviewed HTML members."""
from hashlib import sha256
from pathlib import Path
import sys
from zipfile import ZipFile

ZIP_SHA = "cf7507548b7b7db49fd527b1aa9bbbfb3dc4f24cb7d026e7ef8a82c143a24541"
source, target = map(Path, sys.argv[1:])
here = Path(__file__).resolve().parent
checked = {}
assert sha256(source.read_bytes()).hexdigest() == ZIP_SHA, "not the exact reviewed ZIP"
with ZipFile(source) as z:
    for line in (here/"MEMBERS.sha256").read_text().splitlines():
        digest, name = line.split("  ", 1)
        assert Path(name).name == name and name.endswith(".html") and name not in checked
        b = z.read(name)
        assert sha256(b).hexdigest() == digest, name
        checked[name] = b
assert len(checked) == 7
target.mkdir(exist_ok=False)
for name, data in checked.items():
    (target/name).write_bytes(data)
(target/"index.html").write_bytes((here/"index.html").read_bytes())
