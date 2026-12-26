# An upper bound for active paths from simple Mersenne primes

Let n be unitary perfect, a=ν₂(n), Y=2^a+1 and R=n/8^a. Use
binary logs. Let b count active heads of [Core39](Core39.md).
Let M count simple Mersenne primes q≥31 in n dividing X_p+1
for some seed p|Y, where X_p=p^ν_p(n). These are counted once
each. No hypotheses on size, splitting or external conjectures
are needed for the following written bounds.

    λ b ≤ log R + μ M + O(1).

* For even a take λ=(4 log 3−1)/3 and μ=(1+λ)/2.
* For odd a take λ=log 3−1 and μ=1.
* For odd a one may instead take λ=(4 log 3−3)/3 and
  μ=(1+λ)/2 at a further additive cost O(√a/log a).

In particular for bounded R and even a, b≤0.781 M+O(1).
The stronger odd estimate gives b≤0.950 M+O(√a/log a).
M is O(√(a/log a)) by splitting the distinct prime Mersenne
indices at √(a log a) and using their sum ≤a+1. The advantage
of retaining M is that only Mersenne primes supplied by seeds
are counted. The upper bound still allows many active heads.

## Paying for the nonseed heads

Adapt the multiplicative weights of [SeedWeights](SeedWeights.md)
and [PairSpacing](PairSpacing.md). Write t_p=ν₂(X_p+1),
h_p=oddpart(X_p+1), S for the seed primes, T for the other
odd prime divisors, and I_p=1 if X_p is an active head and zero
otherwise. Thus b=Σ I_p. Put V=∏_S X_p/Y and H=∏_T h_p.
The binary and odd parts of unitary perfection give

    Σ t_p=a+1,   ∏ h_p=V ∏_T X_p,
    log(VH) ≤ log R + Σ_S t_p.

For the last inequality use ∏_T(1+1/X_p)≤2 and Y>2^a.
Define f completely multiplicatively on odd integers, as follows.

* At primes q≤1024 use f(q)=q.
* At simple q in T above 1024 use f(q)=1 if h_q=1,
  and f(q)=min(64,h_q²/2^λ) otherwise.
* At all other larger primes use f(q)=64.

Then 1≤f(q)≤q and for q in T of exponent e,

    2^(λ I_q) f(q)^e ≤ h_q f(h_q)

up to a bounded product of losses. For small q use q^e≤(q+1)h_q
and allow a factor 4(q+1) once per prime. At larger repeated
primes, h_q≥q^e/2 for even e and h_q≥q^e/(q+1) for odd e≥3,
both exceeding 4·64^e. For a simple large prime with h_q=1
the head cannot be active. For 1<h_q≤1024 use f(h_q)=h_q,
and above that cutoff h_q alone suffices.
Multiplication and cancellation now give

    λ Σ_T I_q + Σ_S log f(h_p) ≤ log R + Σ_S t_p + O(1).       (1)

## Checking the seed rows

Let k count prime factors with f=1 in h_p. Each is a simple
Mersenne prime above 1024, hence 1 modulo three, and Σ k≤M
by the odd identity. Write W=log f(h_p). It suffices to show

    W + μ k ≥ t_p + λ I_p.                                    (2)

Every seed has t_p≤2, because primes 7 modulo eight have odd
order for two. For even a the order is divisible by four,
so p≡1 modulo four and t_p=1. Discard p=3 and the bounded
number of rows with h_p≤64, since t_p and h_p determine X_p.

A positive factor cost in W is at least one of the following
lower bounds, according to its type.

    small prime                         log 3
    large simple with h_q=3             A=2 log 3−λ
    other large positive cost           B=2 log 5−λ

For t_p=1 use λ≤(4 log 3−1)/3 and μ≥(1+λ)/2. Two
weight-one factors suffice. With exactly one, either there
is a positive cost ≥min(log 3,A)≥(1+λ)/2, or h_p is prime
and I_p=0. In the latter case μ≥1 for all three choices.
With k=0, if only small primes occur then W>6. Otherwise a
single cost B suffices, as do A+log 3 or 2A. A lone large
prime with cost A has I_p=0, and A≥1. This proves (2).

For t_p=2 only the odd choices apply. There must be a positive
cost since otherwise X_p=4h_p−1 is divisible by three.
For k≥2 the least positive cost suffices. For k=1 a cost A
or B suffices, as does a small part ≥5. A single small factor
3 meets (2) for the weaker choice. For k=0 only small primes
again give W>6. A cost B suffices, as do 2A or A+log 3.
A lone cost A suffices for the weaker choice.

The stronger odd estimate therefore needs only two exceptional
forms, respectively

    X_p=12(2^j−1)−1,            X_p=4(3·2^j−1)−1.

In both, X_p≡3 modulo eight, so X_p has odd exponent. No extra factor
from V is needed. In the first
form p+1 divides 12(2^j−1) and p≡−1 modulo three, hence
12 divides p+1, giving p=11 or p=X_p. In the second form
p+1 divides four times a prime and is divisible by four,
giving p=3 or p=X_p. After these fixed exceptions X_p=p|Y.
The fixed-coefficient estimate of [PairSpacing](PairSpacing.md)
with (U,B)=(12,1) and (4,3) bounds the count by O(√a/log a).
Each deficit is bounded. Summing (2) in (1) proves the claims.

## If the binary exponent has large multiplicative order

For odd a>1 write D=ord_a(2). The error in the stronger odd
estimate can also be taken to be

    O(τ(a) √(a/D)).

Indeed for either exceptional prime p put d=ord_p(2)/2, dividing
a. The collision estimate of PairSpacing gives j≪√d. In the first
case d divides 6·2^j−7, so 6 is invertible modulo d. In the
second case d divides 3(2^(j+1)−1). Use m=d in the first case
and m=d/gcd(3,d) in the second. For each d the possible j lie
in one class modulo r=ord_m(2), with order one at m=1.
By reduction of units D/r≤φ(a)/φ(m)≤a/m. Hence their count
for each d is

    O(1+√d/r) ≪ 1+min(√d, a/(D√d)) ≪ √(a/D).

For the second form alone, one can group instead by r dividing
D, since r divides j+1 and d≤3ar/D. The count is then
O(√(a/D) Σ_{r|D} 1/√r), which is O(1) if the primes in a
are restricted to a fixed finite set. In this last case D≫a
by lifting, and D also has fixed prime support.
