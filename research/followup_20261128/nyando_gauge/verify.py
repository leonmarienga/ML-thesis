"""Recheck source identity, table rows, and graphic ordering; not a hydrograph extraction."""
from collections import Counter
from hashlib import sha256
from math import radians, cos, sin, atan2, sqrt, hypot
from pathlib import Path
import re, subprocess, sys, tempfile
from PIL import Image

root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
for line in Path(__file__).with_name('CAPTURE_SHA256.txt').read_text().splitlines():
    digest, name = line.split()
    assert sha256((root/name).read_bytes()).hexdigest()==digest, name

def page(f,p):
    return subprocess.check_output(['pdftotext','-layout','-f',str(p),'-l',str(p),str(root/f),'-'],text=True)
for file,p,pattern in [
    ('jica.pdf',4,r'station, 1GD03, is located at the left bank at this point\s*\(Ogira\)'),
    ('jica.pdf',9,r'1GD02\s+NYANDO\s+at Ahero Bridge'),
    ('jica.pdf',9,r'1GD03\s+NYANDO\s+S\s+0 07.511"\s+E\s+35 00.061"'),
    ('plan.pdf',253,r'1GD01\s+Nyando\s+Kisumu\s+-0.1723\s+34.9209\s+Operational\s+Manual'),
    ('plan.pdf',253,r'1GD03\s+Nyando\s+Kisumu\s+-0.1254\s+35.0008'),
    ('plan.pdf',336,r'1GD03\s+NYANDO\s+34.9597\s+-0.1250\s+2 625'),
    ('plan.pdf',336,r'1GD07\s+NYANDO\s+35.1639\s+-0.1639\s+1 419'),
    ('nbi.pdf',26,r'21st to 22nd March 2026'),
    ('nbi.pdf',27,r'Figure 27: Observed water levels'),
]:
    assert re.search(pattern,page(file,p)), (file,p,pattern)
assert re.search('1GD02 Nyando River', (root/'wra.html').read_text())
assert re.search('submission of formal data requests', (root/'ecitizen.html').read_text())

def distances(p,q):
    a,b=map(radians,p); c,d=map(radians,q)
    h=sin((c-a)/2)**2+cos(a)*cos(c)*sin((d-b)/2)**2
    return tuple(6371*v for v in (2*atan2(sqrt(h),sqrt(1-h)),hypot(c-a,(d-b)*cos((a+c)/2))))
bridge=(-.172314,34.920925)
near=(-.1723,34.9209)
tele=(-.1254,35.0008)
cal=(-.1250,34.9597)
for label,p,q,lower,upper in [
    ('bridge_to_plan_1GD01',bridge,near,.003,.004),
    ('bridge_to_plan_1GD03',bridge,tele,10.2,10.5),
    ('plan_1GD03_between_tables',tele,cal,4.5,4.7),
    ('jica_1GD03_to_plan_1GD03_telemetry',(-7.511/60,35+.061/60),tele,.02,.04),
]:
    great, flat=distances(p,q)
    assert lower<great<upper and abs(great-flat)<.00001
    print(f'{label}: {great:.5f} km (map distance only)')

with tempfile.TemporaryDirectory() as temp:
    out=Path(temp)/'chart'
    subprocess.run(['pdfimages','-f','27','-l','27','-png',root/'nbi.pdf',out],check=True)
    im=Image.open(f'{out}-000.png')
    assert im.size==(936,538)
    def isblue(pixel):
        r,g,b=pixel
        return b-r>55 and b-g>25 and b>105
    y=min(y for y in range(322,390) for x in range(250,292) if isblue(im.getpixel((x,y))))
    peak=[x for x in range(250,292) if isblue(im.getpixel((x,y)))]
    assert y==328 and peak==[271,272] and all(255<x<284 for x in peak)
    for i in (374,384):
        dominant=Counter(im.getpixel((x,i)) for x in range(60,421)).most_common(1)[0][0]
        assert dominant[0]>230 and dominant[2]<60
    print('Figure 27: blue peak above plotted alarm; x between March 11 and March 21 labels.')
print('PASS: six source digests, nine table/text anchors, two authority pages and graphic bounds.')
