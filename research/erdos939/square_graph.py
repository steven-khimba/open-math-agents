from square_partition import rank
from itertools import product
def block(n,cycle):
    M=[[0]*n for _ in range(n)]
    for i in range(n-1+cycle):
        j=(i+1)%n
        for a,b in [(i,j),(j,i)]:M[a][b]^=1;M[a][a]^=1
    return [[int(i==j)^M[i][j]^sum(M[i][k]*M[k][j] for k in range(n))%2 for j in range(n)] for i in range(n)]
for n in range(1,81):
    for cycle in range(1+int(n>=3)):
        d=n-rank(block(n,cycle))
        assert d==((4 if cycle else 2) if n%5==0 else 0)
print('path orders 1..80, cycle orders 3..80 verified')
for t in product([0,1],repeat=5):
    if not any(t) or sum(t)%2:continue
    s=[t[i-1]^t[(i+1)%5] for i in range(5)]
    if any(x*y for x,y in zip(s,t)):continue
    v=''.join('S' if x else 'T' if y else 'C' for x,y in zip(s,t))
    assert v in 'STCTSSTCTS'
    print(v,'path' if v[0]==v[-1] else 'cycle only')
