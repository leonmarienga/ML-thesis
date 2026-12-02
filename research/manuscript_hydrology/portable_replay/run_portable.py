#!/usr/bin/env python3
"""Replay the exact 47-page review ZIP in independently wheel-installed Python 3.13 venvs."""
import argparse
from hashlib import sha256
import io
import json
import os
from pathlib import Path,PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
OUTER_SHA = "0b1093a320e09a95c6683edee856c4ec2518e7773a909cce9fa5c92e0c65e10d"
RUNS = {
 "thesis_archive":{"notebook":"notebook/Thesis_Archive_Reproduction","runner":"notebook/run_notebook.py","evidence":"evidence","env":"archive_and_l"},
 "appendix_l":{"notebook":"Appendix_L_Replay","runner":"run_notebook.py","evidence":"evidence","env":"archive_and_l"},
 "appendix_m":{"notebook":"process-replay/Appendix_M_Replay","runner":"process-replay/run_notebook.py","evidence":"process-replay/evidence","env":"appendix_m"},
}

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def digest(b): return sha256(b).hexdigest()

def safe_name(s):
    p=PurePosixPath(s)
    return bool(p.parts) and str(p)==s and not p.is_absolute() and "\\" not in s and ".." not in p.parts and not re.search(r"fy.?2025|embargo",s,re.I)

def validate_members(z):
    names={}
    for i in z.infolist():
        mode=i.external_attr >> 16
        n=i.filename.removesuffix("/") if i.is_dir() else i.filename
        require(safe_name(n) and n not in names and not stat.S_ISLNK(mode) and i.file_size<40_000_000,
                "Unsafe or duplicate ZIP member")
        names[n]=i
    return {n:i for n,i in names.items() if not i.is_dir()}

def file_manifest(z, members, name, complete=False, base=""):
    rows={}
    for line in z.read(name).decode().splitlines():
        if not line:
            continue
        m=re.fullmatch(r"([0-9a-f]{64}) [ *](?:\./)?(.+)",line)
        require(m is not None,"Invalid checksum record")
        sha,p=m.groups()
        p=base+p
        require(p in members and p not in rows and digest(z.read(members[p]))==sha, f"ZIP member mismatch: {p}")
        rows[p]=sha
    if complete:
        require(set(rows)==set(members)-{name}, "Package manifest is incomplete")
    return len(rows)

def stage(z, files, where, prefixes=None):
    for n, info in files.items():
        if prefixes is not None and not n.startswith(prefixes):
            continue
        out=where/n
        out.parent.mkdir(parents=True,exist_ok=True)
        with out.open("xb") as f: f.write(z.read(info))

def pinned_versions(constraint):
    version={}
    for row in constraint.read_text().splitlines():
        if not row.strip(): continue
        k,v = row.split("==")
        k = re.sub(r"[-_.]+","-",k.lower())
        require(k not in version,"Duplicate normalized package pin")
        version[k] = v
    return version

def run(cmd, cwd, env, timeout=120):
    r=subprocess.run(cmd,cwd=cwd,env=env,capture_output=True,text=True,timeout=timeout)
    if r.returncode:
        # Avoid retaining raw notebook outputs or local absolute paths in QA reports.
        safe_path=r.stderr.replace(str(cwd),"<work>").replace(str(HERE),"<qa>")
        lines=[x.strip() for x in safe_path.splitlines() if any(w in x for w in
               ("error:","Error:","Execution failed in","No solution found","failed to"))]
        return {"exit":r.returncode,"diagnostic":lines[-4:]}
    return {"exit":0,"stdout":r.stdout}

