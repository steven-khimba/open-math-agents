"""Finite controls for LowPowerReturns.md."""
from sympy import factorint, primerange
assert len({pow(2,i,11) for i in range(10)})==10
assert all((t*t-t+1)%5 for t in range(5))
for m,j in zip([5,7,11,13,17,19],[4,1,2,5,1,2]):
    x=1+(2**j)*(2**m-2)
    fs=factorint(x)
    assert len(fs)>1
    print(m,j,x,fs)
found=[]
def walk(x, path, used):
    if path and (x+1)%p==0:
        found.append((p,e,*path))
    for q,f in factorint(x+1).items():
        if q==2 or q in used:
            continue
        for i in range(1,f+1):
            y=q**i
            if y>=2*p-1:
                walk(y,path+[y],used|{q})
for p in primerange(3,2000):
    for e in range(1,4):
        walk(p**e,[],{p})
assert found==[(3,2,5),(5,3,9),(7,2,25,13)]
print('all returns below 2000:',found)
