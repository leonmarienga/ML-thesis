"""Replay the self-authored Appendix Q notebook in Jupyter or Python isolation."""
from contextlib import chdir, redirect_stdout
from io import StringIO
import json
from pathlib import Path
from hashlib import sha256, sha1
import shutil
import sys

def clean_outputs(nb):
    nb["metadata"].pop("language_info",None)
    for c in nb["cells"]:
        if c["cell_type"]=="code":
            c["outputs"]=[];c["execution_count"]=None
            c["metadata"].pop("execution",None)
    return nb

def stdlib(source, working):
    ns={"__name__":"__appendix_q__"}
    streams=[]
    with chdir(working):
        for c in source["cells"]:
            if c["cell_type"]!="code":continue
            s=StringIO()
            with redirect_stdout(s):
                exec(compile("".join(c["source"]),"appendix-q:"+c["id"],"exec"),ns)
            streams.append(s.getvalue())
    return streams

def jupyter(source, working):
    # The in-process Jupyter kernel allows a fresh IPython namespace without
    # a TCP or IPC listener. Only this repository's notebook is executed.
    import nbformat
    from ipykernel.inprocess.manager import InProcessKernelManager
    obj=nbformat.reads(json.dumps(clean_outputs(source)),as_version=4)
    nbformat.validate(obj)
    manager=InProcessKernelManager()
    with chdir(working):
        manager.start_kernel()
        client=manager.client()
        client.start_channels()
        try:
            for cell in obj.cells:
                if cell.cell_type != "code":
                    continue
                msg_id=client.execute(cell.source,store_history=True)
                reply=client.get_shell_msg(timeout=15)
                assert reply["parent_header"]["msg_id"] == msg_id
                content=reply["content"]
                if content["status"] != "ok":
                    raise RuntimeError("\n".join(content.get("traceback",[str(content)])))
                cell.execution_count=content["execution_count"]
                text=[]
                while True:
                    msg=client.get_iopub_msg(timeout=15)
                    kind=msg["msg_type"]
                    # This in-process kernel leaves the parent header empty on
                    # stdout. A single cell in flight makes the stream unambiguous.
                    sender=msg["parent_header"].get("msg_id")
                    assert sender==msg_id or (kind=="stream" and sender is None)
                    c=msg["content"]
                    if kind=="status" and c["execution_state"]=="idle":break
                    if kind=="stream":
                        assert c["name"]=="stdout"
                        text.append(c["text"])
                    else:
                        assert kind in ("status","execute_input"), kind
                assert text, cell.id
                cell.outputs=[nbformat.v4.new_output("stream",name="stdout",text="".join(text))]
        finally:
            client.stop_channels()
            manager.shutdown_kernel()
    nbformat.validate(obj)
    return json.loads(nbformat.writes(obj))

def streams_of(nb):
    result=[]
    for i,c in enumerate((x for x in nb["cells"] if x["cell_type"]=="code"),1):
        assert c["execution_count"]==i and c["outputs"]
        assert all(o["output_type"]=="stream" and o["name"]=="stdout" for o in c["outputs"])
        result.append("".join("".join(o["text"]) for o in c["outputs"]))
    return result

def stage(src, dest):
    mfile = Path(__file__).with_name("INPUTS.json")
    manifest = json.loads(mfile.read_text(encoding="utf-8"))
    # Verify all seven bytes before creating a new output directory.
    data = []
    for e in manifest["files"]:
        p = Path(e["path"])
        assert not p.is_absolute() and ".." not in p.parts
        b = (src / p).read_bytes()
        git = sha1(f"blob {len(b)}".encode()+bytes([0])+b).hexdigest()
        if (len(b), git, sha256(b).hexdigest()) != (e["size"], e["sha"], e["sha256"]):
            raise ValueError(f"Appendix Q source mismatch before staging: {p}")
        data.append((p,b))
    dest.mkdir(parents=True,exist_ok=False)
    shutil.copyfile(mfile, dest/"INPUTS.json")
    for p,b in data:
        f = dest / "stage" / p
        f.parent.mkdir(parents=True,exist_ok=True)
        f.write_bytes(b)
    print("Copied seven verified files into a clean Appendix Q replay workspace.")

if __name__=="__main__":
    mode,src,cwd,*args=sys.argv[1:]
    if mode == "stage":
        stage(Path(src), Path(cwd))
        sys.exit(0)
    src,cwd=Path(src),Path(cwd)
    n=json.loads(src.read_text(encoding="utf-8"))
    if mode=="jupyter":
        n=jupyter(n,cwd)
        assert len(streams_of(n)) == 8
        Path(args[0]).write_text(json.dumps(n,ensure_ascii=False,indent=1,sort_keys=True)+"\n", encoding="utf-8")
        print("Jupyter executed all eight code cells; six Q1 rows reconstructed.")
    elif mode=="standard":
        expected=streams_of(n)
        generated=stdlib(n,cwd)
        assert generated==expected and len(generated)==8
        print("Isolated standard-library replay matched all eight Jupyter stdout streams.")
    else:
        raise ValueError("Specify stage, jupyter, or standard.")
