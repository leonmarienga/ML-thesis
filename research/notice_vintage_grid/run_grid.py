"""Locked deterministic notice-vintage model; no real observations."""
import csv
from hashlib import sha256
from itertools import product
import sys
from pathlib import Path

here=Path(__file__).parent
raw=(here/'PROTOCOL.md').read_bytes()
assert sha256(raw).hexdigest()=="148bd003fe29caa52693bdece5d97452e038436687b431ee731c98b5131f407d"

def decisions():
    for world,(opening,reclosing,delay,offset,vehicle) in enumerate(product((1,3,5),(False,True),(0,2),(-2,0,2),("standard","wide")),1):
        close=opening+2 if reclosing else None
        target=opening+offset
        standard=vehicle=="standard"
        for time in range(1,9):
            truth=standard and opening<=time and (close is None or time<close)
            known_open=opening+delay<=time
            known_close=close is not None and close+delay<=time
            plan=(target<=time or known_open) and not known_close
            report=standard and known_open and not known_close
            fresh=report and time-opening-delay<=1
            yield (world,opening,int(reclosing),delay,offset,vehicle,time,int(truth),int(plan),int(plan and standard),int(report),int(fresh))

if __name__=="__main__":
    w=csv.writer(sys.stdout,lineterminator="\n")
    w.writerow(("world","open_day","reclosing","delay","plan_offset","vehicle","day","oracle","plan_binary","plan_class","report_class","fresh_report_class"))
    w.writerows(decisions())
