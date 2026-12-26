from costcalc54 import h,certified,prod,lru_cache,log2
@lru_cache(None)
def g(x):
    return prod(h(q)**k for q,k in certified(h(x)).items() if q not in [3,5,7])
def cost(r,Bits):
    best=31**r
    for e in range(25):
      for f in range(15):
        for b in range(18):
            X=[3**e,7**f,5**b]
            B=prod(map(h,X))
            if B>=2**Bits:continue
            u=certified(B)
            if any(u.get(p,0)>t for p,t in [(3,e),(5,b),(7,f)]):continue
            k=min(e-u.get(3,0),r)
            m=min(b-u.get(5,0),r-k)
            l=min(f-u.get(7,0),r-k-m)
            new=B*prod(map(g,X))*3**k*7**l*5**m*31**(r-k-l-m)
            if new<best:best=new;who=(e,f,b,k,l,m)
    print(r,best,log2(best),who)
    return best
if __name__=='__main__':cost(8,36)
