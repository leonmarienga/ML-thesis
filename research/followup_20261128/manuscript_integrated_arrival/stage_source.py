"""Validate the new source links against the already audited file inventory."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from urllib.parse import urlsplit, unquote

def nodes(x):
    if isinstance(x, dict):
        if "t" in x:
            yield x
        for value in x.values():
            yield from nodes(value)
    if isinstance(x, list):
        for value in x:
            yield from nodes(value)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for field in ("source", "manifest", "assets", "output"):
        p.add_argument(field, type=Path)
    a = p.parse_args()
    source = a.source.read_bytes()
    manifest = json.loads(a.manifest.read_text())
    inventory = json.loads(a.assets.read_text())
    if hashlib.sha256(source).hexdigest() != manifest["manuscript_sha256"]:
        raise ValueError("Unexpected integrated source")
    if inventory["input_manuscript_sha256"] != manifest["prior_sha256"]:
        raise ValueError("Unexpected prior asset inventory")
    source = source.decode()
    if source.count("[FIGURE:transport]") != 1:
        raise ValueError("Expected the inherited frontier marker")
    source = source.replace("[FIGURE:transport]", "![Figure B1. Tested transport allocation frontier](figures/B1-archived-transport-frontier.png)")
    obsolete = "https://github.com/leonmarienga/ML-thesis/tree/5bfb52550c8264cc1e1fc4229f1d0c5813070e0a/research/followup_20261128/request_undercount"
    if source.count(obsolete) != 1:
        raise ValueError("Expected the inherited undercount path")
    source = source.replace(obsolete, obsolete.replace("/research/followup_20261128", ""))
    ast = json.loads(subprocess.check_output(["pandoc","-f","gfm","-t","json"], input=source.encode()))
    paths, images, local = set(), set(), set()
    headings = []
    for node in nodes(ast):
        if node["t"] == "Header":
            headings.append(node["c"][1][0])
        if node["t"] in {"Link","Image"}:
            u = urlsplit(node["c"][-1][0])
            if u.scheme or u.netloc:
                continue
            if u.path:
                paths.add(unquote(u.path))
                if node["t"] == "Image":
                    images.add(unquote(u.path))
            elif u.fragment:
                local.add(unquote(u.fragment))
    if paths != {x["path"] for x in inventory["relative_dependencies"]} or images != set(inventory["image_paths"]):
        raise ValueError("Asset inventory changed")
    prior = set(inventory["verified_current_document_anchors"])
    target = "appendix-g-conditional-service-loss-after-dispatch"
    if local != prior | {target} or any(headings.count(x) != 1 for x in local):
        raise ValueError("Missing or duplicate heading links")
    if sum(x.startswith("chapter-") for x in headings) != 6 or sum(x.startswith("appendix-") for x in headings) != 7:
        raise ValueError("Expected six chapters and seven appendices")
    a.output.mkdir()
    (a.output/"THESIS_ALLOCATION_ARRIVAL_FOLLOWUP.md").write_bytes(source.encode())
    (a.output/"source_checks.json").write_text(json.dumps({
        "staged_markdown_sha256": hashlib.sha256(source.encode()).hexdigest(),
        "internal_anchors": sorted(local), "relative_dependencies": len(paths),
        "chapter_count": 6, "appendix_count": 7, "figure_count": len(images),
        "a4_or_word_render_verified": False,
        "scope": "Link inventory parity against the audited edition; no automatic validation of external links."
    }, sort_keys=True, indent=2)+"\n")

if __name__ == "__main__":
    main()
