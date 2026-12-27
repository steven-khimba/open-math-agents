"""Small binary exponents with VH <= 116278125."""
from math import gcd
from reserve57 import blocks,values,bisect_right,LIMIT,factors,h
def run(a,bound=2**24):
    count=maximum=0
    hits=[]
    seed={}
    y=2**a+1
    p=3
    while p*p<=y:
        while y%p==0:
            seed[p]=seed.get(p,0)+1
            y//=p
        p+=2
    if y>1:seed[y]=1
    def visit(n,d,start,chosen,b,pending):
        nonlocal count,maximum
        count+=1
        g=gcd(n,d)
        n//=g
        d//=g
        if n==d:
            hits.append(tuple(chosen.values()))
            return
        assert n<d
        t=(d&-d).bit_length()-1
        if t==0 or len(pending)>t:return
        if any(n%p==0 for p in chosen):return
        last=values[start-1] if start else 1
        lower=max(last,(n-1)//(d-n))
        upper=t*d//(d-n)-1
        required=1
        for p,e in pending.items():
            y=p**e
            while y<=lower:y*=p
            charge=y//p**seed[p] if p in seed else h(y)
            required*=charge
            if required>b:return
            if p in seed:upper=min(upper,b*p**seed[p])
            else:upper=min(upper,b*(1<<(t-len(pending)+1))-1)
        if upper<=lower:return
        maximum=max(maximum,upper)
        assert upper<=LIMIT,(a,upper,n,d,chosen)
        first=bisect_right(values,lower,lo=start)
        for i in range(first,bisect_right(values,upper,lo=first)):
            x,p,e=blocks[i]
            if p in chosen or e<pending.get(p,0) or (x+1)%(1<<(t+1))==0:continue
            cost=x//p**seed[p] if p in seed else h(x)
            if cost>b:continue
            rest=pending.copy()
            rest.pop(p,None)
            for q,k in factors(h(x)):
                if q not in chosen:rest[q]=rest.get(q,0)+k
            visit(n*(x+1),d*x,i+1,chosen|{p:x},b//cost,rest)
    visit(2**a+1,2**(a+1),0,{},bound,seed)
    print(a,count,maximum,hits,flush=True)
if __name__=="__main__":
    for a in range(1,29):run(a,116278125)
