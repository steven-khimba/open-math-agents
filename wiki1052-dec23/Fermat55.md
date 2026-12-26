# A uniform 60-bit bound including powers of two

Let n be unitary perfect, a=ν₂(n)≥16, v=ν₂(a), m=a/2^v,
Y=2^a+1 and s=ω(Y). Use [Odd55](Odd55.md) notation.

**Computer-assisted claim.** If m=1 or every prime divisor
of m exceeds 2^38, then log₂(VH)>60. Hence

    n > 2^(60−s) 8^a   for even a,
    n > 2^(60−2s) 8^a  for odd a.

In particular n≤8^a requires ≥61 seeds for even a or ≥31 for
odd a in this range. The result holds also for arbitrary m
when v≥38 by [Effective55](Effective55.md). No GIMPS input is used.

For powers of two a=2^v with 4≤v≤9 this excludes n≤8^a
outright. Every prime dividing 2^a+1 then exceeds 2^(v+2),
so s<(2^v+1)/(v+2)<61.

## Which small primes need reserving?

Every prime p dividing Y has order 2^(v+1)d for two, d|m.
If d>1 then p>2^39. At d=1 the prime divides 2^(2^v)+1.
The cases v=0 and v≥38 are covered by Effective55. For
v=1,…,4 the latter number is prime, checked by the recursive
certificate routine of [costcalc54](costcalc54.py).
For 5≤v<38 enumerate the primes below 2^39 dividing this
number. They must be 1 modulo 2^(v+2). Indeed p is 1 modulo
eight so two is a square and its order divides (p−1)/2.

[The enumeration](small55.cpp) tests every integer in this
progression below 2^39 except multiples of primes ≤19.
Repeated squaring starts at 2 and uses unsigned 128-bit
products of two numbers below 2^39. The [raw list](small55.log)
contains two composites, 4294967297 and 311453532161.
After prime certification every listed prime is below 2^38
and occurs to exponent one in 2^(2^v)+1 by reduction modulo
its square. No such prime divides m, so lifting gives exactly
one copy in Y. Call these primes and the corresponding primes
for v=1,…,4 the reserved seeds. For empty lists use the
no-reservation tree of Effective55.

## Finite coverage

Assume VH≤2^60. For every reserved seed p enumerate its full
block p^e, charging p^(e−1) to V, starting with one incoming
copy from Y. Include the abundance factor of that block. Record
all its odd payments at bases below 2^39. Ignoring any larger
payments is a relaxation. Accumulate copies across all reserved
blocks, reject overpayments, and require the cost of the other
forced bases at their minimum exponents to fit in the budget.
These are nonseeds. Continue with exactly the [Odd55](Odd55.md)
tree with initial lower bound three, skipping assigned bases.

No nonseed can pay a seed above 2^39 as that would cost its
prime both in H and V. Thus every subsequent forced prime
is accounted for. A free step has upper limit at most
4,605,831,860 by the replays. The [finite argument](Effective55.md)
applies unchanged since 110·(4,605,831,860+1)<2^39.
The only cases with a<40 are a=16 and a=32. Their Y are
65537 and 641·6700417 respectively, entirely reserved.
Only the binary loss remains, bounded by 2^(−a), smaller
than 1/(u+1) for the respective maximum free limits 241 and 93.
Therefore the finite searches cannot omit a valid next step
even if no nonseed remains.

## Replay

From this directory with a C++17 compiler supporting 128-bit
integers, Python 3 and SymPy, run

    c++ -O3 -std=c++17 small55.cpp -o /tmp/ep1052-small55
    /tmp/ep1052-small55 > small55.log
    python3 odd55.py
    python3 fermat55.py

The [base trees](replay55.log) and [reserved trees](group55.log)
visited 972,986 states together, excluding the initial seed
enumeration. The count is a replay diagnostic. The proof of
coverage above and the underlying tree argument remain subject
to independent review.

## Including every prime odd part once a≥2^38

The same result holds if m itself is an odd prime with a≥2^38.
Indeed order index d>1 then means d=m and the prime exceeds
2a≥2^39. The only possible change at d=1 is when m equals
one of the reserved primes. Then lifting gives exactly two
copies from Y at that prime. This cannot occur for v≤4 by
the size condition or v≥38 by the order bound. For 5≤v<38
the [additional replay](lift55.py) covers all seven possibilities
from the table. Reserve two copies, start at exponent two and
charge p^(e−2) for the corresponding block. Other rules are
unchanged. The [seven trees](lift55.log) add 592,508 visited
states and their largest free bound is 3,684,665,608, still
within the earlier margin. The total is 1,565,494 visited states.

In particular for a=2m and m an odd prime ≥2^37 we now have
s+log₂ R>60 without a Mersenne table. For m odd composite
with m≥42,000,001² the separate [four-group bound](EffectiveFour55.md)
gives s+log₂ R>175 using the GIMPS table. Together this gives
s+log₂ R>60 for every twice-odd a≥2·42,000,001².
