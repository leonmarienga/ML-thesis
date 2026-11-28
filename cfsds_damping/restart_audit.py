"""Descriptive after-results check: audit whether strict scoring drops mapped restart days."""
import collections, csv, io, json, pathlib, sys, zipfile
root,spec=map(pathlib.Path,sys.argv[1:])
out={}
for y,p in json.loads(spec.read_text()).items():
    if int(y)<2020:continue
    counter=collections.Counter()
    with zipfile.ZipFile(root/p['name']) as z,z.open(z.namelist()[0]) as f:
        rows={}
        for r in csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig')):
            key=(r['ID'].strip(),int(r['DOB']))
            if key in rows:raise ValueError('duplicate outside descriptive audit scope')
            rows[key]=[int(r['fireday']),float(r['cumuarea']),float(r['firearea'])]
    for (fid,t),(day,b,g) in rows.items():
        if g<=0 or (fid,t-1) not in rows or rows[fid,t-1][2]!=0: continue
        counter['positive_after_published_zero_prior']=1+counter['positive_after_published_zero_prior']
        if (fid,t-2) not in rows:
            counter['missing_t_minus_2']+=1;continue
        (k,a,_),(m,c,h)=(rows[fid,t-2],rows[fid,t-1])
        if (day-k,day-m)!=(2,1):counter['day_inconsistent']+=1;continue
        x,y2=(abs(c-a-h)<=.01 and c>=a),(abs(b-c-g)<=.01 and b>=c)
        if x and y2: counter['both_reconcile']+=1
        elif not x and not y2:counter['neither_reconciles']+=1
        elif not x:counter['prior_only_does_not_reconcile']+=1
        else:counter['target_only_does_not_reconcile']+=1
    out[y]=dict(counter)
print(json.dumps(out,indent=2,sort_keys=True))
