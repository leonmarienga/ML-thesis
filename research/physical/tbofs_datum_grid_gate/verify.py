"""Recalculate and check the archived grid alignment and datum sign diagnostic."""
from decimal import Decimal
import json
from pathlib import Path

h=json.loads(Path('DATUM_CHECK.json').read_text(),parse_float=Decimal)
m=json.loads(Path('DATUM_OBJECTS.json').read_text())
assert len(m['downloads'])==2 and all(not x['keys'] for x in m['index'][:5])
assert len(m['index'][5]['keys'])==2
assert h['grid_shape_eta_xi']==[290,176]
assert h['grid_vs_datum_max_axis_delta_degrees']<Decimal('1e-12')
grid=h['archived_station_runs']
assert len(grid)==4
assert [row['index0_ij'] for row in grid]==[[130,256]]*2+[[120,262]]*2
for row in grid:
    assert row['base_comparison']['0']['match_under_1e-9_degrees']==71
    assert row['base_comparison']['1']['match_under_1e-9_degrees']==0
    assert row['fractional_index_n']==4
    assert row['index11']['ij_zero_based']==[51,149]
    assert row['index11']['wet_mask']==1
    assert row['index11']==grid[0]['index11']
r=grid[0]['index11']['datum_fields_m']['mllwtomsl']
gauge=Decimal('0.366') # 2018 NOAA bench mark sheet, NTDE 1983–2001.
assert r<0 and gauge>0
print('284/284 zero-based matches; 0/284 one-based matches; four fractional positions per file.')
print('Index 11 offset:',r,'m (grid field). For a hypothetical MSL-zero reading, subtracting versus adding the field differs by',-2*r,'m.')
print('Gauge MSL above MLLW:',gauge,'m. Absolute difference from grid offset magnitude:',abs(-r-gauge),'m.')
print('No signed historical datum transformation or release clock was assumed.')
