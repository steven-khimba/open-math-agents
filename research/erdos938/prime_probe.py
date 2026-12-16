"""Finite tests of the quartic necessary conditions over the prime field."""
def mul(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):c[i+j]+=x*y
    return [x%p for x in c]
def powr(a,m,p):
    if not m:return [1]
    b=powr(a,m//2,p)
    c=mul(b,b,p)
    return mul(c,a,p) if m%2 else c
def probe(p):
    checked=middle=passed=0
    for d in range(1,p):
        for c in range(p):
            for b in range(p):
                # scale the cubic coefficient to 1 if it is nonzero
                for a in [0,1]:
                    checked+=1
                    h=[d,c,b,a,1]
                    l=powr(h,p//2,p)
                    if l[p-1]:continue
                    middle+=1
                    r=mul(l[p:],mul(l,h,p),p)
                    if any((4*r[j*p]-(j+1)*h[j+1])%p for j in range(4)):continue
                    passed+=1
                    assert (a*a*d-c*c)%p==0,(p,h)
    print(p,checked,middle,passed,flush=True)
if __name__=='__main__':
    print('prime tested middle_zero residue_test',flush=True)
    for p in (17,19,29,31):probe(p)
