"""Upper gap for a forest with the closed pair 9,5 and no other repeats."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
lib=run_path(str(Path(__file__).resolve().parents[1]/'research/erdos1052/erdos1052-small-sole-core.py'))
def certify():
    ceiling=F(3,2)
    target=ceiling*(1-F(1,10**6))
    stack=[(2,F(1),(),1)]
    count=maximum=0
    while stack:
        seen,A,roots,debt=stack.pop()
        count+=1
        assert A<target
        H=int(F(2*len(roots)+8+2*debt)/(1-A/target))+1
        maximum=max(maximum,H)
        if H<=seen: continue
        for p,children,charge,_ in lib['next_vertices'](3,debt,{3,5},roots,seen,H):
            assert p>seen
            B=A*F(p+1,p)
            if B<ceiling:
                R=tuple(sorted([q for q in roots if q not in children]+[p]))
                stack.append((p,B,R,debt-charge))
    print('states',count,'maximum horizon',maximum,'total bound',target*F(4,3))
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    certify()
