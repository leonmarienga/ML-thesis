"""Plot exact-common-support pilot discharge; gaps are not connected."""
import csv
from datetime import datetime,timezone
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np

matplotlib.rcParams.update({"font.family":"DejaVu Sans","svg.hashsalt":"nwm-locked-la-2016",
                            "svg.fonttype":"none","axes.spines.top":False,"axes.spines.right":False,
                            "axes.labelsize":9,"axes.titlesize":10})
with Path(sys.argv[1]).open(newline="") as f:
    rows=list(csv.DictReader(f))
fig,axes=plt.subplots(2,1,figsize=(9,5.5),sharex=True)
for ax,(g,title) in zip(axes,[( "07378500","A  Denham Springs • 288/288 matched hours"),("07377500","B  Olive Branch • 280/288 matched hours")]):
    r=[x for x in rows if x["gage"]==g]
    t=[datetime.fromisoformat(x["time_utc"]) for x in r]
    specs=[("nwm_cms","NOAA retrospective simulation","#007A78","-"),
           ("persistence_cms","24-hour gauge persistence","#AD5B1D","--"),
           ("observed_cms","Approved gauge","#1A2435","-")]
    for k,label,c,ls in specs:
        values=[float(x[k]) if x["common"]=="True" else np.nan for x in r]
        ax.plot(t,values,label=label,color=c,ls=ls,lw=1.65 if k=="observed_cms" else 1.45)
    ax.set_title(title,loc="left",fontweight="bold")
    ax.set_ylabel("Discharge (m³/s)")
    ax.set_ylim(bottom=0)
    ax.grid(axis="y",alpha=.19)
    ax.margins(x=0)
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=2,tz=timezone.utc))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d",tz=timezone.utc))
axes[-1].set_xlabel("August 2016 (UTC)")
handles,labels=axes[0].get_legend_handles_labels()
fig.legend(handles,labels,loc="upper center",bbox_to_anchor=(.5,.91),ncol=3,frameon=False,fontsize=8.5)
fig.suptitle("Archived river flow and gauge measurements in the Louisiana flood",y=.97,fontsize=13,fontweight="bold")
fig.subplots_adjust(top=.81,hspace=.28,bottom=.17,left=.105,right=.97)
fig.text(.105,.033,"Only hours with both comparisons and an approved gauge value are drawn. One related event; not an operational forecast.",fontsize=7.5,color="#34445A")
out=Path(sys.argv[2])
fig.savefig(out,metadata={"Date":None} if out.suffix==".svg" else {})
