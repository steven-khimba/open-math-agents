# A nearly quadratic lower cutoff for the second transfer

Use natural logs. Let q be any prime and e a positive integer. Put
H=e log q and write d_r=ord_r(q)/2 for odd primes r dividing q^e+1.
For every fixed 0<ε<1, put

    R(q,e) = {such r : r > e^(2−ε), d_r ≥ e^(1−ε)}.

Assuming the [rational abc inequality](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L459-L467),
uniformly as e tends to infinity,

    ∑_{r in R(q,e)} log r = (1+o(1)) H.                              (1)

Only one copy per prime is used. Even restricting to r of valuation
exactly one in q^e+1 gives (1), since every removed first copy then
costs at least one extra copy. This restriction does not imply
valuation one in n. In particular with q=2 and e=a, the part of
2^a+1 on primes ≤ a^(2−ε) has log size o(a).

## The elementary estimate

For real Y≥2 and u the odd part of e,

    ∑_{r≤Y} log r ≤ τ(u) √(Y log Y log q),                          (2)

where r runs over the same odd divisors without either cutoff.
Indeed d=d_r divides e with odd quotient, and r=1 mod 2d. The product
at fixed d divides q^d+1, so the sum of logs up to Y in that layer
is at most both 2d log q and (Y/(2d)) log Y. Take the geometric mean
and sum over at most τ(u) layers. Likewise d<D costs at most
2τ(u)D log q in total, even with no size cutoff.

The elementary divisor estimate τ(u)=e^o(1) follows by bounding
j+1 by l^(ηj) at every prime l≥2^(1/η) and using a constant
multiplier at each of the finitely many others. Thus both deletions
in (1) cost o(H) in first copies. Applying abc to q^e+1 with terms
q^e and 1 gives log rad(q^e+1) ≥ H/(1+η) − log q − O_η(1).
First send e to infinity, then η to zero. This proves (1).
The external theorem was checked at statement level only.

## Application to a positive tail in Erdős 1052

For unitary perfect n put e_q=ν_q(n). Let A(T) be the sum of
log(1+q^(−e_q)) over odd full prime powers of n at least T.
Suppose A(T)≥δ>0 along a sequence T→∞. Fix 1≤b<exp δ and 0<ρ<1.
Then there is a single band [X,2X), X≥T^b, with sets Q and R of
odd prime divisors of n satisfying

* Q lies at or below X^(ρ/10) and ∑_Q 1/q ≥ log log T − O_{δ,b,ρ}(1).
* Every q in Q has at least X^(1−ρ/5) distinct simple suppliers
  p in this band, meaning e_p=1 and q divides p+1.
* R lies above X^(2−ρ) and ∑_R 1/r ≤ X^(−1+ρ).
* For **every** q in Q, the r in R dividing q^e_q+1 once with
  ord_r(q)≥2X^(1−ρ) carry (1−o(1)) e_q log q in first copies.

Thus the same band forces a set of large harmonic weight and then
one of vanishing harmonic weight. Arbitrary overlap at the second
step is allowed. In particular

    ∑_R e_r log r ≥ (1−o(1)) ∑_Q e_q log q.                        (3)

This follows by summing the selected copies using ∏(q^e_q+1)=2n
over all bases. It holds alongside the direct size charge for Q
and the band, since the three base ranges are disjoint.

### Selection of the band

This adapts [desk note 3043273 by dndieje](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052)
and [Cumulative](Cumulative.md). Set κ=min(ρ/10,1/1000), decreasing
it further if needed for the [two-residue sieve](../uniform1052/Suppliers.md#a-uniform-sieve).
Powers of exponent ≥2 above T cost O(1/√T), by splitting bases at
√T. Mertens bounds the simple contribution in [T,T^b) by log b+o(1).
Hence among bands X=T^b 2^j, t=log(log X/log(T^b)), one contains at least

    c X / ((log X)(1+t)^2)

simple primes, for c>0 depending only on δ,b. Otherwise their total
reciprocal sum is O(c) by integral comparison with ∫₀^∞ dt/(1+t)^2.
In that band let Q consist of the odd primes up to X^κ receiving
at least X^(1−2κ) distinct simple payments there. Discard all simple
suppliers hitting any other odd prime ≤X^κ. This loses at most
X^(1−κ) suppliers even if we count multiple hits separately.
Sieve the survivors against zero at all odd primes up to X^κ
and against −1 at those outside Q. If J is the reciprocal sum
of those outside Q up to X^κ, the surviving count is at most

    O_κ(X exp(−J)/log X + √X).

Consequently J ≤ 2 log(1+t)+O_{δ,b,κ}(1), so by Mertens

    ∑_Q 1/q ≥ log log T + t − 2 log(1+t) − O_{δ,b,κ}(1).

The t-dependent term is bounded below. The unitary identity gives
e_q ≥ X^(1−2κ) for every selected q.

### The second step

Take ε=κ in (1) and form R from the union of those sets over Q,
retaining only the incidences of valuation one in the output.
Then (1−2κ)(2−κ)>2−ρ and (1−2κ)(1−κ)>1−ρ, as required.
To bound the reciprocal sum, even the trivial count of distinct
prime divisors of q^e_q+1 is O(e_q log X). Thus

    ∑_R 1/r ≪ X^κ log X · (X^(1−2κ))^(−1+κ) ≤ X^(−1+ρ)

for large X, uniformly with no upper bound on the exponents.

## What remains

The transfer does not force the large recipients to have high
exponents. Even if they are simple, many of them could supply
small primes again. [ReturnSurface](ReturnSurface.md) controls a
single large return relative to the starting height. A simple p
in this band has log(p+1)=O(log X), negligible against e_q log q,
so the surface bound alone cannot forbid the collective supply.
The result also permits abundance concentrated on fixed powers.

[Exact controls](check_order_tail.py) check the order partition,
progression counts, divisibility and reciprocal counting on 401 rows
([output](order_tail.log)). They do not test the asymptotic threshold
or prove the sieve or abc input. Run python3 check_order_tail.py.

## An unconditional saving for the binary seed

There is a use of (2) that needs no abc or sieve. In binary logs,
let s count distinct primes dividing 2^a+1. For fixed ε>0 the number
up through a^(2−ε) is O(a^(1−ε/2+o(1))) by (2). Every other prime
costs at least (2−ε) log₂ a bits. Letting ε decrease after taking
the limit gives

    s ≤ (1/2+o(1)) a/log₂ a.

No multiplicity estimate is needed. A prime 7 mod 8 cannot divide
2^a+1 by the quadratic supplement for 2, so each seed prime q
contributes at most two factors of 2 in q^e_q+1 (one for even e_q,
and ν₂(q+1) otherwise). If 4 divides a, the order of 2 at every
seed prime is divisible by 8, hence each contributes just one.

In a unitary perfect n with ν₂(n)=a the nonseed odd rows must then
supply at least a+1−2s binary copies, or a+1−s if 4 divides a.
Their successor product is at most twice their full power product
by abundance. The seed powers have product at least 2^a+1. Thus

    log₂ n ≥ 3a − (c+o(1)) a/log₂ a,
    c=1/2 if 4 divides a, c=1 otherwise.

This also gives the same explicit loss in place of the O term
in [ReturnSurface (5)](ReturnSurface.md#a-size-consequence-without-a-height-hypothesis) under its hypotheses.

[OrderPowers](OrderPowers.md) gives the unconditional version counting
whole prime powers, including a third-step estimate for even exponents.
