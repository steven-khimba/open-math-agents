# Bounding all blocks by the heights of the paid heads

Use the maximal odd chains of [lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md)
as in [Gaps32](Gaps32.md). For unitary perfect n let a=ν₂(n).
A chain with head x and h steps ends at y=1+2^h(x−1)=p^e.
Call x paid if (x+1)/2 is composite and free otherwise.
Use binary logs and write

    u = number of paid heads,        L = Σ_paid log(x+1),
    W = Σ_{ends with e≥2} (e−1) log p,
    H = max log X over all exact prime-power blocks X, including 2^a.

**Unconditionally, bounded L implies bounded n.** More precisely,

    W ≤ 4L+22,             W ≤ (2+o(1))L,
    max_head log x ≤ (1+o(1))L,
    H ≪ (u+1)(L+1),     log n ≪ (u+1)(L+1)².                         (1)

The asymptotics are as L tends to infinity. In particular any
unbounded family with a bounded positive number u of paid heads
must have a paid head with log(x+1)≳H/(u(u+1)).
With the [base-two Artin density input](ArtinForest.md#inputs-and-provenance)
the last two bounds improve to H≪L+1 and log n≪(L+1)².

The proof cancels the valuations of p−1 along the free heads.
It works even for a path returning to a previous end. It does
not bound L from knowledge of u alone.

## An exact inequality from the two parts of the product

The abundance ratio of a chain telescopes to 2^h(x+1)/y.
With t_x=ν₂(x+1), the two parts of the unitary perfect identity
give

    a+1 = Σ_heads (h+t_x),
    ∏_ends y = (2^a+1) ∏_heads (x+1)_odd.                            (2)

Every free head other than 3 is 2p−1 for an odd prime p.
Equation (2) forces p to be the base of an end p^e. If e=1
then p would be a predecessor of the head, violating maximality.
Call a repeated end paired if this companion 2p−1 occurs. There
is exactly one such head for each paired end. Write f for their
number and δ for the indicator of the head 3.

Using log(2^a+1)<a+1, subtract the odd free payments from (2).
The head 3 pays no odd prime and has t_x=2. The other free
heads have t_x=1. The paid contributions from both parts sum
to L. Thus

    W + Σ_unpaired log p + Σ_simple (log y−h)
      < L + f + 2δ + Σ_repeated h,                                    (3)

where unpaired means repeated but without a companion, and
simple means e=1.

For every repeated end the exact lifting identity is

    h = ν₂(p−1) − ν₂(x−1) + E_p,
    E_p = 0                                      if e is odd,
    E_p = ν₂(p+1)+ν₂(e)−1                       if e is even.

Insert this into (3). An unpaired log p covers ν₂(p−1). For
a paired end use its companion x'=2p−1. If its chain ends at
a repeated block, the subtracted ν₂(x'−1) is 1+ν₂(p−1).
If its chain ends at a simple block, the term on the left is

    log y'−h' = log(x'−1+2^(−h')) ≥ 1+ν₂(p−1).

Thus every companion covers one unit of f as well as the
valuation of p−1, including a companion leading back to the
same block. No term is reused, since distinct paired ends have
distinct companions. The remaining paid heads and the head 3
each supply at least ν₂(x−1) in exactly the same way, whether
their ends are simple or repeated. We obtain

    W < L − Σ_paid ν₂(x−1) + δ + Σ_repeated E_p.                    (4)

In particular neither an initial unpaired base nor a final
simple end leaves an uncharged positive boundary term.

## Large valuations of p+1 need a paid source

Let S be the repeated ends with e even and p≡7 modulo eight.
For p in S, the order of 2 modulo p is odd by the supplementary
law for the quadratic character of 2. Hence p cannot divide
2^a+1. A free head can supply at most one copy in total, so
(2) forces a paid head to supply p. This uses just one copy
per distinct p and gives

    Σ_{p∈S} log p ≤ Σ_paid log((x+1)_odd) ≤ L.                      (5)

For even e outside S, ν₂(p+1)≤2. In S, ν₂(p+1)≤log p+1.
Consequently, putting T=Σ_repeated (1+ν₂(e)), we have

    W < L+1+Σ_{p∈S} log p+T ≤ 2L+1+T.                              (6)

For p≥17, 1+ν₂(e)≤1+e/2≤(e−1)log p/2. For each of the
five smaller odd primes the same upper bound plus two suffices
since log p>1. Thus T≤W/2+10, proving W≤4L+22.

In fact T=o(L) as L grows. For every ε>0 all but finitely
many pairs (p,e), e≥2, satisfy

    1+ν₂(e) ≤ ε(e−1) log p.

This follows from ν₂(e)≤log e and then bounding p for each
remaining fixed e. The exceptional pairs contribute O_ε(1)
because each base occurs once. Use the explicit bound on W
and let ε tend to zero. This proves W≤(2+o(1))L.

Subtracting the sum over S in (6) also bounds each individual
log p for repeated ends outside S by L+1+T. Those in S satisfy
log p≤L by (5). Every free head other than 3 is below twice
one such p. Paid heads are bounded directly, proving the
single-head estimate in (1). Moreover

    Σ_heads log x ≤ L + W + f + log 3 ≪ L+1.                       (7)

## From heads to the full height

The repeated ends have total log at most 2W. Any simple end
not dividing 2^a+1 must receive its unique payment from a paid
head by (2). All such ends together have total log at most L.
There are at most u+1 simple ends of any kind, since b=u+f+δ
and f does not exceed the number of repeated ends.

For a simple end y dividing 2^a+1, the [pigeonhole argument of
SeedPathMass](SeedPathMass.md#2-a-bound-on-each-payment)
gives the unconditional estimate

    log y ≪ √(a log x).                                             (8)

Here are the details for the coefficient x−1. If x−1 is a
power of two, then h≤2. Indeed among four consecutive exponents
two are odd, so two terms of the form 1+2^j would share the
base three. Thus log y≪log x in this case. Also log y≤a+1,
giving (8). When log x>a use the same last bound directly.

Otherwise put d=x−1 and M=⌊√(a/log x)⌋≥1. There are integers
1≤j≤M and i with |jh−ia|≤a/M by pigeonholing the multiples
of h modulo a. Write z=jh−ia. Since 2^h d≡−1 and 2^a≡−1
modulo y,

    2^max(z,0) d^j ≡ (−1)^(i+j) 2^max(−z,0) mod y.

The two integers are distinct because d has an odd prime
factor. Both absolute values have binary log O(√(a log x)),
proving (8).

Let S=Σ_ends log y. Equation (2) gives a≤S since
log(2^a+1)>a. By (7), (8) and Cauchy–Schwarz,

    a ≤ S ≪ L+1 + √(a (u+1)(L+1)).

Absorb half of a into the left to get S≪(u+1)(L+1), and
H≤S. Each chain contributes at most (h+1)log y≪(log y)²
to log n. The repeated ends and the simple ends not dividing
2^a+1 contribute O((L+1)²) together. The remaining squares
of logs sum to O(a(L+1)) by (8) and (7). This proves (1).
With the density input,
[Defect30](Defect30.md#chain-accounting-and-the-length-input)
gives h≪log x uniformly, so (7) gives S≪L+1 directly,
removing the factor u+1 from both bounds.

## Reduced prefix check

For any prefix in increasing head order the odd part of its
reduced numerator contains precisely the copies already paid
to future ends. Include earlier payments by the even singleton
here. Every end already passed has consumed its full exponent
in the denominator of the telescoped product, and total payments
to it cannot exceed that exponent. Thus if the even singleton
and all paid heads have already passed, the odd numerator is

    ∏_{future ends p^e} p^(e−ε_p),

where ε_p is one when a future free head 2p−1 exists and zero
otherwise. This formula assumes the companion targets a future
end. A future companion targeting an already passed end has no
effect on this numerator. All displayed exponents are positive
since a free companion requires e≥2. In particular every future
end base is now known, including when a companion occurs after
its target. The last observation alone does not determine the
order of the remaining heads.

## Exact controls

The following check uses integer products, including the case
of a free head leading to its own companion and prefixes on
both sides of the even singleton.

```python
from fractions import Fraction
from math import prod
from sympy import factorint, isprime

def v2(v):
    return (v & -v).bit_length()-1

for n in (6,60,90,87360,146361946186458562560000):
    f = factorint(n)
    even = 2**f[2]
    odd = {p**e:p for p,e in f.items() if p != 2}
    heads = sorted(x for x in odd if (x+1)//2 not in odd)
    paid = {x for x in heads if not isprime((x+1)//2)}
    rows = {}
    for x in heads:
        h,y = 0,x
        while 2*y-1 in odd:
            h,y = h+1,2*y-1
        p = odd[y]
        rows[x] = h,y,p
        if f[p] >= 2:
            extra = v2(p+1)+v2(f[p])-1 if f[p]%2 == 0 else 0
            assert h == v2(p-1)-v2(x-1)+extra
    assert sum(h+v2(x+1) for x,(h,y,p) in rows.items()) == f[2]+1
    assert prod(y for h,y,p in rows.values()) == (even+1)*prod(
        (x+1)>>v2(x+1) for x in heads)
    rep = {p for h,y,p in rows.values() if f[p]>=2}
    assert all(odd.get(2*p-1) is not None for p in rep if 2*p-1 in heads)
    assert all((x+1)//2 in rep for x in heads if x!=3 and x not in paid)
    Wprod = prod(p**(f[p]-1) for p in rep)
    Lprod = prod(x+1 for x in paid)
    extra = sum(v2(p+1)+v2(f[p])-1 for p in rep if f[p]%2==0)
    assert Wprod*2**sum(v2(x-1) for x in paid) < Lprod*2**(extra+(3 in heads))
    assert prod(p for p in rep if p%8==7 and f[p]%2==0) <= Lprod
    R = Fraction(1)
    ordered = sorted(heads+[even])
    count = 0
    for i,x in enumerate(ordered):
        if x == even:
            R *= Fraction(even+1,even)
        else:
            h,y,p = rows[x]
            R *= Fraction(2**h*(x+1),y)
        future = set(ordered[i+1:])
        if even not in future and not future.intersection(paid):
            expected = 1
            for z in future:
                p = rows[z][2]
                expected *= p**(f[p]-(2*p-1 in future))
            assert R.numerator >> v2(R.numerator) == expected
            count += 1
    assert R == 2
    print(n,len(paid),Wprod,Lprod,count)
```

The five outputs give n, u, 2^W, 2^L and the number of
prefixes tested after all paid heads and the even singleton.

    6 0 1 1 2
    60 0 1 1 1
    90 0 3 1 2
    87360 1 1 8 1
    146361946186458562560000 5 125 16896000 1

These finite controls check the accounting, without using any
classification of unitary perfect numbers.
