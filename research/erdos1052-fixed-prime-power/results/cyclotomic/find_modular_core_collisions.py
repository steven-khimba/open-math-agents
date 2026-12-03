#!/usr/bin/env python3
from collections import deque
from math import isqrt
import json
import sys

bound = int(sys.argv[1])
max_ell = int(sys.argv[2])
q=int(sys.argv[4])
s=int(sys.argv[5])
base=q**(2**s)+1
sieve=bytearray(b'\1')*(bound+2)
sieve[0:2]=b'\0\0'
for p in range(2,isqrt(bound+1)+1):
    if sieve[p]:
        count=(bound+1-p*p)//p+1
        sieve[p*p:bound+2:p]=b'\0'*count
primes=tuple(p for p in range(2,isqrt(bound+1)+1) if sieve[p])

def prime_factors(n):
    for p in primes:
        if p*p > n: break
        while n % p == 0:
            yield p
            n //= p
    if n > 1: yield n


known_base = tuple(p for p in range(3,min(base,bound)+1,2)
                   if sieve[p] and p != q and base % p == 0)

def find(ell):
    seed = set(known_base)
    period=2**(s+1)*ell
    for p in range(period + 1, bound + 1, period):
        if sieve[p] and pow(q, period//2, p) == p-1:
            seed.add(p)
    seen = {}
    queue = deque()
    for p in sorted(seed):
        path = [p]
        if pow(q, 2**s*ell, p*p) == p*p-1:
            return [path, path]
        seen[p] = path
        queue.append(path)
    while queue:
        path = queue.popleft()
        n = path[-1]+1
        for p in prime_factors(n):
            if p in (2, q): continue
            extended = [*path,p]
            if p in seen:
                return [seen[p], extended]
            seen[p] = extended
            queue.append(extended)
    return None

result = {}
for ell in range(3,max_ell+1,2):
    if not sieve[ell]: continue
    got = find(ell)
    if got is not None:
        result[str(ell)] = got
print(f"{len(result)} paths for odd prime divisors: {', '.join(result)}")
open(sys.argv[3],"w").write(json.dumps(result, indent=2)+"\n")
