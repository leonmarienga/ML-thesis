"""Audit PDF internal links against the same rendered PDF's heading outline."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
import argparse, json, math, re
import fitz

def inspect(path):
    with fitz.open(path) as d:
        outline={name: (page, v["to"]) for level,name,page,v in d.get_toc(simple=False) if level==1}
        names=[n for n in outline if re.match(r"Abstract$|References$|Chapter \d|Appendix [A-K] ",n)]
        expected={(n,"contents"):n for n in names}
        for letter in "DI":
            target=next(n for n in names if n.startswith(f"Appendix {letter} "))
            expected[(f"Appendix {letter}","body")]=target
        assert len(names)==19
        results={}
        external=Counter()
        for p in d:
            for link in p.get_links():
                if link["kind"]==fitz.LINK_URI:
                    external[link["uri"]]+=1
                    continue
                if link["kind"]!=fitz.LINK_GOTO:
                    raise ValueError(f"Unexpected annotation: {link}")
                label=" ".join(p.get_textbox(link["from"]).split())
                section="contents" if p.number<2 else "body"
                key=(label,section)
                dest=expected[key]
                assert key not in results
                dest_page,dest_point=outline[dest]
                actual_page=link["page"]+1
                actual_point=link["to"]
                close=math.dist(tuple(dest_point),tuple(actual_point))<=18
                results[key]={"label":label,"section":section,"link_page":p.number+1,"expected_page":dest_page,
                              "destination_page":actual_page,"heading_distance_pt":round(math.dist(tuple(dest_point),tuple(actual_point)),3),
                              "verdict":"correct" if actual_page==dest_page and close else "wrong_destination"}
        for key in expected.keys()-results.keys():
            results[key]={"label":key[0],"section":key[1],"expected_page":outline[expected[key]][0],"verdict":"missing_link"}
        pixels=[sha256(p.get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).samples).hexdigest() for p in d]
        texts=[p.get_text() for p in d]
        outline_key=[(n,v[0]) for n,v in outline.items()]
        return dict(results=sorted(results.values(),key=lambda r:(r["expected_page"],r["section"],r["label"])),
                    statuses=Counter(r["verdict"] for r in results.values()),
                    external=external,pixels=pixels,texts=texts,outline=outline_key)

def audit(original, candidate):
    a,b=(inspect(p) for p in (original,candidate))
    same={k:a[k]==b[k] for k in ("external","pixels","texts","outline")}
    assert all(same.values()),same
    assert b["statuses"]=={"correct":21},b["statuses"]
    return {"baseline_pdf_sha256":sha256(original.read_bytes()).hexdigest(),
            "candidate_pdf_sha256":sha256(candidate.read_bytes()).hexdigest(),"pages":len(b["pixels"]),
            "baseline":dict(statuses=a["statuses"], failures=[r for r in a["results"] if r["verdict"]!="correct"]),
            "candidate":dict(statuses=b["statuses"], destinations=b["results"]),
            "distinct_outgoing_urls":len(b["external"]),"external_annotation_count":sum(b["external"].values()),
            "unchanged":same,"render_comparison":"72 dpi, entire page RGB including visible content; annotations compared separately"}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("original",type=Path)
    p.add_argument("candidate",type=Path)
    a=p.parse_args()
    print(json.dumps(audit(a.original,a.candidate),sort_keys=True,indent=2))
