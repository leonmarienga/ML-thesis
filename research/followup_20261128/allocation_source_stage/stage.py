"""Stage only direct, audited source dependencies; no rendering or publication."""
import argparse, hashlib, json, posixpath, subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

BASE="b346c2a7d467d0b1cce14a3870e55a932c81f94b"
MS_SHA="34d3340996542888f2119a8435850468c2390ad73b83131cd8924168150bc672"
B1_ORIGIN="research/continuous/transport_pareto/results/pareto_frontiers.png"
B1_PATH="figures/B1-archived-transport-frontier.png"
B1_SHA="fcd99867eed0b0541e1d140bd08ac55962e84a4ce51ef86b8a6c2df3a971b4fb"
TOKEN="[FIGURE:transport]"

def hash_(b): return hashlib.sha256(b).hexdigest()
def ast(text): return json.loads(subprocess.check_output(["pandoc","-f","gfm","-t","json"],input=text.encode()))
def nodes(t):
    if isinstance(t,dict):
        if "t" in t:
            yield t
        for child in t.values():
            yield from nodes(child)
    elif isinstance(t,list):
        for child in t: yield from nodes(child)

def stage(source,checkout,out):
    raw=source.read_bytes()
    if hash_(raw)!=MS_SHA:
        raise ValueError("Expected pinned allocation source")
    original=raw.decode()
    if original.count(TOKEN)!=1:
        raise ValueError("Missing or duplicate B1 marker")
    rendered=original.replace(TOKEN,"![Figure B1. Tested transport allocation frontier]("+B1_PATH+")")
    doc=list(nodes(ast(rendered)))
    headings={x["c"][1][0] for x in doc if x["t"]=="Header"}
    internal=set()
    images=set()
    anchors=set()
    for node in doc:
        if node["t"] not in ("Link","Image"):
            continue
        addr=node["c"][-1][0]; parts=urlsplit(addr)
        if parts.scheme or parts.netloc:
            continue
        path=unquote(parts.path)
        if path:
            if path.startswith("/") or posixpath.normpath(path)!=path or ".." in path.split("/"):
                raise ValueError("Unsafe relative link: "+addr)
            internal.add(path)
            if node["t"]=="Image":
                images.add(path)
        elif parts.fragment:
            anchors.add(unquote(parts.fragment))
    if not anchors<=headings:
        raise ValueError("Missing local heading anchor: "+str(sorted(anchors-headings)))
    if len(images)!=11 or B1_PATH not in images or len(internal)!=26:
        raise ValueError("Unexpected figure/path inventory")
    blobs={}
    for path in sorted(internal):
        entry=B1_ORIGIN if path==B1_PATH else "research/submission_review/"+path
        # The staged relative paths must resolve against a fixed Git tree,
        # not the checked-out or selectively populated workspace.
        b=subprocess.check_output(["git","-C",str(checkout),"show",BASE+":"+entry])
        if not b or (path==B1_PATH and hash_(b)!=B1_SHA):
            raise ValueError("Bad asset: "+path)
        blobs[path]=(entry,b)
    out.mkdir()
    (out/"THESIS_ALLOCATION_STAGED.md").write_bytes(rendered.encode())
    for path,(_,b) in blobs.items():
        p=out/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(b)
    proof={
        "input_manuscript_sha256":MS_SHA,"staged_markdown_sha256":hash_(rendered.encode()),
        "git_source_commit":BASE,"a4_or_word_render_verified":False,
        "verified_current_document_anchors":sorted(anchors),
        "image_paths":sorted(images),
        "relative_dependencies":[{"path":p,"origin":entry,"sha256":hash_(b),"size":len(b)}
                                 for p,(entry,b) in blobs.items()],
        "scope":"Direct dependencies only; linked documents, external sites and target section fragments not recursively packaged or validated."
    }
    (out/"source_manifest.json").write_text(json.dumps(proof,indent=2,sort_keys=True)+"\n")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("manuscript",type=Path);p.add_argument("checkout",type=Path);p.add_argument("stage_dir",type=Path)
    a=p.parse_args()
    stage(a.manuscript,a.checkout,a.stage_dir)
