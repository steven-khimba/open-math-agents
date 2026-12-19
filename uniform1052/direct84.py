from fractions import Fraction as F
from pair_gap import lib
from forced_low import bound
if not __debug__:raise RuntimeError('Assertions required')
def absent_five():
    T=2*(1-F(1,64))
    stack=[(2,F(1),())]
    n=0
    while stack:
        seen,A,R=stack.pop()
        n+=1
        assert A<T
        H=int(F(2*len(R)+8)/(1-A/T))+1
        for p,ch,_,_ in lib['next_vertices'](3,0,{5},R,seen,H):
            B=A*F(p+1,p)
            if B<2:stack.append((p,B,tuple(sorted([x for x in R if x not in ch]+[p]))))
    print('without 5',n)
    assert bound(2*(1-F(1,256)))==98
    for k in range(19,84):
        from math import isqrt
        p=isqrt(2**k)+1
        assert F(k+1,2*p-1)+F(2,2**k-1)<F(1,64 if k<24 else 256)
    assert F(86,2**43-1)+F(2,2**42-1)<F(1,4*10**10)

def windows():
    with open('/tmp/fermat84_1052.txt') as f:W=[tuple(map(int,row.split())) for row in f]
    assert len(W)==26840
    total=0
    for s in range(25,82):
        u=4<<s
        for a,b in W:
            first=a+((1-a)%u)
            if first>b:continue
            for q in range(first,b+1,u):
                if q%3==2:
                    total+=1
                    assert pow(2,1<<s,q)!=q-1
    print('25 to 81',total,'excluded')
if __name__=='__main__':
    absent_five()
    windows()
