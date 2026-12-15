"""Upper counts on concatenations of 0000 and 0^(b-1)1. Exact integers."""
from math import gcd,log2
m=7*11*13*17*19
for b in (1,3):
    zero=[16*x%m for x in range(m)]
    mark=[(2**b*x-1)%m for x in range(m)]
    mark=[x if gcd(x,m)==1 else m for x in mark]
    # Number of strings of bit length at least n stopped at the first tile
    # boundary reaching n, from each starting residue. Sentinel m is forbidden.
    prev=[[1]*m+[0] for _ in range(4)]
    run=0
    for n in range(1,201):
        v,w=prev[0],prev[-b]
        cur=[v[i]+w[j] for i,j in zip(zero,mark)]+[0]
        if n in (128,256,512,768):
            print(b,n,max(cur),log2(max(cur))/n)
        if n>=80 and n%10>=6 and all(x**50 <= 2**13*y**50 for x,y in zip(cur,prev[-1])):
            run+=1
        else:
            run=0
        if run>=4:
            print(b,'uniform ratio 13/50 for',n-3,'through',n)
            break
        prev=prev[1:]+[cur]
    assert run>=4
