from math import gcd
import json
d=json.load(open('branch_search.json'))
hits={h['id']:h for l in d.values() for h in l}
boards=json.load(open('branch_desks.json'))
print('Declarations',len(hits),'problems',len({h['problemId'] for h in hits.values() if h['problemId']}),'notes',sum(map(len,boards.values())))
rot=lift=nontrivial=0
for m in range(3,81):
    for h in range(1,m):
        if m%h or m//h<3:continue
        z=2**h-1
        B=(2**m-1)//z
        for x in range(m):
            for y in range(x,m):
                rot+=1
                assert ((2**x+2**y-1)%B==0)==(x==y==m-1)
        for u in range(25):
            for v in range(25):
                val=pow(2,m*u,B*B)+pow(2,m*v,B*B)-2
                assert (val%(B*B)==0)==((u+v)%(B//gcd(B,z))==0)
                lift+=1
                nontrivial+=val%(B*B)==0 and u+v>0
print('Rotation pairs',rot,'lifts',lift,'positive lifts',nontrivial)
assert nontrivial
