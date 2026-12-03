"""Verify exact NOAA source copies and keep the public, shifted panels out of scoring.

Save the context and plot URLs from findings.json alongside it under the filenames
in archive_files before running. Unpinned substitute files fail the byte gate.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent
archive_files = [
    ('chile20100227-modeldata.html', 'comp_2010chile.png'),
    ('tohoku.html', '2011honshu_pacific.pdf'),
]
rows = json.loads((root/'findings.json').read_text())
assert len(rows) == 2
for row, pair in zip(rows, archive_files, strict=True):
    context, plot = ((root/p).read_bytes() for p in pair)
    for key, data in [('context', context), ('plot', plot)]:
        assert hashlib.sha256(data).hexdigest() == row[key+'_sha256']
    material = ' '.join(context.decode('ascii').split())
    assert re.search(r'were run in real time before the tsunami reached', material)
    if row['episode'] == '2010 Maule':
        assert 'shifted 9 minutes later' in material and 'Hawaii and the U.S. West Coast show 9 minute early arrival' in material
        assert row['comparison_shift_minutes_region'] == [9,9]
        assert row['comparison_shift_minutes_exact_station'] == 9
        assert plot.startswith(b'\x89PNG\r\n\x1a\n')
        tool = ['tesseract', str(root/pair[1]), 'stdout']
    else:
        assert '21418 and 21401' in material
        assert '3 to 15 minute early arrival' in material
        assert 'time shifted later for comparison' in material
        assert row['comparison_shift_minutes_region'] == [3,15]
        assert row['comparison_shift_minutes_exact_station'] is None
        assert row['documented_fitted_dart_for_reported_dart_model'] == ['21418','21401']
        assert plot.startswith(b'%PDF-')
        tool = ['pdftotext', str(root/pair[1]), '-']
    assert row['station_label_on_plot'] in subprocess.check_output(tool, text=True)
    assert row['documented_fitted_dart_for_exact_panel'] is None
    assert all(row[k] is None for k in [
        'release_proof', 'original_model_series', 'target_representation_proof',
        'target_exclusion_proof',
    ])
    print(row['episode'] + ': source bytes and shift policy verified; no timing score admitted')

# A positive display delay reduces apparent early error. Fictional times only.
actual, raw, display_delay = 100, 91, 9
assert raw - actual == -9 and (raw + display_delay) - actual == 0
print('PASS: two archival exclusions and the time-shift falsification fixture')
