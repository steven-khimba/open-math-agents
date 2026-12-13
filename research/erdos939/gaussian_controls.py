"""Enumerate the two splits directly and compare with linear elimination."""
from gaussian_rows import *
from quartic_rows import prime
def brute(A,B,C,t):
    choices=[[(a,b),(a,-b)] for a,b,j in map(prime_data,sorted(A))]
    def square(y,p):return pow(y,(p-1)//2,p)==1
    for flags in product([0,1],repeat=len(B|C)):
        one={p for p,f in zip(sorted(B|C),flags) if f}
        U=prod(C&one);V=prod(C-one);F=prod(B&one);G=prod(B-one)
        if (U+(1<<t)*V-F)%8:continue
        if any(not square((G if p in one else F)*2*U,p) for p in B):continue
        if any(not square(F*((1<<t)*V if p in one else U),p) for p in C):continue
        for factors in product(*choices):
            a,b=1,0
            for c,d in factors:a,b=a*c-b*d,a*d+b*c
            good=True
            for p in A|B|C:
                j=prime_data(p)[2]
                if p in A:
                    if (a+b*j)%p==0:j=-j
                    ref=2*U
                    if not square(F*U*(1-j),p):good=False;break
                elif p in B:ref=U*(1-j if p in one else 1+j)
                else:ref=F*(j if p in one else 1)
                if not square(ref*(a+b*j),p):good=False;break
            if good:return True
    return False
def run():
    primes=[q for q in range(5,230,8) if prime(q)]
    cnt=Counter()
    for H in combinations(primes,5):
        cnt['sets']+=1
        parts=recover(H)
        if not parts:continue
        cnt['graph']+=1
        ok=False
        for S,T,C in parts:
            for t in (2,3,4):
                A,B=(S,T) if t%2 else (T,S)
                flag=possible(A,B,C,t)
                assert flag==brute(A,B,C,t)
                cnt['compared']+=1
                ok|=flag
        cnt['remaining']+=int(ok)
    print(cnt)
    for H in [{5,13,29,53,61},{5,13,101,109,2389},{5,37,109,181,3413}]:
        parts=recover(H)
        print(sorted(H),len(parts),[sum(brute(*((S,T,C) if t%2 else (T,S,C)),t) for S,T,C in parts) for t in (2,3,4)])
if __name__=='__main__':run()
