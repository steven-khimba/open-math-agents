# A uniform bound for direct recycling and short source lists

Let n be unitary perfect, a=ν₂(n) and e_b=ν_b(n). A simple prime
p is odd with e_p=1. Use natural logs. Count a direct return if
some prime q|p+1, possibly 2, satisfies p|q^e_q+1. Uniformly,

    Σ_{simple p≥T with a direct return} 1/p ≪ log log(a+3)/log T.     (1)

Here T≥3. Thus positive mass δ on direct returns above T forces
a≥exp(T^c) eventually for c=c(δ)>0. This sharpens the threshold
in [DirectOrderCost](DirectOrderCost.md). No claim is made for
indirect returns.

More generally in each doubling band starting at T, assign each
q a list of possible prime suppliers b|n with Σ_b log b ≤ H,
H≥2. The lists may depend on the solution. Count p when
q|p+1 and p|b^e_b+1 for any such listed pair. Then

    Σ_{counted p≥T} 1/p ≪ (log H + log log(a+3))/log T.              (2)

In particular if log log(a+3)=o(log T) and simple primes above
T have reciprocal weight at least δ, then even after retaining
T^c candidate suppliers b≤exp(T^c) at each destination q in
each band, at least δ/2 weight avoids **all** listed incidences,
for small enough c=c(δ)>0. This includes q=2.

## Counting the orders

There are ≤a+1 odd bases by the binary valuation identity.
Beyond (a+3)² the contribution is O((a+1)/max(T,(a+3)²)),
which is O(1/log T). Take a band X≤p<2X with X≤(a+3)² and put

    h=log X,   A=log(a+3),   P=H+2h,   z=(10hPA)^10.

Include q itself in each list if present, at extra cost ≤2h
for relevant q. Thus H=2 will also prove (1).
Every exponent e_b has O(A) distinct odd prime factors by
[the primitive-divisor count](DirectOrderCost.md#from-the-exponent-to-the-binary-row).

The band count is O(X log z/h²). If z>X^0.01
this follows by the prime counting bound. For the other
bands first charge q>X/z by writing p=mq−1, m≤3z.
The [prime-pair sieve](WindowLoss.md#large-factors-of-a-shifted-prime)
or (3) below with D=1 gives the claimed cost on summing over m.

For remaining q put Y=X/q≥z and d=ord_p(b)/2. Then d|e_b,
2d|p−1 and p|b^d+1. For fixed q and listed b, orders below
Y^0.2 cost O(Y^0.4 log b/h) by taking logs of the product
of b^i+1 up to that cutoff. Summing costs O(P X/(h z^0.6)).
If a prime l>z divides d, then p≡1 mod l and p≡−1 mod q
with l≠q. Thus per q,b there are O(A(Y/z+1)) possibilities
by CRT. Summing gives O(P A X (1+log h)/z) by Mertens.
Both fit the band bound.

## A smooth divisor with the prime pair condition retained

It remains that d≥Y^0.2 is z-smooth. Put σ=1/log z and
use the [nonnegative multiplicative weight](Escape24.md#controlling-the-smooth-part-without-an-extra-logarithm)
supported on z-smooth integers with g(1)=1 and
g(l^i)=l^(iσ)−l^((i−1)σ) at primes l≤z. Then

    Σ_D g(D) D/φ(D)² ≪ 1.

In the Euler product terms with i≥2 have bounded
total by σ<1/4. The i=1 terms cost O(Σ_{l≤z} log l/(l log z))
by convexity, hence O(1). If d≥W≥1 multiply factors of d until
reaching W, giving a divisor ≤Wz. Summing g over its divisors
gives at least W^σ.

For q≤√X take W=X^0.1. Sum over D|p−1 up to Wz≤X^0.11
and drop q entirely. Brun–Titchmarsh including the trivial
prime-counting case D=1 bounds the count by
O(X exp(−h/(10 log z))/h), as required.

For q>√X write p=mq−1, m≤3√X. Now W=(m/3)^0.2 works,
since Y≥m/3 and m≥z. Use D≤Wz≤X^0.12 with D|mq−2. For fixed
m,D the number of such prime pairs is

    ≪ (X/h²) (m/φ(m)²) (D/φ(D)²).                               (3)

Indeed gcd(m,D)≤2 whenever soluble. The prime q lies in one
residue class modulo D/gcd(m,D) in an interval of length X/m.
The new variable has interval length N comparable to X/(mD)
and ≥X^0.37 for large X. Sieve the two linear forms as in
WindowLoss, omitting primes dividing 2mD and using two roots
at every other prime through N^(1/100). Both primes exceed
that cutoff. The squarefree Selberg truncation N^(1/8) has
mean log modulus ≤(0.02+o(1))log N, so the bound is
O(N (mD/φ(mD))²/h²+√N), giving (3).

Sum (3) with weight g(D) and divide by W^σ. The remaining
sum of m/φ(m)² times (m/3)^(−σ/5) is O(log z). Indeed
Σ_{m≤u} m/φ(m)² ≪ log(2u) by expanding (m/φ(m))² into
squarefree divisor weights with prime coefficients O(1/l).
Use partial summation. This proves the claimed band bound.

Finally log z ≪ log H + log A uniformly for X≤(a+3)².
Summing 1/h² over doubling bands proves (1) and (2).
This is a written proof using classical sieve estimates.
