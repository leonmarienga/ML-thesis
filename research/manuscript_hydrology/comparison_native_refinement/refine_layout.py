"""Adjust precisely two new tables; do not alter evidence or inherited content."""
from pathlib import Path
import hashlib,json,sys
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Twips
from lxml.etree import tostring

source,output=map(Path,sys.argv[1:])
d=Document(source)
before=[tostring(x) for x in d.element.body]
plan={
 ('Event and transfer scope','Common slots','Persistence','Local trend','Square-root transfer','Interpretation'):
    [1750,900,1060,1060,1230,1920],
 ('Component','Test result','Limit of the result'): [1800,3080,3040],
}
changes={}
for headers,widths in plan.items():
 t,=[x for x in d.tables if tuple(c.text for c in x.rows[0].cells)==headers]
 at=d.element.body.index(t._tbl)
 orig=[[c.text for c in row.cells] for row in t.rows]
 assert sum(widths)==sum(col.width.twips for col in t.columns)
 for col,w in zip(t.columns,widths): col.width=Twips(w)
 for i,row in enumerate(t.rows):
  for cell,w in zip(row.cells,widths):
   cell.width=Twips(w)
   for p in cell.paragraphs: p.paragraph_format.keep_with_next=i<len(t.rows)-1
  trPr=row._tr.get_or_add_trPr()
  if trPr.find(qn('w:cantSplit')) is None: trPr.append(OxmlElement('w:cantSplit'))
 changes[at]=(orig,widths)
d.save(output)
result=Document(output)
assert len(result.element.body)==len(before)
for i,e in enumerate(result.element.body):
 if i not in changes: assert tostring(e)==before[i],i
for table in result.tables:
 at=result.element.body.index(table._tbl)
 if at not in changes: continue
 orig,widths=changes[at]
 assert [[c.text for c in row.cells] for row in table.rows]==orig
 assert [col.width.twips for col in table.columns]==widths
print(json.dumps({"unchanged_body_nodes":len(before)-len(changes),"modified_tables":len(changes),
 "table_widths_twips":{v[0][0][0]:v[1] for v in changes.values()},
 "docx_sha256":hashlib.sha256(output.read_bytes()).hexdigest()},indent=2))
