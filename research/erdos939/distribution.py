from collections import Counter
import sys
from crosscheck import kernels,N,isqrt
counts=Counter()
for k in kernels():
    if k%2:
        for i in range(1,isqrt(isqrt(N//k))+1,2):
            counts[k*i**4%810000]+=1
print(len(counts),counts.most_common(10))
