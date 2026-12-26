> **Withdrawn pending correction.** The extra payment from five can land on one of the selected leaves. In that case its odd output may already have been counted. Do not rely on the 47.48 estimate below. Use [FourCost54](FourCost54.md) for the calculation without this credit.

# The cost of the small recipients on the two signs

Use [Gims53](Gims53.md) with a=ν₂(n) twice odd, s=ω(2^a+1)
and R=n/8^a. For all sufficiently large a,

    s + log R ≥ log(VH) > 47.48.                                    (1)

In particular **at least 48 distinct seeds** are required if n≤8^a.
All logs are binary. The same [published GIMPS table](https://www.mersenne.org/primes/)
through index 20,996,011 is used via the finite calculation in
Gims53. We take that table as an external input. The further
calculation below only involves small prime powers and integers.

Write h(x)=oddpart(x+1), in particular h(1)=1. A seed is an odd
prime dividing Y=2^a+1. As before X_p is the full block of p in n,
V is the product of seed blocks divided by Y and H is the product
of h(X_p) over odd nonseeds. Put W=log(VH). We use W≤s+log R
from Gims53.

## Keeping the same two capacities

Suppose W≤47.48 on a sequence with a tending to infinity. Take
the two limiting groups of [Gims53](Gims53.md#both-signs-have-infinitely-many-fixed-ordinary-leaves).
The argument giving infinitely many fixed ordinary leaves on each
side requires only bounded VH. A leaf is a simple nonseed prime
q paid by a root, and is exceptional when D_q=h(q)>1.

We first show that at least eleven exceptional leaves are fixed
across the two groups. Suppose there are at most ten. In the proof
of the [prefix capacities](Gims53.md#prefix-capacities-for-both-signs)
we can use

    U ≤ V H^(7/4),       J≤V

on each side. Indeed X≤h(X)^(7/4) for a repeated nonseed X=p^d.
At even d use X≥9 and h(X)≥X/2. At odd d≥3 use
p+1≤p^(9/7)≤X^(3/7) and h(X)≥X/(p+1). The repeated and simple
nonseed charges are disjoint as in (3) there.

Among c included roots at a prefix with l leaves, at most l
have a leaf. The others have distinct odd u_p=(X_p+1)/2≥3,
so at most one costs less than log 5. Thus c≤l+1+log U/log 5.
For the next leaf of size z=log(q+1), the spacing estimate there
gives

    z+1 ≤ Σ_prefix (z_q+1) + (1+1/log 5)log U + log J + 3 + log 24
        ≤ Σ_prefix (z_q+1) + 128.

Indeed the two coefficient terms together are at most 2.51 W,
by bounding the coefficients of log V and log H separately.
The same initial capacity 128 on each sign is therefore valid.
The exact two-capacity computation of Gims53 contradicts ten
or fewer exceptional leaves.

## Charging eleven payments

Choose eleven fixed exceptional leaves and work in a sufficiently
late solution. From each D_q choose one prime divisor. Let k,b,l,c
count the choices of 3,5,7 and primes ≥11, respectively. Their
sum is eleven. Neither three nor seven is a seed, and five is
a seed. Put

    e=ν₃(n),     f=ν₇(n),     B=h(3^e) h(7^f),     t_p=ν_p(B).

The blocks of three and seven when present are separate from
the chosen leaves since simple three and seven have D_q=1.
Hence e≥k+t_3 and f≥l+t_7. Put m=b+t_5, so ν₅(n)≥m+1.
Define

    P = B · 3^k 7^l 5^(b+m) 31^c ∏_{p≥11 prime, p|B} h(p^t_p).

The factors 3^k 7^l 5^b are charged to the chosen D_q and 5^m
to V. For a prime p≥11 let d be the number of its chosen copies.
It receives at least d+t_p copies from odd blocks. If positive,
this precludes its being a chosen leaf, since a leaf is simple
and receives its unique copy from a seed, whereas these payments
are from nonseeds. Including p^d already present in the chosen
D_q, its contribution is at least

    31^d h(p^t_p).                                                   (2)

For a seed this follows from V, since h(p^t)≤p^t for t≥0.
For a nonseed, h(p^i) increases with i≥0. Indeed consecutive
steps from an odd to an even exponent increase it, and from
an even exponent to the next odd one use
2(p^(i+1)+1)≥(p+1)(p^i+1). Each additional copy after t_p
therefore suffices at p≥31. For 11≤p<31 the first step from
zero satisfies p h(p)≥31 by direct inspection. For i≥1 use
2^ν₂(p+1)≤8 to get

    p h(p^(i+1))/h(p^i) ≥ p²/(4(1+1/p)).

This exceeds 31 for p≥13, and at p=11 replace 8 by 4.
This proves (2), and gives VH≥P.

## Extra payments from five and from three's recipients

If e=k+t_3 then the block of five cannot pay another three.
Consequently ν₅(n) is even. Put

    A=(5^max(2,m+1)+1)/2    if e=k+t_3,       A=1 otherwise.

In the first case h(X_5)≥A. Every odd prime p dividing X_5+1
is 1 modulo four since −1 is a square there. It is not five,
so p≥13. At a seed each new copy contributes p to V. At a
nonseed with i copies already charged, h(p^(i+1))/h(p^i) is
at least p/2≥p^(2/3), also at i=0. Thus the new copies give
a further factor at least A^(2/3). The equality case here
requires no bound on ν₅(Y).

For f≤1 we add a multiplier M in the three cases below, using
M=1 elsewhere.

| e | p from B | h(p) | M |
|---|---:|---:|---:|
| 7 | 547 | 137 | 2 |
| 9 | 19 | 5 | 5 |
| 11 | 67 | 17 | 2 |

In each case t_p=1, p is 3 modulo four and is a nonseed.
If repeated it already gives the indicated extra factor in
(2). Explicitly h(p²)/h(p)≥M if d=0, and
p h(p²)/(31 h(p))≥M when d≥1, with subsequent copies handled
as before. Five's extra payments in the preceding paragraph
cannot go to this p when that paragraph applies.

If simple, p pays the displayed h(p), which is prime. At five
this contributes an extra factor five to V, beyond m copies.
At 137 and 17 the extra copy gives at least two by the same
1 modulo four calculation, even in addition to the copies
already charged from five. None of these sources is among
the eleven leaves. We have proved

    (VH)³ ≥ (M P)³ A².                                              (3)

## Exact comparison

The assumed W≤47.48 gives B<2^48. Since h(3^e)≥3^e/4
and h(7^f)≥7^f/8, it suffices to check 0≤e≤32 and 0≤f≤18.
The code uses integer arithmetic for the entire comparison.
The largest integer submitted to factorisation is below 2^48.

```python
from math import prod
from sympy import factorint

def h(x):
    return (x+1)//((x+1) & -(x+1))

best = None
for e in range(33):
    for f in range(19):
        B = h(3**e)*h(7**f)
        if B >= 2**48:
            continue
        t = {int(p): int(i) for p,i in factorint(B).items()}
        extra = prod(h(p**i) for p,i in t.items() if p>=11)
        M = {7: 2, 9: 5, 11: 2}.get(e,1) if f<=1 else 1
        for k in range(min(11,e-t.get(3,0))+1):
            for l in range(min(11-k,f-t.get(7,0))+1):
                for b in range(12-k-l):
                    c = 11-k-l-b
                    m = b+t.get(5,0)
                    P = B*3**k*7**l*5**(b+m)*31**c*extra
                    A = (5**max(2,m+1)+1)//2 if e==k+t.get(3,0) else 1
                    item = ((M*P)**3*A**2,e,f,k,l,b,c)
                    best = item if best is None else min(best,item)
assert best[1:] == (9,1,9,0,1,1)
assert best[0]**25 > 2**3561
```

Since 3561=75·47.48 this contradicts (3) and the upper bound
on W. The result is a necessary cost for the twice-odd case.
It gives no upper bound on the number of seeds.
