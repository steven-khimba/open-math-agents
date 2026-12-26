from fermat55 import run_seed,certified
from pathlib import Path
data={}
for line in Path('small55.log').read_text().splitlines():
    v,p=map(int,line.split())
    if certified(p)=={p:1}:
        data.setdefault(v,[]).append(p)
for v,seeds in sorted(data.items()):
    for p in seeds:
        if p*2**v>=2**38:
            result=run_seed(seeds,p)
            print(v,p,result,flush=True)
            assert 110*(1+result[1])<2**39
