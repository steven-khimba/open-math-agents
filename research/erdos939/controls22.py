"""Regression tests for the query path, including synthetic positive and negative controls."""
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory
import os
with TemporaryDirectory() as tmp:
    code=Path('double22.cpp').read_text()
    assert code.count('generate(1,0);')==1
    # Deliberately bypass fullness generation to test detection, including carry and modular wrap.
    M=2**26-1
    cases=[(1,15,16),(1,16,17),(3,45,48),(3,48,51),
           (16*(M-1)+1,16*(M-1)+15,16*(2*M-1)),
           (1,16*M,16*M+1),(17,16*(M-1),16*M+1)]
    from math import gcd
    data=sorted(set(x for row in cases for x in row))
    baseline={(x,y,x+y) for x in data for y in data if x<y and x+y in data and gcd(x,y)==1}
    src=Path(tmp)/'control.cpp'
    src.write_text(code.replace('generate(1,0);','all={'+','.join(map(str,data))+'};'))
    exe=Path(tmp)/'control'
    check_call([os.environ.get('CXX','c++'),'-O2','-std=c++17','-pthread',str(src),'-o',str(exe)])
    out=check_output([str(exe),'12','1'],text=True)
    found=[]
    for line in out.splitlines():
        if line.startswith('solution '):
            _,a,_,b,_,c=line.split()
            found.append((*sorted([int(a),int(b)]),int(c)))
    assert set(found)==baseline and len(found)==len(baseline) and len(found)>=5,(out,baseline)
    print('Synthetic matches agree with direct enumeration:',len(found))
