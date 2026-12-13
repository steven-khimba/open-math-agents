from fermat_lift import *
from deeper import deep
N=Counter()
for line in open('lift100.log'):
    row=list(map(int,line.split()))
    q,p,k,s,t,a,b,c=row
    if p>10000 or (2*q*p<=10**7 and (q,p) not in [(67,83),(73,89),(7,13),(17,71)]):continue
    if (q,p) in [(7,13),(17,71)]:
        assert deep(row,13 if q==7 else 17)
        N['deep']+=1
    elif any(test(row,i) for i in sorted([1,2],key=lambda i:row[5+i]%2520!=1)):
        N['eliminated' if 2*q*p>10**7 else 'example']+=1
    else:
        N['pending']+=1
        print('pending',row,flush=True)
print(N)
