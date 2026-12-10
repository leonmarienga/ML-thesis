"""Integrate the admission results into a copy of the sealed T29 source."""
from hashlib import sha256
from pathlib import Path
from sys import argv

BASE = "eedf2d4569f060f72f4b9471955854ab1d033b340b92d06b6ac3e87c672e9600"
SECTIONS = (
    ("METHODS.md", "## Chapter 4 Results"),
    ("RESULTS.md", "## Chapter 5 Discussion and limitations"),
    ("DISCUSSION.md", "## Chapter 6 Conclusion"),
    ("CONCLUSION.md", "## References"),
)


def build(source: Path, output: Path) -> None:
    raw = source.read_bytes()
    if sha256(raw).hexdigest() != BASE:
        raise ValueError("Incorrect sealed T29 manuscript source")
    original = raw.decode("utf-8")
    updated = original
    directory = Path(__file__).resolve().parent
    for name, anchor in SECTIONS:
        marker = f"\n{anchor}\n"
        if updated.count(marker) != 1:
            raise ValueError(f"Missing or ambiguous anchor: {anchor}")
        fragment = (directory / name).read_text(encoding="utf-8").strip()
        if not fragment or fragment in updated or marker in fragment:
            raise ValueError(f"Invalid or repeated section: {name}")
        updated = updated.replace(marker, f"\n{fragment}\n{marker}", 1)
    recovered = updated
    for name, _ in SECTIONS:
        fragment = (directory / name).read_text(encoding="utf-8").strip()
        recovered = recovered.replace(f"\n{fragment}\n", "", 1)
    if recovered != original:
        raise ValueError("Integration changed text beyond the four additions")
    with output.open("xb") as file:
        file.write(updated.encode("utf-8"))


if __name__ == "__main__":
    build(Path(argv[1]), Path(argv[2]))
