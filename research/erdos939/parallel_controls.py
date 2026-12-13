from pathlib import Path
from subprocess import check_output,check_call
from tempfile import TemporaryDirectory
from math import gcd
limit=10**22
data={1}
for k in (4,5,12,32,63,64,65,68,70,72,73):
    data.update([2**k-1,2**k,2**k+1])
# Only substitute odd neighbours. Every even target must pass the small-prime sieve.
expected={(a,b,a+b) for a in data for b in data if a<b and a+b in data and gcd(a,b)==1}
def literal(n):
    return f'((U({n>>64})<<64)+{n%(1<<64)}ULL)'
with TemporaryDirectory() as tmp:
    code=Path('parallel22.cpp').read_text()
    assert code.count('kernels(1,0);')==1
    src=Path(tmp)/'control.cpp'
    src.write_text(code.replace('kernels(1,0);',''.join(f'add({literal(n)});' for n in sorted(data))))
    exe=Path(tmp)/'control'
    check_call(['clang++','-O3','-pthread','-std=c++17',str(src),'-o',str(exe)])
    out=check_output([str(exe),'22'],text=True)
    found=[]
    for line in out.splitlines():
        if line.startswith('primitive '):
            _,a,_,b,_,c=line.split()
            found.append((*sorted([int(a),int(b)]),int(c)))
    assert set(found)==expected and len(found)==len(expected),(expected-set(found),out)
    print(len(found),'matches, including',sum(c>2**64 for a,b,c in found),'above 64 bits')
