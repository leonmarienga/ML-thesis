"""Reconstruct a one-fire, acquisition-order geometry benchmark (no fit)."""
import csv, hashlib, math, re, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from zoneinfo import ZoneInfo
from osgeo import ogr, osr, gdal

gdal.UseExceptions()
ogr.UseExceptions()
ACRE = 4046.8564224
PREFIX = 'v2026.3/kml/'
PATTERN = re.compile(r'Caldor_(\d{4}_\d{2}_\d{2}T\d{2}_\d{2})_(\d{2})_(\d{2})\.kml')
NS = '{http://www.opengis.net/kml/2.2}'
EXPECTED = 21
OUT = Path(sys.argv[2])
OUT.mkdir(exist_ok=True)
manual = len(sys.argv)>3 and sys.argv[3]=='manual'

def srs(code):
    a = osr.SpatialReference()
    a.ImportFromEPSG(code)
    a.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    return a

XF = osr.CoordinateTransformation(srs(4326), srs(5070))

def rings(b):
    root = ET.fromstring(b)
    for raw in root.iter(NS+'Polygon'):
        p = ogr.Geometry(ogr.wkbPolygon)
        for type_ in ('outerBoundaryIs','innerBoundaryIs'):
            for bd in raw.findall(NS+type_):
                r = ogr.Geometry(ogr.wkbLinearRing)
                for vertex in bd.find('./'+NS+'LinearRing/'+NS+'coordinates').text.split():
                    x, y, *_ = map(float,vertex.split(','))
                    r.AddPoint_2D(x,y)
                r.CloseRings()
                p.AddGeometry(r)
        yield p

def read_polygons(b):
    p = '/vsimem/caldor.kml'
    gdal.FileFromMemBuffer(p,b)
    ds = ogr.GetDriverByName('KML').Open(p,0)
    assert ds, 'missing KML dataset'
    try:
        for layer in ds:
            for feat in layer:
                g = feat.GetGeometryRef()
                assert g is not None
                if g.GetGeometryName() == 'POLYGON':
                    yield g.Clone()
                else:
                    assert g.GetGeometryName() == 'MULTIPOLYGON'
                    for sub in g:
                        yield sub.Clone()
    finally:
        ds = None
        gdal.Unlink(p)

def geom(b):
    all_polys = ogr.Geometry(ogr.wkbMultiPolygon)
    repaired = 0
    def add(g):
        if g.GetGeometryName()=='POLYGON':
            all_polys.AddGeometry(g)
        elif g.GetGeometryName() in ('MULTIPOLYGON','GEOMETRYCOLLECTION'):
            for p in g:
                add(p)
        else:
            assert g.GetDimension() < 2
    for p in (rings(b) if manual else read_polygons(b)):
        p.FlattenTo2D()
        assert p.Transform(XF) == 0
        if not p.IsValid():
            repaired += 1
            p = p.MakeValid()
        add(p)
    combined = all_polys.UnionCascaded()
    assert combined and combined.IsValid() and combined.GetArea()>0
    return combined, repaired

def emit(name, rows):
    with (OUT/name).open('w',newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader(); w.writerows(rows)

with ZipFile(sys.argv[1]) as z:
    nrows = []
    for i in sorted(z.infolist(),key=lambda i:i.filename):
        if not i.filename.startswith(PREFIX) or '/' in i.filename[len(PREFIX):]:
            continue
        m = PATTERN.fullmatch(i.filename[len(PREFIX):])
        if not m:
            assert i.filename[len(PREFIX):] in ('','Caldor_perimeter_mtbs.kml')
            continue
        b = z.read(i)  # validates per-member CRC; not whole-archive MD5
        assert len(b)==i.file_size and b'<!DOCTYPE' not in b.upper()
        now, h, mm = m.groups()
        n = datetime.strptime(now,'%Y_%m_%dT%H_%M')
        local = n.replace(tzinfo=ZoneInfo('America/Los_Angeles'))
        file_literal = n.replace(tzinfo=timezone(-timedelta(hours=int(h),minutes=int(mm))))
        g, repaired = geom(b)
        nrows.append((n,local,file_literal,i,b,g,repaired))
    assert len(nrows)==EXPECTED and len({x[0] for x in nrows})==EXPECTED
    obs = []
    for n,local,literal,i,b,g,repair in nrows:
        obs.append(dict(member=i.filename,sha256=hashlib.sha256(b).hexdigest(),crc32=f'{i.CRC:08x}',
                        bytes=i.file_size,header_offset=i.header_offset,filename_clock_as_pdt=local.isoformat(),
                        filename_suffix_literal=literal.isoformat(),area_acres=f'{g.GetArea()/ACRE:.6f}',repaired_polygons=repair))
    emit('observations.csv',obs)
    pairs=[]
    for prev,cur in zip(nrows,nrows[1:]):
        prev_area,cur_area=prev[5].GetArea(),cur[5].GetArea()
        inter=prev[5].Intersection(cur[5]).GetArea()
        gain=cur[5].Difference(prev[5]).GetArea()
        loss=prev[5].Difference(cur[5]).GetArea()
        assert math.isclose(gain-loss,cur_area-prev_area,rel_tol=1e-9,abs_tol=0.001)
        assert math.isclose(inter+gain+loss,prev_area+cur_area-inter,rel_tol=1e-9,abs_tol=0.001)
        delta=(cur[1]-prev[1]).total_seconds()/60
        literal_delta=(cur[2]-prev[2]).total_seconds()/60
        assert delta>0 and literal_delta>0
        pairs.append(dict(prior=prev[3].filename.split('/')[-1],target=cur[3].filename.split('/')[-1],
                          minutes_all_pdt=int(delta),minutes_suffix_literal=int(literal_delta),
                          net_change_acres=f'{(cur_area-prev_area)/ACRE:.6f}',
                          added_acres=f'{gain/ACRE:.6f}',removed_acres=f'{loss/ACRE:.6f}',
                          persistence_abs_error_acres=f'{abs(cur_area-prev_area)/ACRE:.6f}',
                          persistence_jaccard=f'{inter/(prev_area+cur_area-inter):.9f}'))
    emit('pairs.csv',pairs)
