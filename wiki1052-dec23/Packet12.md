# A large binary factor forces individual large primes one generation later

Use binary logs. Let a=ν₂(n)→∞ in unitary perfect numbers.
Suppose q is a prime with 2^a+1=Dq, log D=o(a), and q has
fixed exponent e in n. Put h=2^ν₂(e). The following uses the
conditional height and field arguments of [Mixed9](Mixed9.md)
and [Diffuse10](Diffuse10.md). The polynomial lemma below is
independent of those inputs.

Use any of these orders m dividing 2e but not e.

* m=2h if h≥4, with no restriction on a.
* m=2h l with odd l>1 if the least odd prime divisor of a tends
  to infinity (empty minimum infinity) and either h≥2 or a is odd.

For every fixed k and every fixed δ>0, take any subset J of the
listed orders for which every prime divisor of Φ_m(q) has log
at most (φ(m)−δ)a. Then outside the k largest prime bases of n,

    Σ log p ≥ (Σ_{m∈J} φ(m) − o(1)) a.                              (1)

There is **no size cap on n** here. Thus under bounded tight
radical on scale a each listed order forces an individual prime
of log (φ(m)+o(1))a. In particular with rough odd part of a
and 4|e, every order is covered. The resulting distinct prime
rates sum to e, and the dyadic order alone forces rate h≥4.
Even without tightness, if all prime bases are ≤2^((h−δ)a)
then at least (h−o(1))a bits of radical remain after deleting
any fixed number of bases when h≥4.

## An irreducibility lemma

For any positive integer N and 0≤b<N consider

    Φ_m((2^b X^N+1)/D),             D a positive odd integer.         (2)

For the pure order m=2h, h≥4 this is irreducible over ℚ.
For the mixed orders above require gcd(b,N) to be a power of
two, and b odd if h=1 and N even. These conditions hold for
b=a mod N for every fixed N eventually in the stated cases.

Let ζ be primitive of order m and K=ℚ(ζ). A root of (2) recovers
ζ and satisfies X^N=β=(Dζ−1)/2^b over K. Use the binomial
criterion as in [PrimeWaves](PrimeWaves.md): exclude every p-th
power for primes p|N and −4 times a fourth power when 4|N.
If h≥2 then i belongs to K, so the latter would be a square.

For mixed orders write ζ=ηξ of respective orders 2h and l.
At a prime above two the odd part is unramified, ξ retains
order l, and the dyadic extension is totally ramified of degree
h by Eisenstein. Thus the integral valuation of β is −bh,
excluding all odd p|N. For h=1 and even N it is odd, excluding
squares and −4 times fourth powers. For h≥2, π=1−η is a
uniformiser. Modulo π² each integral square comes from the
unramified subring, by squaring its expansion and using h≥2.
But Dηξ−1 has unit linear coefficient −Dξ. When h≥4,
√2 belongs to K so the power of 2 does not affect squareness.
When h=2 and b odd, use 2=η(1−η)², so test Dξ−1/η=Dξ+η
instead. Its linear coefficient is again a unit. Even b needs
no adjustment.

For pure order 2h the valuation of β is 1−bh, excluding squares.
Suppose it is a p-th power for an odd prime p. Use the orthogonal
integral basis 1,ζ,…,ζ^(h−1) of ℤ[ζ]: the mean squared absolute
value over embeddings of an integer with these coordinates is
the sum of the squares of its coordinates, by summing geometric
series. Integrality of the basis also follows directly since
the power-basis discriminant is a power of two and 1−ζ is
Eisenstein locally. A real nonrational integer in K has variance
at least two since conjugation pairs opposite coefficients at
indices i,h−i and forces the middle one to vanish.

For D≥3 choose 0≤j<p with j≡−b mod p. Then γ^p=2^j(Dζ−1)
for an algebraic integer γ in K. The real integer γ conjugate(γ)
is nonrational since its p-th power involves ζ+1/ζ. Its conjugates
are confined to an interval of width at most

    2^(2j/p) ((D+1)^(2/p)−(D−1)^(2/p)) < √8.

Indeed for p=3 the maximum is at D=3,j=2, giving 2^(8/3)−4
(the exponent here is 8/3 from 2^(4/3) times 4^(2/3)).
For p≥5 the derivative bound gives at most 4·2·(2/5)·2^(−3/5).
The variance is at most the squared width divided by four by
comparison with the midpoint. This contradicts the basis bound.

For D=1 divide the conjugate under ζ↦ζ³ by the original power
and remove the p-th power ζ (raising to p permutes dyadic roots).
This would make 1+ζ+1/ζ a p-th power of an algebraic integer
in K. The root is real since K has no p-th roots of unity
other than one, and nonrational. Its mean square is at most
3^(1/p) by concavity and the basis formula for 1+ζ+1/ζ.
Again this contradicts variance at least two. This proves (2).

## Charging the radical

Pass to an ultrafilter witnessing failure, fixing J. The radical
rate is bounded by the removal argument of [Diffuse10](Diffuse10.md#removing-the-cap-in-1)
since the tail has bounded rate. Work in the initial field k(U)
of Mixed9. Each Φ_m(q) belongs to this field, and their combined
log radical divided by a tends to Σ φ(m) by marking the binary
line at zero, infinity and the roots of Φ_m((X+1)/D).
The marks are disjoint, reduced and off the axes since the
orders are even and D positive. Small coefficients and bad
fibres cost o(a) as in [ThirdStep10](ThirdStep10.md).

Any positive-rate prime in k(U) dividing such a value has the
entire rate φ(m). Indeed its integer cofactor also belongs to
k(U). Apply the Laurent support and denominator argument of
[Rotation9](Rotation9.md#why-a-single-variable-suffices) to their
product, a polynomial in 2^a with small coefficients and nonzero
constant. This gives polynomial factors in 2^floor(a/N) for
some fixed N. By (2) and rational specialisation the cofactor
must be constant over the small field. Thus for m in J no such
prime exists.

All positive-rate prime divisors for these orders are consequently
in the first detected set P₀ of Mixed9. The prime supports belong
to n by divisibility into q^e+1. Apply [the simultaneous charge](Diffuse10.md#paying-once-for-all-shifts):
each later mark has negligible overlap with the original union
since the latter is supported by old elements. If B is the
visible base rate of the union, the diffuse radical pays both
Σ φ(m)−B and at least B via the telescoping layers. This gives
(1). Under tightness, failure of even one claimed prime size
along a subsequence would contradict (1) for sufficiently large
fixed k. Different orders have bounded common divisors by their
fixed cyclotomic resultants.

This argument does not force tightness or the existence of q.
The case h=2,D=1 cannot simply be added to the pure-order lemma:
for N=3,b=2 the norm obstruction disappears and the polynomial
actually factors.

[Finite checks](check_packet12.py) cover 836 specialisations
and the exceptional factorisation. [Output](packet12.log).
[The iterated argument](Tower12.md) uses the pure-order case.
