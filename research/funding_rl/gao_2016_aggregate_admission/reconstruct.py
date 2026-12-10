"""Reconcile GAO-16-797 published margins; deliberately produces no event labels."""
import csv,hashlib,json,re,subprocess,sys
from pathlib import Path
PIN={
"original":("3d4ce240a5ec6d989b1fd2218a2a6b1e961679ac7e08ceec27ae39966f75bdbb",79),
"accessible":("f3aff401c7bbd90b6f9e002727bbe484c6edc2d0406abe6fa0e710c1c1da0997",81),
}
GROUPS=("Agriculture Commerce Defense Education Energy HHS DHS HUD Interior Justice Labor DOT Treasury VA EPA GSA SBA Other Total").split()
DOD=("DOD-wide Air-Force Army-USACE NGA Total").split()
COLS=[*map(str,range(2005,2015)),"non_declaration","printed_total"]
TOKEN=re.compile(r"(?<!\S)(?:[0-9][0-9,]*|-)(?!\S)")
def amounts(s):
    return [int(m.replace(",","")) if m!="-" else 0 for m in TOKEN.findall(s)]
def page(f,p):
    return subprocess.run(["pdftotext","-f",str(p),"-l",str(p),"-layout",str(f),"-"],check=True,capture_output=True,text=True).stdout
def matrix(text,num,want,stop):
    arr=[]
    for l in text.splitlines():
        if re.search(stop,l):break
        r=amounts(l)
        if len(r)==num:arr.append(r)
    assert len(arr)==want,(num,want,len(arr))
    return arr
def extract(f,edition):
    sha,dod_page=PIN[edition]
    assert hashlib.sha256(f.read_bytes()).hexdigest()==sha,edition
    p=page(f,25).split("Federal department or agency")[1].split("Source:")[0]
    t2=[amounts(x)[0] for x in p.splitlines() if len(amounts(x))==1]
    assert len(t2)==19
    p=page(f,32).split("Mission Assignment")[1].split("Hazard Mitigation")[0]
    t5=matrix(p,11,2,r"^$")
    t10=matrix(page(f,39).split("Table 10:")[1]+page(f,40),12,38,r"Legend:|Source:.*FEMA response to")
    t25=matrix(page(f,dod_page),12,10,r"Legend:")
    return t2,t5,t10,t25
def main():
    d=Path(sys.argv[1]); out=Path(sys.argv[2]);out.mkdir(exist_ok=False)
    a=extract(d/'original.pdf','original');b=extract(d/'accessible.pdf','accessible')
    assert a==b,"two official editions did not match at printed precision"
    t2,t5,t10,t25=a
    assert t2==[r[-1] for r in t10[::2]]
    assert all(x==y[:10]+y[-1:] for x,y in zip(t5,t10[-2:]))
    assert t25[-2:]==t10[4:6]
    def discrepancy(z, i):
        by_entity=z[i:-2:2]; total=z[-2+i]
        r=[sum(v) - t for v,t in zip(zip(*by_entity),total)]
        c=[sum(v[:-1])-v[-1] for v in z[i::2]]
        return {"entity_sum_minus_printed_totals":r,"period_sum_minus_printed_entity_total":c}
    def gap(vec):return [a-b for a,b in zip(*vec)]
    gaps=gap(t10[-2:])
    differences=sum(x!=0 for x in gaps[:-1])
    assert not any(x<0 for x in gaps) and gaps[-1]==16697
    reported=[t10[-2][-1],t10[-1][-1]]
    with (out/'published_kusd.csv').open('w',newline='') as handle:
        w=csv.writer(handle,lineterminator="\n")
        w.writerow(["table","entity","quantity",*COLS])
        for name,labels,m in (("10",GROUPS,t10),("25",DOD,t25)):
            for i,row in enumerate(m):
                w.writerow([name,labels[i//2],("obligation","expenditure")[i%2],*row])
    with (out/'reconciliation.json').open('w') as f:
        json.dump(dict(included_pdf_pages={"2":[25,25],"5":[32,32],"10":[[39,40],[39,40]],"25":[79,81]},
          matching_printed_cells=sum(len(r) for r in [t2,*t5,*t10,*t25]),
          cross_table_equalities={"2_to_10":19,"5_to_10":22,"10_to_25":24},
          reported_totals_kusd=reported,non_declaration_kusd=[x[-2] for x in t10[-2:]],
          reported_obligation_minus_expenditure_kusd=dict(zip(COLS,gaps)),
          unequal_cells_excluding_total=differences,
          t10_obligation=discrepancy(t10,0),t10_expenditure=discrepancy(t10,1),
          t25_obligation=discrepancy(t25,0),t25_expenditure=discrepancy(t25,1),
          declaration_ids=0, signed_postings=0,admitted_event_labels=0),f,indent=2,sort_keys=True)
        f.write("\n")
if __name__=="__main__":main()
