"""Audit provider metadata and byte-range ZIP prefixes without full sensor downloads."""
from datetime import datetime
from io import BytesIO
from pathlib import Path
import csv,hashlib,json,struct,sys,zlib,zipfile

root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
meta={x:json.loads((root/f'{x}.json').read_text()) for x in ('12509249','12509774','12513461')}
all_files={f['name']:f for m in meta.values() for f in m['files']}
assert all(m['version']==2 for m in meta.values())
small={name:hashlib.md5((root/name).read_bytes()).hexdigest() for name,m in all_files.items() if m['size']<5000000}
assert all(all_files[n]['computed_md5']==h for n,h in small.items())
facts={}
for kind,zipname,needle in [
    ('raw','2_raw_data.zip','2_raw_data/data-pG71F05R-D1-W1-BL2_M2-PV-SMO.txt'),
    ('cleaned','2_cleaned_data.zip','2_cleaned_data/G71F05R_LevelInlet_System2000p1_proc_v6.csv')
]:
    arc=all_files[zipname]
    tail=(root/(kind+'.tail')).read_bytes()
    assert len(tail)==65536
    eocd=tail.rfind(b'PK\x05\x06')
    assert eocd>0
    _,disk,start_disk,disk_n,n,cd_len,cd_off,ncomment=struct.unpack_from('<4s4H2IH',tail,eocd)
    assert disk==0 and start_disk==0 and disk_n==n and eocd+22+ncomment==len(tail)
    assert cd_off+cd_len==arc['size']-len(tail)+eocd
    with zipfile.ZipFile(BytesIO(tail)) as z:
        member=z.getinfo(needle)
        archive_offset=arc['size']-len(tail)+member.header_offset
    assert n in (29,47) and archive_offset>0
    prefix=(root/(kind+'.prefix')).read_bytes()
    assert len(prefix)==131072 and prefix[:4]==b'PK\x03\x04'
    assert struct.unpack_from('<H',prefix,8)[0]==8
    length,extra=struct.unpack_from('<HH',prefix,26)
    assert prefix[30:30+length].decode()==needle
    de=zlib.decompressobj(-15)
    values=de.decompress(prefix[30+length+extra:]).decode('latin1').split('\n')[:-1]
    assert not de.eof
    fact=dict(file_id=arc['id'],full_archive_bytes=arc['size'],
              central_directory_members=n,member=needle,member_offset=archive_offset,
              compressed_member_bytes=member.compress_size,member_crc=f'{member.CRC:08x}',
              first_record_count=len(values)-1,tail_sha256=hashlib.sha256(tail).hexdigest(),
              prefix_sha256=hashlib.sha256(prefix).hexdigest())
    if kind=='raw':
        sep=';'
        fact['columns']=[s.strip() for s in values[0].split(sep)]
        fact['first_last_local']=[v.split(sep)[1].strip() for v in (values[1],values[-1])]
    else:
        table=list(csv.DictReader(values))
        gap=[r for r in table if r['value_no_errors']=='' and r['depth_s']!='']
        assert all(r['ffill']=='False' for r in gap)
        fact['first_last_utc']=[r['time'] for r in (table[0],table[-1])]
        fact['filled_unobserved']=len(gap)
        a=next(i for i,r in enumerate(table) if r['time']=='2010-08-01 21:30:00')
        fact['neighbor_triplet']=[[r[k] for k in ('time','value_no_errors','depth_s','ffill')] for r in table[a-1:a+2]]
    facts[kind]=fact
with zipfile.ZipFile(root/'#3a_Raingauges.zip') as z:
    assert z.testzip() is None
    base='#3a_Raingauges/5425_'
    assert all(base+x in z.namelist() for x in ['data.kmd','events.txt','missing_data.txt','planned_closing_and_not_accepted_data.txt','ts.txt'])
    data=z.read(base+'ts.txt').decode('latin1')
    assert data.startswith('Rainfall Intensity[mu-m/sec]:Mean_Step_Accumulated')
    assert b'Start UTC' in z.read(base+'missing_data.txt')
    # No rainfall time series or per-event values exported.
    n_rain=len(z.namelist())
print(json.dumps(dict(raw_support=facts['raw'],cleaned_support=facts['cleaned'],
                      provider_files_md5_checked=len(small),rain_members=n_rain,
                      rain_format='one-minute micrometres per second; outage and QA sidecars',
                      scoring='not performed'),indent=2))
