"""Check that three content and two provenance mutations fail closed."""
from pathlib import Path
import json
import subprocess
import sys
from tempfile import TemporaryDirectory


def main(prev, current, old_builder, source, evidence, resources, new_builder):
    prev, current, old_builder, source, evidence, resources, new_builder = map(Path, (
        prev, current, old_builder, source, evidence, resources, new_builder))
    def denied(args, expected):
        r = subprocess.run([sys.executable, "-B", *map(str, args)], capture_output=True, text=True)
        assert r.returncode and expected in r.stderr, (r.returncode, r.stderr[-500:])
    results = {}
    with TemporaryDirectory() as folder:
        p = Path(folder)
        raw = current.read_bytes()
        for name, before, after in [
            ("t24_cell", b">48.32%</td>", b">48.33%</td>"),
            ("automatic_network", b"</body>", b'<img src="https://example.invalid/x.gif"></body>'),
            ("appendix_link", b'href="#appendix-v-timing-and-causal-stock-safeguards"', b'href="#x-unresolved"'),
        ]:
            assert raw.count(before) == 1, name
            x = p / name
            x.write_bytes(raw.replace(before, after, 1))
            denied(["check_content.py", prev, x], "AssertionError")
            results[name] = "rejected"
        bad_builder = p/"bad_builder.py"
        bad_builder.write_bytes(old_builder.read_bytes()+b"\n# edit\n")
        denied(["adapt_reader.py", bad_builder, p/"not-built.py"], "Unexpected prior reader builder")
        assert not (p/"not-built.py").exists()
        results["parent_builder"] = "rejected"
        bad_source = p/"bad.md"
        bad_source.write_bytes(source.read_bytes()+b"\n")
        denied([new_builder, bad_source, evidence, resources, p/"not-built.html"], "Manuscript SHA-256 mismatch")
        assert not (p/"not-built.html").exists()
        results["source"] = "rejected"
    print(json.dumps(results, sort_keys=True))


if __name__ == "__main__":
    main(*sys.argv[1:])
