# Many shifted primes at a common order divisor

All logarithms are binary. We count each prime once, so the results
apply to binary payments even when a prime has several suppliers.
No set of allowed supplier bases is fixed. The first estimate uses
[Varjú's Theorem 4, p. 376](https://publications.hse.ru/pubs/share/direct/809451625.pdf#page=376)
as in [AstraOrders](AstraOrders.md). The larger range uses an
elementary product argument. The order spacing used in
[SharedExponent](SharedExponent.md) is one ingredient.

Write q+1=b 2^t, b odd, t≥1, m_q=(q+1)/2. An odd common divisor
d>1 of the half-orders ord_q(p)/2 gives

    m_q ≡ 1 mod d.                                               (1)

Here p can be different at every q and need not be a binary seed.
For q dividing p^e+1 the half-order divides e with odd quotient.

## Rigidity for children of polynomial size

Fix C≥1 and a finite set S of primes containing 2. For all
sufficiently large d, all primes q satisfying (1) with

    m_q ≤ d^C,       (m_q outside S) ≤ d^η,    η=1/(1000 C²)

have m_q equal to positive integral powers of a single integer
G≥d+1. The outside part counts multiplicities. In particular
there are at most floor(C) such primes across **all** suppliers.
Any two have the same prime support in their shifted halves.

Indeed take two such integers m_i=a_i s_i with s_i supported on S
and a_i coprime to S. In Varjú's theorem with the indicated finite
places and infinity use the differences a_i s_i−1. The height
parameter H=max s_i satisfies d^(1−η)≤H≤d^C, and the gcd is at
least d≥H^(1/C). With ε=1/C one can use α=7/(512 C²), so
a_i≤d^η<H^α. Thus the theorem forces multiplicative dependence.
All the prime valuation vectors therefore lie on the same rational
ray. Its primitive integer generator corresponds to an integer
g>1 and all m_q are powers of g. Since g is coprime to d, each
exponent is a multiple of ord_d(g), and G=g^ord_d(g) works.
A singleton can use G=m_q.

For instance if ω(e)≤r and e is odd, this yields a **bounded**
number of distinct children q with m_q≤e^C, half-order at least
e^δ, and outside part at most e^κ, for fixed 0<δ≤1 and
κ=δ³/(1000 C² r³). Indeed such a half-order contains a prime
power ≥e^(δ/r). For each prime dividing e use its smallest power
d≥e^(δ/r), omitting it if d does not divide e. Apply the result
with Cr/δ and sum over at most r choices. The bound is Cr²/δ.
It holds for the union over arbitrarily many bases of exponent e.

## Counting much larger children

For odd d>1 put D=ord_d(2). For B,T≥1 let N count distinct q
satisfying (1), b≤B and t≤T. Put U=min(T,D). For each fixed
positive integer k and any ε>0,

    N ≪_{k,ε} (1+T/D) B^ε [U(1+B^k/d)]^(1/k).                  (2)

This holds also for odd integers q>1. A direct count can replace
the factor following (1+T/D) by B. The total binary weight is
at most TN, including when one uses ν₂(q^ν_q(n)+1) instead of t.

For each distinct b select one witness t, reducing t−1 modulo D
to an integer between zero and U−1 (interpret the upper bound as
the integer part when needed). There is at most one such residue
for each b, and at most 1+T/D original values. Multiply (1) for
an ordered k-tuple of the selected b, allowing repeated choices.
The sum of the reduced indices takes at most kU values. At each
sum the product of the b lies in one residue class modulo d and
is at most B^k. For each such product the number of ordered
factorisations is ≪_{k,ε} B^(kε) by the usual divisor bound,
or by bounding the k-fold divisor function by τ(n)^k and
adjusting ε. Taking kth roots proves (2). Using the period D
before multiplication saves a further factor when T>D.

In particular for b≤√d and D≥T the total weight is
≪_ε T^(3/2) d^ε. Thus up to T=d^(2/3−δ) it is o(d) for
fixed δ>0. Counting the available b once each instead would
reach only T=o(√d). When D≥d^(1/2) one can still take
T=d^(5/8−δ), including shifts exceeding the period.

## Aggregation over all orders of moving bases

Fix k≥1, 0≤γ≤1 and β>0 satisfying

    R = β + max(0,β−γ) + min(β,γ)/k < 1.                         (3)

Let p run over any finite set of odd prime bases with odd
exponents e_p tending to infinity uniformly and ord_(e_p)(2)
≥e_p^γ. Consider all distinct odd primes q supplied by at least
one of these bases, with the following conditions for that supplier,

    q | p^e_p+1,       t≤e_p^β,       b≤e_p^(1/k).

Then for some c>0 depending only on β,γ,k,

    Σ_q t_q ≪ Σ_p e_p^(1−c) log p.                              (4)

Here the left uses t_q=ν₂(q+1). The actual unitary binary
contributions are no larger. In particular the left side is
o(a) whenever Σ_p e_p log p=O(a). The bases may be moving seed
primes, with any multiplicity in 2^a+1, or nonseeds. There is
no condition on the number of bases or children. For γ=0,k=1
this covers b≤e_p and β<1/2 without any order hypothesis.
For γ=1/2,k=2 it covers b≤√e_p and β<5/8.

To prove (4) assign each prime to one eligible supplier and write
e=e_p. For a small constant λ>0, the contribution at p from
half-orders d≤e^(1−λ) is at most

    Σ_(d|e, d≤e^(1−λ)) 2 log(p^d+1)
        ≪ e^(1−λ+o(1)) log p,

since each q divides the corresponding integer, t_q≤2 log q,
and the divisor count is subpower. For larger d we have
D=ord_d(2)≥e^(γ−λ), since reduction of the units modulo e to
those modulo d has kernel of size at most e/d. Use (2) with
T=e^β, B=e^(1/k), so 1+B^k/d≤1+e^λ. The function
max(1,T/D) min(T,D)^(1/k) is nonincreasing in D.
The resulting total weight at each d is at most

    O_(k,ε)( e^(R + λ + λ/k + ε/k) ).

Choose λ,ε sufficiently small in terms of 1−R. Summing over
the subpower number of divisors proves (4), uniformly in p.

When many bases have the same exponent e, the large-order term
in this proof need be counted just once per distinct e. In fact
the set counted in (2) depends only on d,B,T and contains the
union of all the relevant recipients. Only the small-order
cyclotomic size estimate still needs a sum over bases.

## Limits

The fixed-place theorem is used on the shifted halves, never with
the moving p in its set of places. Its threshold is ineffective.
The elementary estimate has no such issue, but it does not
control b as large as 2^o(t) in general. Nor does it remove
the order hypothesis at the higher cutoffs or deal with bounded
supplier exponents. The bounds concern distinct recipients, not
the sum of all incoming multiplicities at them.
