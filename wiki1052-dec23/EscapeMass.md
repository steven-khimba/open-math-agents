# A two-layer growth law for escaping abundance

Let `n` be unitary perfect, let `a=v_2(n)`, and write

    n_odd = n/2^a,              e_q = v_q(n).

For an odd prime `q`, let `N_q` be the number of distinct simple odd
primes `p` for which `q | p+1`.  For `M>=2` put

    Q(M) = {q : N_q >= M},
    H(M) = sum_(q in Q(M)) 1/q,
    Theta(M) = sum_(q in Q(M)) log q.

The following gives a new quantitative consequence of the harmonic
explosion in `CommonSupply.md`.

## 1. Two disjoint layers are forced

For every `M>=2`,

    log n_odd >= 2 M Theta(M) - log 2.                         (1)

Indeed every distinct simple supplier contributes at least one copy
of `q`, so the unitary product identity gives `e_q>=N_q>=M`.  Hence
the target powers already contribute

    sum_(q in Q(M)) e_q log q >= M Theta(M)

to `log n_odd`.

On the supplier side, put

    d_p = product_(q in Q(M), q | p+1) q.

Then `d_p | p+1`, and double counting incidences gives

    sum_(p simple) log(p+1)
      >= sum_p log d_p
       = sum_(q in Q(M)) N_q log q
      >= M Theta(M).

Also

    sum_(p simple) log((p+1)/p) < log 2,

because the product of the simple abundance factors is bounded by the
whole odd abundance, which is less than two.  Thus the simple bases
contribute at least `M Theta(M)-log 2`.  They are disjoint from
`Q(M)`, since every member of `Q(M)` has exponent at least two.  Adding
the two contributions proves (1).

This estimate is insensitive to complete overlap of the supplier
sets.  That is important because no upper bound for `H(M)` in terms
of the number of simple suppliers alone can hold.  Given any finite
set `Q` and any `M`, Dirichlet's theorem supplies `M` distinct primes
`p=-1 mod product(Q)`.  Thus the same `M` abstract suppliers can hit
every member of an arbitrarily large finite set `Q`.  The rest of the
unitary-perfect identities, rather than incidence combinatorics alone,
must obstruct such a pattern.

## 2. Reciprocal mass forces a huge radical

For every finite set `Q` of primes, write

    H = sum_(q in Q) 1/q,       Theta = sum_(q in Q) log q.

As `H` tends to infinity,

    Theta >= exp(exp(H-O(1))).                                (2)

Here is a direct proof that avoids an optimisation assertion.  For
`y=max(3,Theta)`, split the reciprocal sum at `y`.  Mertens gives

    sum_(q<=y) 1/q <= log log y + O(1).

For `q>y`, monotonicity of `x log x` gives

    1/q <= log q/(y log y),

so this part is at most `Theta/(y log y)<=1/log y`.  Consequently

    H <= log log Theta + O(1),

which is equivalent to (2), after altering the absolute constant.

Combining (1) and (2) gives the unconditional capacity-size estimate

    log n_odd >= 2 M exp(exp(H(M)-O(1))) - log 2.               (3)

Equivalently, this is the sought-for harmonic upper bound, with the
necessary dependence on the size of the number retained:

    H(M) <= log log(3 + log(n_odd)/M) + O(1).                   (3a)

The constant is absolute.  A bound in terms of `M` or the simple-prime
count alone is impossible for the abstract incidence reason above,
whereas (3a) is unconditional for every unitary perfect number.

## 3. Consequence for an escaping tail

Use the notation of `CommonSupply.md`,

    A(T) = sum_(odd X_p>=T) log(1+1/X_p).

That note proves that if `A(T)>=delta>0` along a sequence with
`T -> infinity`, then for every fixed

    1 <= b < exp(delta)

one has

    H(T^b) >= log log T - O_(delta,b)(1),

where `H(T^b)` is the reciprocal sum over primes having at least
`T^b` distinct simple suppliers.  Equations (2) and (3) therefore
give a constant `c=c(delta,b)>0` such that

    log n_odd >= T^(b+c)                                      (4)

