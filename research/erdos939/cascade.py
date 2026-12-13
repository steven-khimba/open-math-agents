from joint import *
from math import prod
from collections import defaultdict
def factors(n):
    l=2
    while l*l<=n:
        if n%l==0:
            k=1
            while n%l==0:n//=l;k*=l
            yield l,k
        l+=1
    if n>1:yield n,n
def certificates(d,data):
    G,orders,gens=data[d];proof={}
    for q in qs:
        if d%q==0:continue
        L=points(q,d%q)
        for l,k in factors(len(L)):
            if l in proof:continue
            multiples={mul(l,P,q,d) for P in L}
            if all(add(reduction(G,q),Q,q,d) not in multiples for Q in [None]+[reduction(H,q) for H in gens]+([add(reduction(gens[0],q),reduction(gens[1],q),q,d)] if len(gens)==2 else [])):
                proof[l]=q
    return proof
def cascade(t,data):
    ds=[];conditions={};tors={}
    for i,(a,b,c) in enumerate(rotations(t)):
        d=a*b*c*c
        if d not in data:continue
        G,orders,gens=data[d]; assert all(o==2 for o in orders)
        proof=certificates(d,data)
        k,S=constraints((a,b,c),data,(-i)%3)
        if not all(l in proof for l,_ in factors(k)):continue
        ds.append((i,d,G,gens,proof))
        tors[i]={T for n,T in S}
        for l,m in factors(k):conditions[i,m]={(n%m,T) for n,T in S}
    if not ds:return
    tabs={}
    for q in qs:
        if q<11:continue
        reps={}
        for i,d,G,gens,proof in ds:
            N=len(points(q,d%q));M=prod(k for l,k in factors(N) if l not in proof)
            h=mul(M,reduction(G,q),q,d)
            tab=defaultdict(list)
            for T in tors[i]:
                P=None
                for n,H in zip(T,gens):P=add(P,mul(n*M,reduction(H,q),q,d),q,d)
                Q=P;j=0
                while True:
                    tab[Q].append((j,T));j+=1;Q=add(Q,h,q,d)
                    if Q==P:break
            reps[i]=(d,M,tab,j)
        rows=[]
        for xyz in allimages(t,q):
            row={}
            for i,(d,M,tab,j) in reps.items():
                pt=project(rotations(t)[i],rotations(xyz)[i],q)
                options=tab[mul(M,pt,q,d)]
                if not options:break
                row[i]=options
            else:rows.append(row)
        tabs[q]=(reps,rows)
    for it in range(50):
        changed=False
        for q,(reps,rows) in tabs.items():
            passing=[]
            for row in rows:
                R={}
                for i,opts in row.items():
                    j=reps[i][3]
                    R[i]=[(n,T) for n,T in opts if T in tors[i] and all(any(T==U and (n-v)%gcd(j,m)==0 for v,U in S) for (a,m),S in conditions.items() if a==i and gcd(j,m)>1)]
                    if not R[i]:break
                else:passing.append(R)
            if not passing:return ('empty',it,q)
            tabs[q]=(reps,passing)
            for i,(_,_,_,j) in reps.items():
                candidates={pair for row in passing for pair in row[i]}
                ts={T for n,T in candidates}
                if ts!=tors[i]:tors[i]=ts;changed=True
                for l,m in factors(j):
                    vals={(n%m,T) for n,T in candidates}
                    if len(vals)==m*len(tors[i]):continue
                    if conditions.get((i,m))!=vals:
                        changed=True;conditions[i,m]=vals
        if not changed:break
    return ('survives',it,[(q,len(rows)) for q,(_,rows) in tabs.items() if len(rows)<5])
if __name__=='__main__':
    rows=[ast.literal_eval(l.split(' unresolved')[0]) for l in open('full.log') if 'unresolved' in l]
    data=getdata({a*b*c*c for t in rows for a,b,c in rotations(t)})
    for t in rows:print(t,cascade(t,data),flush=True)
