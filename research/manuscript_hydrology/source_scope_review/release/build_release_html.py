"""Rebuild the full illustrated HTML reading copy from pinned source and figures."""
import base64
from collections import Counter
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import quote

PIN = "a182045c731b4d06260db93c7c2b07cc72747cda1c60a074cecf692831a208e7"
DIALECT = "markdown-tex_math_dollars+tex_math_single_backslash+gfm_auto_identifiers-implicit_figures"
ORIGIN = "https://github.com/leonmarienga/ML-thesis/blob/"
STYLE = """<style>
html {background:#f2f4f7;color:#192230}
body {box-sizing:border-box;max-width:78ch;margin:0 auto;padding:clamp(16px,4vw,42px);
background:white;font:17px/1.55 Georgia,serif;overflow-wrap:anywhere}
h1,h2,h3 {line-height:1.2;scroll-margin-top:1rem} h1 {font-size:clamp(26px,5vw,40px)}
h2 {padding-top:.7em;border-top:1px solid #d0d8df}
a {color:#155776} a:focus-visible {outline:2px solid #125b73;outline-offset:3px}
img {max-width:100%;height:auto} table {display:block;overflow-x:auto;max-width:100%;
border-collapse:collapse;font-size:.9rem;line-height:1.32;margin:.8em 0 1.3em}
th,td {border-bottom:1px solid #ced4db;padding:.45em .55em;vertical-align:top}
th {background:#edf3f8;text-align:left;color:#193a56} .equation-scroll {display:block;max-width:100%;overflow-x:auto}
.inline-equation {display:inline-block;max-width:100%;overflow-x:auto;vertical-align:middle}
.equation-scroll:focus-visible {outline:2px solid #125b73} pre {overflow:auto}
</style>"""

def require(condition, detail):
    if not condition:
        raise ValueError(detail)

def git_blob(raw):
    return sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def walk(o):
    if isinstance(o, dict):
        if o.get("t") in {"Link", "Image"}:
            yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)

def main(source, root, manifest, output):
    raw = source.read_bytes()
    require(sha256(raw).hexdigest() == PIN, "Manuscript SHA-256 mismatch")
    spec = json.loads(manifest.read_text())
    ed = root.resolve() / spec["edition"]
    content = {}
    for rel, expected in spec["figures"].items():
        p = (ed / rel).resolve()
        require(ed in p.parents, f"Unsafe figure path: {rel}")
        data = p.read_bytes()
        require(git_blob(data) == expected, f"Figure blob mismatch: {rel}")
        mime = {".png":"image/png", ".svg":"image/svg+xml"}[p.suffix]
        content[rel] = "data:" + mime + ";base64," + base64.b64encode(data).decode()
    report=raw.decode()
    presentation = {
        "Decision-unit and admission revision, 3 December 2026 (manuscript source; not formal submission)":
            "Geographic support and service thresholds revision, 5 December 2026 (supervisor-review candidate; not formal submission)",
        "\n## List of figures\n":
            "\n- [Appendix Q Further evidence on what was available to decide](#appendix-q-further-evidence-on-what-was-available-to-decide)"
            "\n\n- [Appendix R Episode integrity, transfer sensitivity and scripted evaluation](#appendix-r-episode-integrity-transfer-sensitivity-and-scripted-evaluation)"
            "\n\n- [Appendix S Evidence when verification is incomplete](#appendix-s-evidence-when-verification-is-incomplete)"
            "\n\n- [Appendix T Geographic support and service thresholds](#appendix-t-geographic-support-and-service-thresholds)"
            "\n\n## List of figures\n",
        "\n## Chapter 1 Introduction\n":
            "\n- **Q1.** Follow-up source admission and fictional control results"
            "\n- **R1.** Checks on what may be scored or compared"
            "\n- **S1.** Bounded comparisons and admissibility decisions"
            "\n- **T1.** Geographic support and service threshold evidence"
            "\n\n## Chapter 1 Introduction\n",
    }
    for old,new in presentation.items():
        require(report.count(old)==1,"Presentation marker changed: "+old)
        report=report.replace(old,new,1)
    pre, post = report.split("\n## Appendix L ", 1)
    post = re.sub(r"\$\$(.*?)\$\$", lambda m: r"\[" + m[1].strip() + r"\]", post, flags=re.S)
    post = re.sub(r"\$([^$\n]+)\$", lambda m: r"\(" + m[1] + r"\)", post)
    require("$" not in post, "Unexpected appendix math token")
    ast = json.loads(subprocess.run(["pandoc","-f",DIALECT,"-t","json"],
                    input=(pre+"\n## Appendix L "+post).encode(),capture_output=True,check=True).stdout)
    imgs, links = Counter(), Counter()
    for item in walk(ast):
        target = item["c"][-1]
        url = target[0]
        if item["t"] == "Image":
            target[0] = content[url]
            imgs[url] += 1
        elif not url.startswith(("https://","http://","#")):
            local, _, frag = url.partition("#")
            path = spec["evidence_links"][local]["path"]
            target[0] = (ORIGIN + spec["figure_commit"] + "/" + quote(path,safe="/")
                         + ("#"+frag if frag else ""))
            links[local] += 1
    require(imgs == Counter(spec["figures"].keys()), "Figure usage mismatch")
    require(set(links)==set(spec["evidence_links"]) and sum(links.values())==23, "Evidence link usage mismatch")
    with TemporaryDirectory() as temp:
        style = Path(temp) / "style.html"
        style.write_text(STYLE)
        html = subprocess.run(["pandoc","-f","json","-t","html5","--standalone","--mathml",
                   "-H",str(style),"--metadata","pagetitle=Geographic support and service thresholds sensitivity"],
                   input=json.dumps(ast).encode(),capture_output=True,check=True)
        require(not html.stderr.strip(), html.stderr.decode())
    # Native MathML can overflow its own box on narrow viewports. The wrapper
    # keeps the entire equation reachable horizontally, including by keyboard.
    result, equations = re.subn(
        rb'(<math\b[^>]*display="block"[^>]*>.*?</math>)',
        rb'<span class="equation-scroll" role="group" aria-label="Equation" tabindex="0">\1</span>',
        html.stdout, flags=re.S)
    result, inline = re.subn(
        rb'(<math\b(?![^>]*display="block")[^>]*>.*?</math>)',
        rb'<span class="inline-equation">\1</span>', result, flags=re.S)
    require(equations + inline == 121, "MathML node count changed")
    output.write_bytes(result)
    print(json.dumps({"display_math":equations, "inline_math":inline, "figures_embedded":sum(imgs.values()), "relative_links_pinned":sum(links.values()),
          "html_sha256":sha256(result).hexdigest()},sort_keys=True))

if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
