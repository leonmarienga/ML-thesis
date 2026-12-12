"""Read-only ZIP gate; optional extraction to a new directory. Python 3.10+."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
import re
import stat
import unicodedata
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

ZIP_SHA = '6cec84af3ccc33e4444db0881ffb0e1de7d6a465686134b880d9b1d84dae814f'
INDEX = 'START_HERE.html'
RESERVED = {'CON','PRN','AUX','NUL','CONIN$','CONOUT$'} | {
    f'{p}{n}' for p in ('COM','LPT') for n in '123456789¹²³'
}

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def units(s):
    return len(s.encode('utf-16-le'))//2

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):
            h.update(block)
    return h.hexdigest()

def audit_names(infos):
    names={}
    explicit=set()
    for i in infos:
        n=i.orig_filename
        require(n==i.filename and not i.flag_bits & 1,'truncated or encrypted entry')
        mode=stat.S_IFMT(i.external_attr>>16)
        require(mode in (0,stat.S_IFDIR if i.is_dir() else stat.S_IFREG),'not regular file/directory')
        parts=n.removesuffix('/').split('/')
        for p in parts:
            require(p not in ('','.','..') and p[-1] not in ' .' and units(p)<=255,n)
            require(not re.search(r'[<>:"\\|?*\x00-\x1f]',p),n)
            require(p.split('.')[0].rstrip().upper() not in RESERVED,n)
        path='/'.join(parts)
        require(path not in explicit,'duplicate exact path '+path)
        explicit.add(path)
        for k in range(1,len(parts)+1):
            this='/'.join(parts[:k])
            kind='dir' if k<len(parts) or i.is_dir() else 'file'
            key=unicodedata.normalize('NFC',this).casefold()
            require(names.setdefault(key,(this,kind))==(this,kind),'path collision '+this)
    return list(names.values())

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.targets=[]
    def handle_starttag(self, tag, attrs):
        require(tag!='base','base URL not allowed')
        if tag=='a':
            self.targets.extend(v for k,v in attrs if k=='href' and v is not None)

def links(z,paths):
    l=Links()
    l.feed(z.read(INDEX).decode())
    found=[]
    for raw in l.targets:
        u=urlsplit(raw)
        path=unquote(u.path)
        require(not (u.scheme or u.netloc or u.query or u.fragment) and path in paths,
                'not a local entry: '+raw)
        found.append(path)
    require(len(found)==len(set(found)),'duplicate index destinations')
    return found

def inspect(archive,dest):
    require(digest(archive)==ZIP_SHA,'archive SHA-256 mismatch')
    with ZipFile(archive) as z:
        infos=z.infolist()
        names=audit_names(infos)
        files={i.filename for i in infos if not i.is_dir()}
        expected={}
        for row in z.read('SHA256SUMS').decode().splitlines():
            m=re.fullmatch(r'([0-9a-f]{64})  (.+)',row)
            require(m and m[2] not in expected,'invalid manifest row')
            expected[m[2]]=m[1]
        require(expected.keys()==files-{'SHA256SUMS'},'manifest roster mismatch')
        for name,sha in expected.items():
            require(hashlib.sha256(z.read(name)).hexdigest()==sha,'digest '+name)
        target_links=links(z,files)
        if dest is not None:
            require(not dest.exists(),'extraction directory must not exist')
            dest.mkdir()
            z.extractall(dest)
            for name,sha in expected.items():
                require(digest(dest.joinpath(*PurePosixPath(name).parts))==sha,'extracted digest '+name)
        f=max(files,key=lambda s:(units(s),s))
        folders=[p for p,kind in names if kind=='dir']
        d=max(folders,key=lambda s:(units(s),s))
        return dict(payload_hashes=len(expected),zip_entries=len(infos),links=target_links,
                    longest_file=f,longest_file_utf16=units(f),longest_dir=d,longest_dir_utf16=units(d),
                    unicode_and_case_paths='no conservative collision',archive_sha256=ZIP_SHA)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('archive',type=Path); p.add_argument('--extract-to',type=Path)
    a=p.parse_args()
    print(json.dumps(inspect(a.archive,a.extract_to),indent=2))
