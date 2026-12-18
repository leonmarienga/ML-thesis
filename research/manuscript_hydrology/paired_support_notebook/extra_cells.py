
# %%
def verify_bytes(folder, script, args, filename):
    here=root/"inputs"/folder
    proc=subprocess.run([sys.executable,"-I","-B",script,*args],cwd=here,capture_output=True,check=True)
    assert not proc.stderr and proc.stdout==(here/filename).read_bytes()
    return proc.stdout.decode()

cadence=verify_bytes("cadence","study.py",["../washita/series.txt"],"CHECK.txt")
assert "4-point mean 704.5" in cadence and "4-point mean 1935" in cadence
print("Washita archived series: 72 and 71 common complete hours by gauge; means 704.5 and 1935 cfs versus native 710 and 1950.")
print("One previously examined episode; not an independent forecasting test.")

# %%
brier=verify_bytes("brier","study.py",[],"CHECK.txt")
assert "free -0.238611,0.105833" in brier and "33 endpoint sets" in brier
print("Fictional paired Brier: 33 exact endpoint checks; full-roster difference ranges from -0.238611 to +0.105833.")

# %%
queues=json.loads(verify_bytes("queues","study.py",[],"result.json"))
assert queues["checks"]==280
assert sum(r["hits"]!=r["separate_hits"] for r in queues["results"])==143
print("Fictional matched review workloads: 280 exact checks; separate marginal intervals wider in 143.")

# %%
kmd=subprocess.run([sys.executable,"-I","-B","verify.py"],cwd=root/"inputs"/"kmd",capture_output=True,check=True)
assert not kmd.stderr and kmd.stdout==b"4 editions; 4 contiguous observation intervals; 18/6 UTC overlap; no scoring.\n"
print(kmd.stdout.decode().strip())
print("Rechecks transcribed support windows only; no rainfall amounts, warning lead, or receipt validation.")