def prepare(tmp, label, uv, py, expected, requirements, env):
    venv=tmp/label
    commands = [
        [uv,"--no-config","--no-progress","--color","never","venv","--python",py,str(venv)],
        [uv,"--no-config","--no-progress","--color","never","pip","sync","--no-cache","--only-binary",":all:",
         "--python",str(venv/"bin/python"),str(requirements)],
        [uv,"--no-config","--no-progress","--color","never","pip","check","--python",str(venv/"bin/python")],
    ]
    names=("empty_venv","wheel_only_sync","dependency_check")
    outcomes={}
    for n,cmd in zip(names,commands):
        r=run(cmd,tmp,env)
        outcomes[n]=r["exit"]
        if r["exit"]:
            return None,{"status":"blocked", "stage":n,**r}
    pyenv=venv/"bin/python"
    code=("import sys,json,re,importlib.metadata as m,sysconfig;"
          "print(json.dumps({'python':sys.version.split()[0],'platform':sysconfig.get_platform(),"
          "'venv':sys.prefix!=sys.base_prefix,'inventory':{re.sub(r'[-_.]+','-',d.metadata['Name'].lower()):d.version for d in m.distributions()}}))")
    r=run([str(pyenv),"-I","-B","-c",code],tmp,env)
    require(r["exit"]==0, f"Could not audit inventory: {label}")
    v=json.loads(r["stdout"])
    require(v["venv"] is True and v["python"]=="3.13.5" and v["inventory"]==expected, f"Inventory mismatch: {label}")
    return pyenv,{"status":"passed",**outcomes,**v,
                  "ship_constraints_sha256":digest(requirements.read_bytes()),"package_count":len(expected)}

def source_text(v): return "".join(v) if isinstance(v,list) else v
def cell_content(c):
    return (c["cell_type"],c.get("id"),source_text(c["source"]))
def output_content(c):
    return [(o["output_type"],o.get("name"),source_text(o["text"])) for o in c.get("outputs",[])]

