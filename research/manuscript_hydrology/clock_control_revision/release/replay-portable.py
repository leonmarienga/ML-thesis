"""Rebuild the manuscript twice and independently check four notebook streams."""
import subprocess,sys,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
def runner(*args,cwd=root):
    return subprocess.check_output([sys.executable,"-B","-I","-S",*map(str,args)],cwd=cwd,text=True).strip()
def apply(parent,script,claim,want,patchfile,temp):
    target,patch=temp/"generator.md",temp/"patch.md"
    target.unlink(missing_ok=True)
    patch.unlink(missing_ok=True)
    runner(script,parent,*claim,target)
    subprocess.run(["patch","--batch","--fuzz=0","-o",str(patch),str(parent),str(patchfile)],
                   check=True,stdout=subprocess.DEVNULL)
    assert target.read_bytes()==patch.read_bytes()==want.read_bytes(),str(script)
with tempfile.TemporaryDirectory() as d:
    for letter,patchfile,want in [
        ("s","EVIDENCE_BOUNDS.patch",root/"appendix-t"/"parent.md"),
        ("t","SOURCE_SCOPE.patch",root/"appendix-u"/"parent.md"),
        ("u","ROUTE_STUDY.patch",root/"appendix-v"/"parent.md"),
        ("v","TIMING_RESERVE.patch",root/"appendix-v"/"synthesis"/"parent.md"),
    ]:
        a=root/("appendix-"+letter)
        apply(a/"parent.md",a/"integrate.py",[a/"source-stage"],want,a/patchfile,Path(d))
        print(f"Appendix {letter.upper()} source rebuild and independent patch match.")
        n=a/"notebook"
        print(runner("execute.py","--plain",cwd=n))
        if letter in {"s","t"}:
            print(runner("check_mapping.py",want,cwd=n))
    s=root/"appendix-v"/"synthesis"
    c=root/"clock-revision"
    apply(s/"parent.md",s/"consolidate.py",[],c/"parent.md",s/"CONCLUSION.patch",Path(d))
    print("Chapter 6 synthesis rebuild and independent patch match.")
    apply(c/"parent.md",c/"build.py",[],root/"Manuscript_Source.md",c/"CLOCK_CONTROLS.patch",Path(d))
    assert runner(c/"verify.py",c/"parent.md",root/"Manuscript_Source.md")== (c/"CHECK.json").read_text().strip()
    print("Warning-clock source rebuild, independent patch and structure match.")
