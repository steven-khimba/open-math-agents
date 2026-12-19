from pair_gap import lib,F

def bound(T):
    stack=[(2,F(1),())]
    n=0
    while stack:
        seen,A,R=stack.pop()
        n+=1
        if A>=T:return seen,A,R,n
        H=int(F(2*len(R)+8)/(1-A/T))+1
        for p,children,c,_ in lib['next_vertices'](3,0,set(),R,seen,H):
            if 5 in children:continue
            B=A*F(p+1,p)
            if B<2:stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p]))))
    return n
def verify():
    assert bound(2*(1-F(1,256)))==98
    for r in range(725,2000):
        m=(2*r*r//524289).bit_length()+1
        assert sum(F(1,k*(r-1)) for k in range(1,m+1))+F(102,524288)<F(1,256)
    assert F(6,1999)+F(102,524288)<F(1,256)
    assert F(6,2**39-1)+F(102,2**43-1)<F(1,4*10**10)
    print('98 prefix states. All tail checks passed.')
if __name__=='__main__':verify()