for all sufficiently large members of the sequence.  In particular,
letting `b` approach `exp(delta)` yields the scale-free growth law

    liminf [log log n_odd / log T] >= exp(delta).              (5)

More generally, for any sequence `T_j -> infinity`,

    liminf_j log log(n_odd,j)/log T_j
      >= exp(liminf_j A_j(T_j)),                              (6)

provided the right side is interpreted by first taking any smaller
positive tail level and then passing to the limit.

Equivalently, if `log n_odd = T^(beta+o(1))` for a finite `beta>=1`,
then

    limsup A(T) <= log beta.                                  (7)

Thus a positive escaping abundance is impossible in every family for
which `log n_odd=T^(1+o(1))`.  A tail of size `delta` requires the odd
part itself to have logarithm at least the `T^(exp(delta)-o(1))`
scale.

## 4. What remains

This does not by itself contradict a unitary-perfect family, because
there is currently no matching upper bound on `log n_odd` in terms of
the tail threshold or `a`.  It isolates a precise remaining target:
an upper estimate

    log log n_odd / log T < exp(delta)

on any sequence with `A(T)>=delta` would close the escaping-abundance
case.  The existing transfer and forest results may be useful for
obtaining such an upper estimate, while a sieve bound depending only
on the number of suppliers cannot do so.

## 5. A third layer without abc

In the band selected in [OrderTail](OrderTail.md#selection-of-the-band)
write P for the simple primes in [X,2X), Q for the selected
targets ≤X^κ, κ≤1/1000, and H_Q=Σ_Q e_q log q. Each q in Q
has at least X^(1−2κ) suppliers in P. The band selection
uses only the sieve and the positive abundance tail, without
the abc hypothesis used for the nearly quadratic cutoff.
Unconditionally,

    log n_odd ≥ Σ_(p in P) log p + (2−o(1)) H_Q.                (8)

In particular with M=min_(q in Q) N_q, counting suppliers
only in this band, this implies

    log n_odd ≥ (3−o(1)) M Θ(Q),    Θ(Q)=Σ_Q log q.

For the proof factor q^e+1 with e=e_q into Φ_(2d)(q)
over d|e with e/d odd. Retain the levels d≥e^(3/4)
and only the prime factors r having ord_r(q)=2d, with
their full multiplicities. This retains (1−o(1))e log q
in log weight uniformly in q. Indeed the omitted degrees
total at most τ(e)e^(3/4)=o(e). At each level
log Φ_(2d)(q)=φ(2d)log q+O(1) by Möbius inversion
and the absolutely convergent sum of |log(1−q^(−j))|.
The only possible nonprimitive prime at one level is
the largest prime divisor of 2d, occurring once. To see
this for odd r, put f=ord_r(q). The r-valuation at an
index h of q^h−1 vanishes unless f divides h, and
otherwise equals ν_r(q^f−1)+ν_r(h/f) by lifting.
Möbius inversion leaves only h=f or h=fr^j, j≥1,
with valuation one in the latter case. Since f|r−1,
r is then the largest prime divisor of h. The prime 2
can also be discarded at total cost O(log q) since
ν₂(q^e+1)≤log₂(q+1). All these deletions cost
o(e log q).

Every retained r is at least 2d+1>X^κ and is therefore
outside Q. Overlap with P costs only o(H_Q). For fixed q
and d, r≡1 mod 2d gives at most X/(2d)+1 candidates in
the band, and no such r occurs if d>X. For the remaining
q one has e≤X^(4/3), hence τ(e)=X^o(1). Summing over
at most X^κ choices of q and using d≥X^((3/4)(1−2κ)),
the number of candidates is at most X^(1/4+5κ/2+o(1)).
Every p in P can absorb just one copy, so the log weight
in this overlap is o(H_Q) as H_Q≫X^(1−2κ).

All selected contributions together divide n_odd by the
exact unitary identity. This proves (8), allowing complete
overlap between outputs from different q outside P. The
argument gives a third log-weight layer without claiming
that its primes exceed X². It does not bound the weight of
the remaining layers from above.
