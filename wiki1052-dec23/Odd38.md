# Odd binary exponents force a fixed reciprocal cost

Let a=ν₂(n) be odd and at least 11. Use the chains and paid
target set T of [Support37](Support37.md). Then unconditionally

    Σ_{q∈T} 1/q > 1/500.

Thus bounded cardinality |T|≤M forces a target below 500M.
In particular purely moving bounded sets cannot occur in this
case. The estimates use the elementary Selberg argument of
[Moving37](Moving37.md), with both residue classes at once and
a sharper bound for the sieve remainder. All logs are natural.

Suppose the sum is at most 1/500. Every prime of T is then
greater than 500. By the odd telescoped identity each end base
outside T divides Y=2^a+1, since its only other possible payment
is the head 2r−1 requiring a repeated end r^e. For any odd prime
r dividing Y the order of 2 modulo r has two-part two. Thus
r≡1 or 3 modulo eight by the quadratic character of 2. More
precisely, for u the odd part of r−1,

    2^u ≡ −1 mod r.

If 3 does not divide a, we may also remove the entire three-part
of u in this test, since the order divides 2a.

## The small heads

An odd chain starting at x contributes at most 2/(x−1) to
log abundance. First count the heads with x+1=2^t v where v>1
is odd and supported on T. These include the free heads whose
target is in T. As in Reciprocal37 their total is at most

    (1000/499)(exp(1/499)−1) < 0.0041.

The binary contribution is below 0.0005. The seed 3 divides Y
with order 1+ν₃(a). A head 3 can only end at 3, since 5 cannot
be an end and 9 repeats its base. A head 5 can only end at 9,
since 5 and 17 cannot be ends and 33 is not a prime power.
Such a head gives another payment to 3, so either possibility
requires 3∤a. They are mutually exclusive and either contributes
log(4/3)<0.288.

For all remaining heads with x+1=2^t, t is prime by the
factorisation argument of Moving37. The chain 7,13,25,49
repeats a base and no preceding term has eligible end base.
For 31,61,121,241 the next term is 481=13·37, so the cost
is at most log(256/241). The head 127 has no continuation
since 253=11·23, and 127 itself has order seven for 2.
Adding all odd t≥11 gives a total below

    log(256/241) + (1024/1023) Σ_{odd t≥11} 2^(1−t) < 0.062.

It remains to consider 2r−1 for primes r>3 dividing Y. If
2r−1=b^d is a proper prime power, d is a power of two by
factoring b^d+1. For odd b from 3 to 499 and d=2,4,8,16
the first modular test above always fails, even allowing
composite b. For d≥32 in this range the total is bounded by
250 times Σ_{d≥32} 2/(3^d−1). For odd b≥501 sum all
d≥2, bounding 2/(b^d−1) by (501²/(501²−1))2/b^d.
Since 2/(b(b−1))≤2/(b−1)², integral comparison gives
a combined cost below 0.0021.

## Prime pairs through four billion

If x=2r−1 is prime, r≡1 modulo three since r>3. Thus
r≡1 or 19 modulo 24. Up to B=4000000000, applying the
order tests and summing 1/(r−1) gives a bound of 0.122
in general, or 0.0112 if 3∤a. Here is a reproducible
integer check, also covering the proper power exclusion.
The sieve strikes odd divisors coprime to six in both
progressions, omitting a hit equal to the divisor itself.

```python
from math import isqrt
for b in range(3,501,2):
    for d in (2,4,8,16):
        r=(b**d+1)//2
        u=r-1
        while u%2==0: u//=2
        assert pow(2,u,r)!=r-1

B=4000000000
Q=10**14
for c in (1,19):
    N=(B-c)//24
    a=bytearray([1])*(N+1)
    for p in range(5,isqrt(2*B)+1,2):
        if p%3==0: continue
        for m,r in [(24,c),(48,2*c-1)]:
            i=(-r*pow(m,-1,p))%p
            if m*i+r==p: i+=p
            if i<=N: a[i::p]=bytes((N-i)//p+1)
    s=t=0
    i=a.find(1,int(c==1))
    while i!=-1:
        r=24*i+c
        u=r-1
        while u%2==0: u//=2
        if pow(2,u,r)==r-1:
            s+=(Q+r-2)//(r-1)
            while u%3==0: u//=3
            if pow(2,u,r)==r-1: t+=(Q+r-2)//(r-1)
        i=a.find(1,i+1)
    print(c,s,t)
```

