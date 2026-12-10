"""Add four scoped insertions to one exact six-chapter source."""
from hashlib import sha256
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
HASH='620488c272bbe25f9cf310612290e9e274d544fa4fa8d9d1e0160d48627b2e52'
INSERTIONS=(('METHODS.md','## Chapter 4 Results'),('RESULTS.md','## Chapter 5 Discussion and limitations'),
            ('DISCUSSION.md','## Chapter 6 Conclusion'),('CONCLUSION.md','## References'))
OLD='Evidence admissibility revision, 9 December 2026 (source draft; not formal submission)'
NEW='Evidence units and validation revision, 10 December 2026 (source draft; not formal submission)'


def once(text,a,b):
    if text.count(a)!=1:
        raise ValueError(f'expected exactly one {a}')
    return text.replace(a,b,1)


def main():
    initial=Path(sys.argv[1]).read_bytes()
    if sha256(initial).hexdigest()!=HASH:
        raise SystemExit('Parent edition SHA-256 mismatch')
    result=once(initial.decode(),OLD,NEW)
    undo=[]
    for file,anchor in INSERTIONS:
        key='\n'+anchor+'\n'
        insert='\n'+(HERE/file).read_text(encoding='utf-8').rstrip()+'\n\n'+anchor+'\n'
        result=once(result,key,insert)
        undo.append((insert,key))
    reverse=result
    for a,b in reversed(undo):
        reverse=once(reverse,a,b)
    reverse=once(reverse,NEW,OLD)
    if reverse.encode()!=initial:
        raise ValueError('Parent reconstruction mismatch')
    with Path(sys.argv[2]).open('xb') as f:
        f.write(result.encode())


if __name__=='__main__':
    main()
