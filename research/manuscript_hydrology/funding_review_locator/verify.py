"""Verify locators in the exact Appendix W PDF and frozen 20x metrics."""
import csv
from hashlib import sha1, sha256
import pathlib
import subprocess
import sys

def main(pdf, metrics):
    data = pdf.read_bytes()
    if sha256(data).hexdigest() != "34359049edd428915284e53c4525b1ab14866ff60d11fcbe57a824d95e665c74":
        raise SystemExit("Not the pinned Appendix W review PDF")
    b = metrics.read_bytes()
    if sha1(f"blob {len(b)}\0".encode()+b).hexdigest() != "4d40bdcdd18ce9cf7220bfb11e7a338f61de6111":
        raise SystemExit("Not the frozen 20x metrics CSV")
    text=subprocess.check_output(["pdftotext","-layout",str(pdf),"-"]).decode()
    pages=text.split("\f")
    if len(pages)!=98 or pages[-1].strip():
        raise SystemExit("Expected 97 PDF pages")
    locators={
        1:["six-band benchmark reproduced 830","in 912 cases (91.01%)"],
        27:["Track A reproduced 91.01% classification accuracy","$5.015 million"],
        28:["$291.80 million","$347.66 million","Omitting the largest"],
        29:["Target-blind routing replacement trial"],
        30:["baseline correctly routed 273; the candidate correctly routed 274",
            "Table T19. Matched historical funding studies","$32.179M routed MAE","$12.063M with held true bands",
            "detected the same 11 of 13","$1,916 pooled uncorrected MAE",
            "historical intervals excluded zero","81.91%; macro F1 39.93%",
            "72-hour mission proxy matched 241 of 376"],
        81:["Appendix I","Funding research evidence map"],
        97:["W.4 Obligation maturity after day 180","$53.21 million on day 146 to $523.61 million on day 188"],
    }
    for p,needles in locators.items():
        for n in needles:
            if n.casefold() not in " ".join(pages[p-1].split()).casefold():
                raise SystemExit(f"Missing locator p. {p}: {n}")
    rows={(int(x["rank"]),x["arm"]):x for x in csv.DictReader(metrics.open())}
    for rank in [0,1]:
        base,alt=(rows[rank,j] for j in ["real_only","weighted_20x"])
        assert all([r["n"],r["tail_n"],r["tail_groups"]]==["135","11","10"] for r in [base,alt])
        assert float(alt["tail_mae"]) < float(base["tail_mae"])
        a=float(alt["mae"])-float(base["mae"])
        hits=[int(r["alerts_true_10pct"]) for r in [base,alt]]
        false=[int(r["alerts_false_10pct"]) for r in [base,alt]]
        if rank==0:
            assert (hits,false)==([8,11],[13,39])
            assert tuple(round(float(r["tail_mae"])/1e6,2) for r in [base,alt])==(347.66,291.80)
        assert round(a/1e6,2)==[-1.89,0.45][rank]
        print(f"Exclusion rank {rank}: pooled MAE contrast {a/1e6:+.2f}M; review counts "+str([h+f for h,f in zip(hits,false)]))
    print(f"{sum(map(len,locators.values()))} locators across {len(locators)} PDF pages verified")

if __name__=="__main__":
    main(*map(pathlib.Path,sys.argv[1:]))
