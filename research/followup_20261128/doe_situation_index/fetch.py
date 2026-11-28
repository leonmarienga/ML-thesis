#!/usr/bin/env python3
"""Fetch official index HTML only; do not follow embedded report links."""
import argparse, concurrent.futures, re, subprocess
from pathlib import Path

ROOT="https://www.energy.gov"
INDEX="/ceser/storm-situation-report-archive"
HELENE="/ceser/hurricane-helene-situation-reports"
pattern=r'href="(/ceser/(?:hurricane|tropical-storm)-[a-z0-9-]+-situation-reports)"'
def fetch(url,dest):
    subprocess.run(["curl","-fsS","--retry","1","--max-time","25","--max-filesize","2000000",url,"-o",str(dest)],check=True)
def main():
    p=argparse.ArgumentParser();p.add_argument("out",type=Path);a=p.parse_args()
    a.out.mkdir()
    fetch(ROOT+INDEX,a.out/"archive.html")
    events=sorted(set(re.findall(pattern,(a.out/"archive.html").read_text())))
    assert 0<len(events)<=24 and HELENE not in events
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        jobs=[pool.submit(fetch,ROOT+u,a.out/(u.split("/")[-1]+".html")) for u in [*events,HELENE]]
        for job in jobs: job.result()
    companions=[]
    for path in events:
        slug=path.split("/")[-1]
        candidate="/ceser/listings/"+slug
        if f'href="{candidate}"' in (a.out/(slug+".html")).read_text():
            companions.append((slug,candidate))
    for slug,path in companions:
        entry=a.out/(slug+".listing.html")
        fetch(ROOT+path,entry)
        indices=sorted(set(int(i) for i in re.findall(r'href="\?page=(\d+)"',entry.read_text())))
        assert not indices or indices[-1]<=5
        for i in indices:
            if i>0:
                fetch(ROOT+path+f"?page={i}",a.out/(slug+f".listing-{i}.html"))
    print("Archive links:",len(events),"; supplemental:",1,"; companions:",len(companions))
if __name__=="__main__": main()
