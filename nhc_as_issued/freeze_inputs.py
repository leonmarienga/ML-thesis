"""Lock acquired input bytes for a durable replay and distinguish absent inputs."""
from pathlib import Path
import hashlib
import sys
D=Path(sys.argv[1])
for p in sorted(D.iterdir()):
    if p.is_file() and p.suffix!='.part':
        b=p.read_bytes()
        print(hashlib.sha256(b).hexdigest(),p.name,len(b),sep='\t')
