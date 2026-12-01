import urllib.request, urllib.parse
from pathlib import Path
for d,platform in [('2026-04-25','S1D'),('2026-05-06','S1C')]:
    q=f"Collection/Name eq 'SENTINEL-1' and ContentDate/Start ge {d}T00:00:00.000Z and ContentDate/Start lt {d}T23:59:59.999Z and startswith(Name,'{platform}_IW_GRDH') and OData.CSC.Intersects(area=geography'SRID=4326;POINT(39.6583 -0.4569)')"
    url="https://catalogue.dataspace.copernicus.eu/odata/v1/Products?"+urllib.parse.urlencode({'$filter':q,'$top':20,'$expand':'Attributes'})
    with urllib.request.urlopen(url,timeout=15) as resp: Path(f'{platform}.json').write_bytes(resp.read(2_000_000))
