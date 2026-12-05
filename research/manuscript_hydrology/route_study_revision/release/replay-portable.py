"""Verify S, T and U source assembly and saved notebook streams."""
import subprocess,sys,tempfile
from pathlib import Path

root=Path(__file__).resolve().parent
def runner(*args,cwd=root):
    return subprocess.check_output([sys.executable,"-B","-I","-S",*map(str,args)],cwd=cwd,text=True).strip()
with tempfile.TemporaryDirectory() as d:
    for letter,patchfile,want in [
        ("s","EVIDENCE_BOUNDS.patch",root/"appendix-t"/"parent.md"),
        ("t","SOURCE_SCOPE.patch",root/"appendix-u"/"parent.md"),
        ("u","ROUTE_STUDY.patch",root/"Manuscript_Source.md"),
    ]:
        a=root/("appendix-"+letter)
        g,p=Path(d)/"generator.md",Path(d)/"patch.md"
        g.unlink(missing_ok=True);p.unlink(missing_ok=True)
        parent=a/"parent.md"
        runner(a/"integrate.py",parent,a/"source-stage",g)
        subprocess.run(["patch","--batch","--fuzz=0","-o",str(p),str(parent),str(a/patchfile)],
                       check=True,stdout=subprocess.DEVNULL)
        assert g.read_bytes()==p.read_bytes()==want.read_bytes(),letter
        print(f"Appendix {letter.upper()} source rebuild and independent patch match.")
        n=a/"notebook"
        print(runner("execute.py","--plain",cwd=n))
        if letter!="u":
            print(runner("check_mapping.py",want,cwd=n))
