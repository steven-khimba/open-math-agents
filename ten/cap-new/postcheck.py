"""Read-only second accounting of the finished cap-13 run, plus stratified samples."""
from pathlib import Path
import re, json, subprocess, hashlib, sys, time, os
from fractions import Fraction
assert __debug__
os.chdir(Path(__file__).resolve().parents[2])
sys.path.insert(0,'experiments')
from h2_3e19_charge_replay import prefix_states
from h2_3e19_phase2_reverse_prefix import reverse_prefixes
folder=Path('.cache_hargrave/h2-charge')
chain=Path('ten/10-chain.log')
if '--wait' in sys.argv:
    while 'all intervals covered and aggregate replay completed.' not in chain.read_text():
        os.kill(41080,0)
        time.sleep(60)
print('Starting independent accounting',flush=True)
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
binary=folder/'ten-rebuild/deep-full'
assert digest(binary)==digest(folder/'deep-full')=='a513732699e974e1bc124801ab4c4953253c65a1840860a22eb58e658768c273'
assert digest(Path('experiments/h2_3e19_charge_replay.py'))=='e8a7f0016b729cb5692855439a897fccef580cbeedf420e41b25dcfa7d6fcce5'
digest_cached=digest(binary)
H=2**82-1
upper=Fraction(3**14,2**22)
target=upper*Fraction(2**257,2**257+1)*Fraction(2**223,2**223+1)
states=list(prefix_states(4095,13,target,upper))
assert len(states)==len(set(states))==82478
assert set(states)==set(reverse_prefixes(13,target,upper,True))
print('Forward and reverse state sets agree',flush=True)
manifest=(folder/'ten-cap13-requests.txt').read_text().splitlines()
assert len(manifest)==3300
checkpoints=folder/'deep-cap13'
sample={}
totals={}
for lo in range(0,len(states),25):
    hi=min(lo+25,len(states))
    rows=[(H,H,target.numerator,target.denominator,3**14,2**22,0,13,4,0,hi-lo)]
    rows.extend((2**e,n) for e,n in [(38,8),(50,9),(64,10),(96,11)])
    for ends,rem,ab in states[lo:hi]:
        rows.append((rem,ab.numerator,ab.denominator,len(ends),*sorted(ends)))
    request=''.join(' '.join(map(str,row))+'\n' for row in rows).encode()
    key=hashlib.sha256(bytes.fromhex(digest_cached)+request).hexdigest()
    name=f'{lo}-{hi}-{key}.json'
    assert name==manifest[lo//25]
    file=checkpoints/name
    if not file.exists() and '--partial' in sys.argv:continue
    values=json.loads(file.read_bytes())
    assert len(values)==3 and all(type(z)==int and z>=0 for z in values)
    visits,unres,refine=values
    assert visits>=hi-lo and not unres and not refine
    totals[lo,hi]=visits
    bucket=lo//5000
    if visits<2000000 and (bucket not in sample or sample[bucket][0]<visits):
        sample[bucket]=(visits,lo,request)
print(len(totals),'chunks,',sum(totals.values()),'visits',flush=True)
if '--partial' in sys.argv:
    print('Partial checkpoint identity check only')
    sys.exit(0)
assert len(totals)==3300 and sum(b-a for a,b in totals)==82478
agg=Path('ten/10-aggregate-replay.log').read_text()
lines=re.findall(r'^(?:Checked|Reused) prefixes \[(\d+), (\d+)\): (\d+) visits, 0 unresolved\.$',agg,re.M)
assert len(lines)==3300 and {(int(a),int(b)):int(n) for a,b,n in lines}==totals
assert f'Horizon {H}: {sum(totals.values())} visits, 0 unresolved.' in agg.splitlines()
assert 'covered-prefixes=82478 of 82478; gaps=0; interval-end=82478' in Path('ten/10-coverage.log').read_text()
for visits,lo,request in sample.values():
    assert list(map(int,subprocess.check_output([binary.resolve()],input=request).split()))==[visits,0,0]
    print('Rebuilt native sample',lo,visits,flush=True)
print('Passed all-prefix digest, coverage, aggregate and sampled rebuilt-backend checks. Not a second exhaustive implementation.')
