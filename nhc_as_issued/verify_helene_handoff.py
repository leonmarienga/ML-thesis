"""Post-result targeted source diagnosis; does not change the frozen pilot ledger."""
import hashlib, html, json, re, sys
from pathlib import Path
official,iem,list_file=map(Path,sys.argv[1:])
h=lambda b:hashlib.sha256(b).hexdigest()
assert h(iem.read_bytes())=='0577128b7cd0ff88fb1d7c2696d02fceb98a949bccb5a9078bb4f6587a586007'
assert h(list_file.read_bytes())=='7d86b661bf9f129bc1b782f6d48ec9100a491b06962363655bfc00bda011b79c'
match=[r for r in json.loads(list_file.read_text())['data'] if r['product_id']=='202409280300-KWNH-WTNT24-TCMAT4']
assert len(match)==1 and match[0]['count']==1 and match[0]['entered']=='2024-09-28T03:00:00Z'
p=r'(POST-TROPICAL CYCLONE HELENE FORECAST/ADVISORY NUMBER[^\n]*\n(?:(?!</pre>).)*?\$\$\s*\n\s*FORECASTER[^\n]*)'
a,b=[h(' '.join(re.search(p,html.unescape(f.read_text()),re.S)[1].split()).encode()) for f in (official,iem)]
assert a==b=='4c51ae2ed03ac9f90e34f32251e307b56d7c9a24c57f1f3655c9264d5326a7ab'
assert re.search(r'^WTNT24 KWNH 280249\s*$',iem.read_text(),re.M)
print(a)
