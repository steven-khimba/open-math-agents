"""Prime forcing for 4-full neighbours of powers of two. No external prime tables."""
def primes(N):
    sieve=bytearray([1])*(N+1)
    for i in range(2,N+1):
        if not sieve[i]:continue
        yield i
        if i*i<=N:sieve[i*i::i]=bytes((N-i*i)//i+1)

def run(N):
    M={k:1<<k for k in range(7)}
    M[-1]=2
    count={k:0 for k in M}
    for q in primes(N):
        if q==2:continue
        a=pow(2,(q-1)//((q-1)&(-(q-1))),q)
        s=0
        while a!=1:a=a*a%q;s+=1
        for k in ([s-1] if 1<=s<=7 else [])+([-1] if s<=1 else []):
            if pow(2,M[k]%(q-1),q)!=(1 if k==-1 else q-1):continue
            v=1
            while v<4 and pow(2,q-1,q**(v+1))==1:v+=1
            if v<4:
                assert v==1, (k,q,v)
                M[k]*=q**(4-v)
                count[k]+=1
    for k in sorted(M):
        m=M[k]
        power=0
        while m>10**(power+100):power+=100
        while m>10**(power+1):power+=1
        print(k,count[k],power,m%1000000007,m%1000000009)
if __name__=='__main__':run(10**6)
