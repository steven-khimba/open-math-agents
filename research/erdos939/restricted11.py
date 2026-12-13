"""Recompute the extension to {3,5,7,11}, including the base case."""
import sys
import subprocess
import twists as T
import extra as E
from finish11 import run
from pathlib import Path
if not __debug__:raise RuntimeError('Run without -O')
subprocess.run([sys.executable,'restricted.py'],check=True)
T.primes=[3,5,7,11]; T.rank={}
allrows=list(T.classes())
assert len(set(allrows))==len(allrows)==(12*10**4 + 4*4**4)//2
rows=[t for t in allrows if (t[0]*t[1]*t[2])%11==0 and t[1:]!=(-1,1) and T.viable(t)]
print('additional non-fourth locally retained',len(rows),flush=True)
for i in range(3):
    T.rank_bounds(T.curves(t)[i] for t in rows)
    rows=[t for t in rows if T.rank[T.curves(t)[i]]]
    print('after rank bound',i,len(rows),flush=True)
desc=set()
for j in (1,2,3):
    for m,h in [(11**j,1),(1,11**j)]:
        for w in [5,125]:
            v=(4*h*h,-w,m*m)
            if T.viable(v,odd_roots=True):desc.add(v)
assert desc==E.descent_cases
db=E.getdata({a*b*c*c for t in rows+list(desc) for a,b,c in E.rotations(t)})
for t in sorted(desc):
    assert E.solve(t,db)
    print('descent',t,'excluded',flush=True)
unresolved=[]
for t in rows:
    ok=E.solve(t,db)
    print('rank one',t,ok,flush=True)
    if not ok:unresolved.append(t)
last=run(unresolved)
assert last==[(20,-77,-3)],last
out=subprocess.check_output([sys.executable,'three_pass.py'],text=True)
print(out)
assert out.splitlines()[-1].startswith('0 29 0 ')
print('All patterns excluded under the prime restriction.')
