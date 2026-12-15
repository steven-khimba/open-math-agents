"""Reconcile and archive exactly the final 3,300 ordered checkpoint records."""
import gzip, json, hashlib, re
from pathlib import Path
assert __debug__
out=Path(__file__).resolve().parent
ten=out.parent
base=ten.parent/'.cache_hargrave/h2-charge'
manifest=(base/'ten-cap13-requests.txt').read_bytes()
assert hashlib.sha256(manifest).hexdigest()=='4358ff291ad989ca678f8f9421b5ba00b860c185e490fce7b7ae98ea798fd46e'
rows=[]
for name in manifest.decode().splitlines():
    a,b,c=json.loads((base/'deep-cap13'/name).read_bytes())
    assert a>0 and b==c==0
    rows.append([name,a,b,c])
assert len(rows)==3300
for lo,hi,filename in [(5925,60000,'10-full-resume-gap1.log'),(65425,82478,'10-full-resume-gap2.log'),(0,82478,'10-aggregate-replay.log')]:
    log=(ten/filename).read_text()
    expected={(i,min(i+25,hi)):rows[i//25][1] for i in range(lo,hi,25)}
    found=re.findall(r'^(?:Checked|Reused) prefixes \[(\d+), (\d+)\): (\d+) visits, 0 unresolved\.$',log,re.M)
    assert len(found)==len(expected)
    assert {(int(i),int(j)):int(v) for i,j,v in found}==expected
    total=sum(expected.values())
    assert f'Horizon {2**82-1}: {total} visits, 0 unresolved.' in log.splitlines()
    print(lo,hi,len(expected),total)
raw=json.dumps(rows,separators=(',',':')).encode()
(out/'cap13-counts.json.gz').write_bytes(gzip.compress(raw,mtime=0))
assert json.loads(gzip.decompress((out/'cap13-counts.json.gz').read_bytes()))==rows
print('uncompressed SHA256',hashlib.sha256(raw).hexdigest())
