import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import math
plt.rcParams.update({"svg.hashsalt":"ea-test1-reduced", "font.size": 10,
                     "axes.spines.top":False, "axes.spines.right":False})
with Path("run-2-0.4.csv").open() as f:
    r=list(csv.DictReader(f))
t=[int(x["minute"])/60 for x in r]
fig,ax=plt.subplots(figsize=(8.5,4.5),layout="constrained")
ax.plot(t,[float(x["stage_boundary_m"]) for x in r],color="#6e7179",linestyle="--",label="Prescribed left boundary",lw=2)
for p,n,c,style in [(400,"400 m representative cell","#00658d","-"),(600,"600 m representative cell","#b14e22",":")]:
    col=f"point{p}_stage_m"
    y=[float(x[col]) if x[col] else math.nan for x in r]
    ax.plot(t,y,label=n,color=c,linestyle=style,lw=2.2)
ax.axvspan(12,20,color="#dde8ed",alpha=.55)
ax.annotate("Pond remains wet after boundary falls",xy=(16,10.256),
            xytext=(12.4,10.12),arrowprops={"arrowstyle":"-","color":"#2b414c"},color="#2b414c")
ax.set(xlabel="Simulated hours",ylabel="Water level (m)",xlim=(0,20),ylim=(9.65,10.43),
       title="Test 1: prescribed boundary and modeled pond response")
ax.legend(loc="lower left",frameon=False,fontsize=9)
ax.grid(axis="y",alpha=.22)
fig.savefig("test1-hydrograph.svg",metadata={"Date":None})
fig.savefig("test1-hydrograph.png",dpi=160,metadata={"Software":"Matplotlib"})