The two output rows, in units of 1/Q, are

    1     449899497647    123151644064
    19  11686554375310    989327474708

## A bound for both tails

For X≥B set u=log X and z=√X/u. Use the weights of
[Moving37](Moving37.md#an-explicit-tail-for-the-prime-pairs)
on each progression 24k+c, 48k+2c−1. They have two distinct
forbidden classes at every prime above three. With g squarefree
supported away from six, g(p)=2/(p−2), put G=Σ_{d≤z}g(d).
For either class the count with B<r≤X is at most

    z + X/(24G) + (Σ_{d≤z} |λ_d| 2^ω(d))².

The first term absorbs r≤z. For the last term the explicit
weights in Moving37 give exactly

    Σ |λ_d| 2^ω(d) = (1/G) Σ_{n≤z} g(n) Σ_{d|n} d
                    ≤ 0.303 z(log z+9)/G.                           (1)

Here are both estimates needed to justify the constants. Put
A(v)=Σ_{j≤v,(j,6)=1}1/j for v≥1. Then

    log v + 1.38 ≤ 3A(v) ≤ log v + 3.

For v<100 check at the integer endpoints on either side as
below. For v≥100 inclusion-exclusion from the harmonic sums
gives 3A(v)−log v within 12/v of
γ+log 2+(log 3)/2, using |H_floor(t)−log t−γ|≤1/t.
Also the count of j≤v coprime to six is at most v/3+2/3.
Thus Σ_{n≤v,(n,6)=1} τ(n)≤v(log v+9)/9 by summing this
count at v/j over eligible j.

For squarefree n in (1) the summand g(n)Σ_{d|n}d equals
τ(n)∏_{p|n}(1+3/(p−2)). Expand this product over divisors
and use τ(dm)≤τ(d)τ(m) and the preceding estimate. The
extra factor is bounded by

    ∏_{p≥5}(1+6/(p(p−2))) ≤ exp(Σ_{odd j≥5} 6/(j(j−2))) = exp(1).

Since exp(1)/9<0.303, this proves (1).

As in Moving37, grouping by radical gives
G≥Σ_{n≤z,(n,6)=1}τ(n)/n. Summing A(z/j)/j and using the
lower bound on A twice gives, with w=log z,

    G ≥ (w²+5.52w+3.8)/18 =: G₀(w).

Indeed the sum is at least (∫₁^z A(v)dv/v + 1.38A(z))/3.

Partial summation bounds the total tail cost by B/(B−1)
times the integral in u from 22 to infinity of

    2 exp(−u/2)/u + 1/(12 G₀(w))
         + 2(0.303(w+9)/(u G₀(w)))²,    w=u/2−log u.

This uses log B>22. The first term contributes less than
0.00007. Beyond 1000 use w≥0.49u and w+9≤u, giving less
than 0.0065 for the other two terms. Their integral through
1000 is below 0.310 by decreasing left-endpoint summation.
The following check has slack above 0.0002 in the integral.
The upper bound 3 on 3A−log v at v=1 is exact.

```python
from math import log
a=0
for i in range(1,100):
    if i%2 and i%3: a+=1/i
    assert 3*a-log(i+1)>1.38 and 3*a-log(i)<=3
total=0
for i in range(2200,100000):
    u=i/100
    w=u/2-log(u)
    g=(w*w+5.52*w+3.8)/18
    total+=(1/(12*g)+2*(0.303*(w+9)/(u*g))**2)/100
assert total<0.310
```

The tail is therefore below 0.317. For 3∤a the resulting
log abundance is below

    0.0041+0.0005+0.288+0.062+0.0021+0.0112+0.317 < log 2.

For 3|a replace 0.288 by zero and 0.0112 by 0.122, improving
the bound. Either contradicts unitary perfection.
