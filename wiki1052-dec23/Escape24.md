# Nearly full branching from a product of simultaneous destinations

Use natural logs and the graph of [Escape23](Escape23.md).
A selected simple prime p has a binary or repeated source b(p)
obtained by tracing unique suppliers backwards through simple
vertices. There is one arrow b(p)→q per distinct binary or
repeated prime q dividing p+1, counting equal arrows only once
across the entire selection. Write I(q) and O(b) for the numbers
of distinct incoming and outgoing neighbours.

Fix 0<ε<1 and put

    J(p)=log log log p,      K(p)=ceil((1+ε) J(p)/log J(p)).

**Uniform estimate.** Outside a set of selected simple p≥T of
reciprocal sum O_ε((log log T)^(−ε/4)), **every** q dividing
p+1 is binary or repeated and

    q I(q) O(b(p))^K(p) ≥ p^(1−2/J(p)).                           (1)

The selection can be arbitrary. The number of simple paths per
arrow and their lengths are unrestricted. Since 2 is always
a destination, this includes

    2 · (number of distinct sources) · O(b(p))^K(p)
         ≥ p^(1−2/J(p)).                                         (2)

Thus if at most T^(1−δ) different sources are used, δ>0 fixed,
then outside the exception each source at a surviving p has
at least p^((δ−o(1))/K(p)) distinct destinations. Conversely
if the outdegrees are p^o(1/K(p)), even a single surviving row
requires p^(1−o(1)) different sources, and at least
p^(1−o(1))/q sources paying **each** q dividing p+1.
For (2) one can select only the rows of an individual band or
only rows attached to a chosen collection of cycles, still using
all their destination factors. These statements concern the
graph of the chosen family, with its own exception.

One can delete any prescribed set of up to
exp(log T/(3 J(T)²)) odd destinations before counting either
degree. Then (1) holds at each remaining q, and (2) still
holds. In particular a common pool of this many destinations
cannot explain the required branching.

## A product version of the counting argument

In a band X≤p<2X put H=log X. For **any** nonnegative kernel
P(q,R) from primes to positive integers with row sums at most
one, outside O(X/H³) integers p one has

    P(q,R) < H^6/R     whenever R | p+1 and q | (p+1)/R.           (3)

Indeed fix d=(p+1)/R and a prime q|d. As R≤3X/d, the bad
values of R number at most 3X/(d H^6). Each determines p.
Sum over d≤3X and its O(H) possible prime factors.

For an integer k≥1 choose a predecessor b uniformly at q and
then k outgoing neighbours independently and uniformly at b.
Take R to be their product. Empty rows can be set to zero.
If k distinct factors of p+1 are other destinations of b(p),
and removing them leaves q, this kernel has

    P(q,R) ≥ k!/(I(q) O(b(p))^k).

This is true even if many other predecessors also reach all
these destinations. Apply (3) for every k≤H, losing at most
O(X/H²) integers. It follows simultaneously that

    I(q) O(b(p))^k ≥ k! R/H^6.                                    (4)

The case k=0 with R=1 is automatic. We next obtain a product R
nearly as large as p/q using very few factors.

## Controlling the smooth part without an extra logarithm

Here put L=log H, J=log L and y=exp(H/J²). Let V be the
part of p+1 supported on primes at most y, with multiplicities.
Apart from O(X/(H L³)) primes p in the band,

    V < X^(1/J).                                                  (5)

To check this, put σ=log J/log y and use a nonnegative
multiplicative function g supported on y-smooth integers with

    g(l^a)=l^(aσ)−l^((a−1)σ)       (l≤y prime, a≥1).

If V≥X^(1/J), multiply its factors one at a time until reaching
X^(1/J). The resulting divisor D≤y X^(1/J) is below √X.
Hence the truncated sum of g(d) over d|p+1, d≤√X is at least
Σ_(d|D) g(d)=D^σ≥exp(J log J). Brun–Titchmarsh for p≡−1
modulo d, including the elementary prime bound for d=1, gives
the upper bound for the sum of these truncated sums over p

    ≪ (X/H) ∏_(l≤y prime) (1+Σ_(a≥1) g(l^a)/φ(l^a))
    ≤ (X/H) exp(O(J)).

Indeed σ<1/4 eventually, so a≥2 costs O(1) in the logarithm.
For a=1 convexity gives l^σ−1≤(J−1) log l/log y, and
Σ_(l≤y) log l/(l−1) ≪ log y by Mertens. This proves (5).
Using increments g rather than d^σ avoids a factor of order
log y in the mean.

## Counting the remaining factors

Discard p with a repeated prime above y at cost O(X/y) by
summing multiples of squares. Put

    k₀=ceil((1+ε)J/log J),      t=floor((1−ε/4)k₀).

If p+1 has at least k₀ distinct primes above y, the product d
of the smallest t of them is at most (3X)^(t/k₀)≤X^(1−ε/5)
for large X, by comparing geometric means. Use
Brun–Titchmarsh at this d and sum over squarefree products
of t primes. This costs at most

    O_ε(X/H) · (Σ_(y<l≤3X prime) 1/(l−1))^t / t!
     ≤ O_ε(X/H) · exp(−(1−ε/4)(1+ε)J + o_ε(J))
     ≪_ε X/(H L^(1+ε/4)).

Indeed the prime sum is 2 log J+O(1) by Mertens, while
log(t!)=t log t+O(t). The slack uses
(1−ε/4)(1+ε)≥1+ε/2. Thus fewer than K(p) such factors
remain, since J/log J is eventually increasing.

All recipients can be required to be binary or repeated by the
[simple-successor exclusion](IndirectOrderCost.md#discarding-very-large-factors-and-simple-successors),
at additional cost O(X/(H L²)) per band. If the optional list
of odd destinations is used, it has at most y^(1/3) elements
by monotonicity of log X/J². Discarding p with a listed prime
above y dividing p+1 costs O(X y^(−2/3)).

## Conclusion

For any remaining q dividing p+1 and retained as a destination,
multiply all factors above y other than q to form R. These
are distinct destinations and q still divides (p+1)/R. By (5)

    R ≥ (p+1)/(qV) > p/(q X^(1/J)).

Insert this in (4), increase the exponent to K(p) and absorb
H^6 X^(1/J) into p^(2/J(p)). Summing the band losses over
X=T·2^i for i≥0 gives the announced tail, since the largest term
integrates as ∫ dH/(H (log H)^(1+ε/4)). This proves (1).

The argument leaves configurations with nearly one distinct source
per selected row or very large outgoing neighbourhoods. It does
not establish finiteness.
