"""Produce balanced all-page overview and legible details for the changed material."""
import fitz,json
from pathlib import Path
from PIL import Image,ImageDraw
from sys import argv
pdf=fitz.open(argv[1]); out=Path(argv[2]); out.mkdir(exist_ok=True)
meta=json.loads(Path(argv[3]).read_text())
for start in range(0,len(pdf),12):
    board=Image.new('RGB',(1060,1140),'#d4dce2')
    for i,p in enumerate(pdf[start:start+12]):
        pix=p.get_pixmap(matrix=fitz.Matrix(.425,.425),alpha=False)
        x=8+i%4*265; y=7+i//4*380
        board.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(x,y))
        ImageDraw.Draw(board).text((x,y+pix.height+3),str(p.number+1),fill='black')
    board.save(out/f'contact-{start+1:02d}.png')
sel={1,3,meta['appendix_v'],meta['bibliography']}
sel.update(i for k,vals in meta['marks'].items() if k not in ('91.01%','143 reserved FY2025') for i in vals)
sel.update(i for vals in meta['new_links'].values() for i in vals)
for i in sorted(sel):
    pdf[i-1].get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False).save(out/f'detail-{i:02d}.png')
