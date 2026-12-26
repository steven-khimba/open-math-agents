"""Upper envelopes for two groups and balanced capacity check for three."""
if not __debug__: raise RuntimeError("Enable assertions")
K=20_996_011
indices=[2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279,
         2203,2281,3217,4253,4423,9689,9941,11213,19937,
         21701,23209,44497,86243,110503,132049,216091,
         756839,859433,1257787,1398269,2976221,3021377,
         6972593,13466917]

def reach(x,i):
    steps=0
    while x<i:
        x*=2
        steps+=1
    return x,steps

def check(total,allowance):
    states={0:[(u,total-u) for u in range(1,total//2+1)]}
    for i in indices:
        nxt={}
        for k,front in states.items():
            for x,y in front:
                nxt.setdefault(k,[]).append((x,y))
                for u,v in [(x,y),(y,x)]:
                    a,t=reach(u,i)
                    if k+t<=allowance:
                        nxt.setdefault(k+t,[]).append(tuple(sorted([a+i+2,v])))
        states={}
        for k,front in nxt.items():
            top=0
            states[k]=[]
            for x,y in sorted(front,reverse=True):
                if y>top:
                    states[k].append((x,y))
                    top=y
    return min(k+reach(x,K)[1]+reach(y,K)[1]
               for k,front in states.items() for x,y in front)

if __name__=='__main__':
    a=check(300,10)
    print("two groups",a)
    assert a>=11
    assert len(indices)==39 and sum(i+2 for i in indices[:12])==505
    assert 3*K>(456+505)*2**16
    print("three groups require at least 22 exceptions for starting sum <=456")
    from dycost55 import h,certified,prod,g
    best=31**11
    for e in range(31):
        for f in range(18):
            for b in range(21):
                X=(3**e,7**f,5**b)
                B=prod(map(h,X))
                if B>2**43:continue
                u=certified(B)
                if any(u.get(p,0)>t for p,t in [(3,e),(5,b),(7,f)]):continue
                k=min(e-u.get(3,0),11)
                m=min(b-u.get(5,0),11-k)
                l=min(f-u.get(7,0),11-k-m)
                new=B*prod(map(g,X))*3**k*7**l*5**m*31**(11-k-l-m)
                if new<best:best=new;who=(e,f,b,k,l,m)
    print("even cost minimum",best,who)
    assert min(3**31//4,7**18//8,5**21//6,best)>2**43
    assert 7*9**10>2**34 and 7*9**22>36*2**60
