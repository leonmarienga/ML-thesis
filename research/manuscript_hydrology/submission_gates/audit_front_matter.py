"""Review-copy structure inventory, not a university conformance validator."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

def check(path):
    pin="cbe0272e921a7f3dde46e7a4b16c59b7bbe909697bdd04bc905048e06fad86ba"
    actual=sha256(path.read_bytes()).hexdigest()
    if actual!=pin:
        raise ValueError("This inventory covers only the exact consolidated review DOCX")
    w="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    with ZipFile(path) as z:
        root=ET.fromstring(z.read("word/document.xml"))
    b=root.find(w+"body")
    paragraphs=["".join(t.text or "" for t in p.iter(w+"t")) for p in list(b) if p.tag==w+"p"]
    marks={"Abstract": "english_abstract_heading","Contents":"contents_heading",
            "List of figures":"figure_list_heading","List of tables":"table_list_heading",
            "References":"references_heading"}
    found={val:label in paragraphs for label,val in marks.items()}
    assert all(found.values())
    first_chapter=next(i for i,p in enumerate(paragraphs) if p.startswith("Chapter 1 "))
    front_headings=paragraphs[:first_chapter]
    candidates={"approval_page":r"(?:approval page|jury approval|thesis approval)",
                "signed_declaration":r"(?:declaration of originality|author declaration|academic integrity declaration)",
                "acknowledgments":r"acknowledg(?:e)?ments",
                "turkish_abstract":r"(?:özet|türkçe özet)",
                "abbreviations_list":r"(?:list of abbreviations|abbreviations)",
                "ai_assistance_disclosure":r"(?:ai use disclosure|ai assistance disclosure|use of artificial intelligence)"}
    front_matter_candidates={k:any(re.fullmatch(v,p.strip(),re.I) for p in front_headings)
                             for k,v in candidates.items()}
    explicit_review_copy=any("not formal submission" in p for p in front_headings)
    assert explicit_review_copy
    return {"document_sha256":actual,"present_review_copy_structures":found,
            "matching_front_matter_standalone_titles":front_matter_candidates,
            "explicit_review_copy_marker":explicit_review_copy,
            "scope":"Title presence inventory only; neither absence nor presence decides EUL requirements."}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("docx",type=Path)
    print(json.dumps(check(p.parse_args().docx),sort_keys=True,indent=2))
