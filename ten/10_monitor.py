"""Quick read-only snapshot of cross-checked cap 13 requests and live processes."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from datetime import datetime, timezone

root=Path('.cache_hargrave/h2-charge')
manifest=(root/'ten-cap13-requests.txt').read_bytes()
assert sha256(manifest).hexdigest()=='4358ff291ad989ca678f8f9421b5ba00b860c185e490fce7b7ae98ea798fd46e'
assert sha256((root/'deep-full').read_bytes()).hexdigest()=='a513732699e974e1bc124801ab4c4953253c65a1840860a22eb58e658768c273'
names=manifest.decode().splitlines()
assert len(names)==3300
print(datetime.now(timezone.utc).isoformat(timespec='seconds'))
directory=root/'deep-cap13'
found={p.name for p in directory.glob('*.json')}
missing=[]
prefixes=visits=unresolved=chunks=0
for i,name in enumerate(names):
    lo,hi=25*i,min(25*(i+1),82478)
    assert name.startswith(f'{lo}-{hi}-')
    if name not in found:
        if missing and missing[-1][1]==lo:missing[-1][1]=hi
        else:missing.append([lo,hi])
        continue
    a,b,c=json.loads((directory/name).read_bytes())
    assert all(type(z)==int and z>=0 for z in [a,b,c]) and a>=hi-lo
    prefixes+=hi-lo;chunks+=1;visits+=a;unresolved+=b
    if b:print('open',lo,hi,b)
print('validated chunks',chunks,'prefixes',prefixes,'of 82478 visits',visits,'unresolved',unresolved)
print('missing ranges',missing)
print('cap 13', 'INCOMPLETE' if missing else 'UNRESOLVED' if unresolved else 'all checkpoints closed')
for row in subprocess.check_output(['ps','-axo','pid,ppid,etime,time,%cpu,comm'],text=True).splitlines():
    if row.endswith(str((root/'deep-full').resolve())) or row.split()[0] in ('36789','41080'):print(row)