def compare(source, reference, regenerated):
    s,ref,out=(json.loads(x.read_bytes()) for x in (source,reference,regenerated))
    require(s["nbformat"]==ref["nbformat"]==out["nbformat"]==4,"Notebook format mismatch")
    require([cell_content(c) for c in s["cells"]]==[cell_content(c) for c in ref["cells"]]==
            [cell_content(c) for c in out["cells"]],"Notebook cell text/order mismatch")
    expected, got=([c for c in n["cells"] if c["cell_type"]=="code"] for n in (ref,out))
    counts=[c["execution_count"] for c in got]
    require(counts==[c["execution_count"] for c in expected]==list(range(1,len(got)+1)),"Execution counts/order mismatch")
    require([output_content(c) for c in got]==[output_content(c) for c in expected],"Executed output mismatch")
    require(all(len(output_content(c))==1 and output_content(c)[0][:2]==("stream","stdout") for c in got),"Unexpected stream type")
    return {"all_cell_sources_and_ids_match":True,"total_cells":len(s["cells"]),"executed_cells":len(got),
            "stdout_text_exact":True,"byte_identical_executed_file":reference.read_bytes()==regenerated.read_bytes(),
            "notebook_metadata_exact":ref["metadata"]==out["metadata"],
            "reference_sha256":digest(reference.read_bytes()),"rebuilt_sha256":digest(regenerated.read_bytes()),
            "executed_cell_ids":[c["id"] for c in got]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive",type=Path)
    p.add_argument("--python",default="/usr/bin/python3.13")
    a=p.parse_args()
    archive=a.archive.resolve(strict=True)
    require(digest(archive.read_bytes())==OUTER_SHA,"Wrong immutable review ZIP")
    uv=shutil.which("uv")
    require(uv is not None,"uv is unavailable")
    pyver=subprocess.check_output([a.python,"--version"],text=True).strip()
    require(pyver=="Python 3.13.5","Use the exact alternate runtime 3.13.5")
    if "UV_INDEX" in os.environ or "UV_DEFAULT_INDEX" in os.environ:
        raise ValueError("Use default public wheel source for this verification")
    results,env_receipts={},{}
    with TemporaryDirectory(dir=HERE,prefix=".portable-") as d:
        tmp=Path(d)
        home=tmp/"home";home.mkdir()
        temp=tmp/"tmp";temp.mkdir()
        env=os.environ.copy()
        for key in list(env):
            if key.startswith(("UV_","PIP_","PYTHON","JUPYTER","IPYTHON")):
                env.pop(key)
        env.update(HOME=str(home),TMPDIR=str(temp),UV_NO_CACHE="1",UV_HTTP_TIMEOUT="10",UV_HTTP_RETRIES="0",
                   UV_PYTHON_DOWNLOADS="never",PYDEVD_DISABLE_FILE_VALIDATION="1")
        with ZipFile(archive) as z:
            members=validate_members(z)
            outer_count=file_manifest(z,members,"SHA256SUMS",True)
            require(len(members)==109 and outer_count==108 and z.testzip() is None,"Unexpected outer package inventory")
            payload=z.read("Appendix_L_Replay.zip")
            with ZipFile(io.BytesIO(payload)) as inner:
                inner_members=validate_members(inner)
                inner_count=file_manifest(inner,inner_members,"INPUT_SHA256SUMS",base="evidence/")
                require(inner_count==17 and inner.testzip() is None,"Unexpected Appendix L evidence bank")
                stage(inner,inner_members,tmp/"l")
            stage(z,members,tmp/"outer",("notebook/","process-replay/","evidence/"))
        o,l=tmp/"outer",tmp/"l"
        a_path=o/"notebook/observed-python312.constraints"
        a_pins=pinned_versions(a_path)
        l_pins=pinned_versions(l/"observed-python312.constraints")
        m_path=o/"process-replay/observed-python312.constraints"
        m_pins=pinned_versions(m_path)
        require(len(a_pins)==37 and a_pins==l_pins and m_pins==a_pins|{"numpy":"2.3.5"},
                "Shipped dependency inventories not as expected")
        envs={}
        for label,path,pins in (("archive_and_l",a_path,a_pins),("appendix_m",m_path,m_pins)):
            envs[label], env_receipts[label] = prepare(tmp,label,uv,a.python,pins,path,env)
        for name, data in RUNS.items():
            e=envs[data["env"]]
            if e is None:
                results[name]={"status":"blocked","reason":"exact clean wheel environment unavailable","env":data["env"]}
                continue
            cwd=l if name=="appendix_l" else o
            source=cwd/(data["notebook"]+".ipynb")
            ref=cwd/(data["notebook"]+".executed.ipynb")
            out=tmp/(name+".ipynb")
            args=[str(e),"-I","-B","-Xfrozen_modules=off",str(cwd/data["runner"]),str(source),str(cwd/data["evidence"]),str(out)]
            r=run(args,cwd,env,240)
            if r["exit"]:
                results[name]={"status":"failed","env":data["env"],**r}
                continue
            try:
                results[name]={"status":"passed","env":data["env"],**compare(source,ref,out)}
            except (ValueError,KeyError) as exc:
                results[name]={"status":"failed","env":data["env"],"reason":str(exc)}
        results["appendix_l"]["constraints_sha256"]=digest((l/"observed-python312.constraints").read_bytes())
    require(digest(archive.read_bytes())==OUTER_SHA,"Archive was changed")
    receipt={"archive_sha256":OUTER_SHA,"outer_zip_files":109,"outer_manifest_verified":108,"appendix_l_manifest_verified":17,
             "appendix_l_zip_sha256":digest(payload),"runtime":"CPython 3.13.5; Linux, x86_64; package cache off",
             "uv":subprocess.check_output([uv,"--version"],text=True).strip(),"installed":env_receipts,
             "notebooks":results,"raw_payloads_retained":False,"scope":"Only exact bundled notebook scope. No full training pipeline, Windows test, participant work or FY2025 outcomes."}
    print(json.dumps(receipt,sort_keys=True,indent=2))
    return 0 if all(r["status"]=="passed" for r in results.values()) else 1

if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError,subprocess.SubprocessError) as exc:
        print(f"PORTABLE QA STOPPED: {exc}",file=sys.stderr)
        sys.exit(2)
