from chain import *
from math import isqrt
def forest():
    T=F(3,2)*F(63,64)
    stack=[(2,F(1),(),1)]
    states=0
    while stack:
        seen,A,R,d=stack.pop()
        states+=1
        assert A<T
        H=int(F(2*len(R)+8+2*d)/(1-A/T))+1
        for p,children,c,_ in lib['next_vertices'](3,d,{3,5},R,seen,H):
            B=A*F(p+1,p)
            if B<F(3,2):stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p])),d-c))
    print('forest',states)
def bound():
    for r in range(182,1000):
        m=(2*r*r//32768).bit_length()+1
        assert sum(F(1,k*(r-1)) for k in range(1,m+1))+F(102,32767)<F(1,64),(r,m)
    assert F(6,999)+F(102,32767)<F(1,64)
def run():
    stats=Counter()
    for q in range(7,32768,2):
        if not lib['could_be_prime'](q):continue
        for h in (0,1):
            C=(q//3**h).bit_length()
            A=F(2**C*3**h,q)
            if C<2 or A*F(4,3)>=2:continue
            stats['cases']+=1
            if core_screen(q,h,True,C,max(7,isqrt(q)+1)) is None:
                stats['core']+=1
                continue
            fail=gap(q,(A*F(4,3),{3,5,q},1-h,C+2),stats)
            if fail:print('exception',q,h,fail,flush=True)
    print(stats)
if __name__=='__main__':
    forest()
    bound()
    run()
