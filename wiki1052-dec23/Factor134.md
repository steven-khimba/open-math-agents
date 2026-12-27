# A larger divisor and a single candidate degree for nested cuts

This finite continuation of [Nested133](Nested133.md) needs no entropy
assumption. The divisor below always contains the previous one.
For the cases where zero was still possible, the exponent of the
marked prime and the length of the lower path give a test covering
**all positive degrees**.

## A divisor for arbitrary nested cores

Keep all notation of Nested133. Write R=V₂−U₂, so c=J R, and put

    Zₖ=Σ_{i=0}^{k−2} cⁱ (b y)^(k−2−i),     Z₁=0.

Then

    y Eₖ=d b^(k−1)(t S L G + m H B c) − y t L n c G Zₖ.        (1)

Indeed put ρ=c/(b y). The equations t r=I T+H B and m r=Q+S give

    Eₖ/(d bᵏ)=t S(1−ρ)+m H B ρ−t Q ρ(1−ρ^(k−1)).

Now 1−ρ=L G/(b y), and Q=n yᵏ/d gives (1). Thus

    D=gcd(t L, d b^(k−1) m H B c),      D/gcd(D,y) divides Eₖ.

The earlier gₖ=gcd(L,d m H B) divides D and is coprime to y.
In fact y is a power of the marked prime p inside the second core
and L contains only output to targets outside that core. This
proves the claimed containment even after division by gcd(D,y).
The new factors need not all be shared physical payments.

## The smallest second core

Suppose D in the notation of Nested133 is exactly the first core
and the interior of its path. Here we write D only for the gcd above.
Comparing the abundance ratios gives M H R=t V₂ even if there were
extra internal labels. Put P=M/m and C=(B−P S)/y. In the offset
expansion every term before the mark includes the return y, so C
is integral. It is zero at the first row and odd at every later
mark, since for a later mark precisely the first term is odd.
Equation (1) now reduces to

    P Eₖ=t L [d b^(k−1)(P S A+C J W)−P n c G Zₖ].             (2)

To see this, multiply (1) by P and replace M H c by t L J W.
Then substitute B=P S+y C and G+J W=A y.

It follows that t L/gcd(t L,P) divides Eₖ. This can be combined
with the first divisor by taking their least common multiple.
At a later mark the bracket is odd, so it cannot vanish.
At the first mark P=1, C=0, S=B, and we get the sharper identity

    Eₖ=t L [d b^(k−1) B A−n c G Zₖ].                          (3)

In this case gₖ=L since L divides H M. Degree one always gives
E₁=t L B A, since y divides Q. In particular E₁ is positive.

## When can the bracket vanish?

Only the first mark with the smallest second core needs this test,
by Nested133. For k≥2 the odd numbers c and b y agree modulo four
since L contains the binary outputs of at least two rows. Therefore

    ν₂(Zₖ)=ν₂(k−1).

For an odd number of terms the sum is odd. Doubling the number
of terms multiplies it by a sum of two congruent odd powers having
valuation one. Consequently, unless ν₂(k−1)=ν₂(A), the bracket
in (3) has valuation exactly min(ν₂(k−1),ν₂(A)). In particular
it is nonzero.

There is also a test at p. Write e=ν_p(X_p) and a=ν_p(y).
Here ν_p(Q)=e because the suffix starts with the entire marked
row and all later extra inputs have other target primes. Neither
c nor G contains p. Indeed p does not divide J, V₂ or W, and
U₂ is divisible by y. Use c=J(V₂−U₂) and G=A y−J W.
Then Zₖ is a unit at p because only its last term survives.
Matching the p-valuations in (3) thus requires

    e=k a+(k−1)ν_p(b)+ν_p(A B).                               (4)

This uses ν_p(n)−ν_p(d)=e−k a. In particular d=1 is necessary
because y is a pure p-power. The sole possible degree is

    k=(e+ν_p(b)−ν_p(A B))/(a+ν_p(b)).

It must be an integer greater than one and pass the binary test.
If the second path has h interior rows, then ν₂(A)≥h, so
a necessary condition for any zero is

    e ≥ (1+2^ν₂(A)) a ≥ (1+2^h) a.                            (5)

For example a lower path with three interior rows rules out every
zero when the return accounts for more than one ninth of the
marked exponent. The test only addresses vanishing of the
evaluation, not existence of the number.

## Replay and scope

Run `python3 check_factor134.py` with SymPy. The script reuses the
enumerator of Nested133 through an optional observer. The
[log](factor134.log) records the following for the largest supplied
unitary perfect number.

* Across 153,576 evaluations, the general divisor strictly improved
  gₖ in 40,392 cases. This counts degrees 1 through 12 separately.
* Equation (2) gave a larger divisor than gₖ in all 2,304 evaluations
  with a later mark and the smallest second core.
* All 624 pairs with equal binary valuations fail (5) for any
  possible zero. Together with the strict cases, this proves
  nonvanishing at every positive degree for every enumerated pair
  on this example, assuming the enumeration. Only degrees 1 through
  12 were evaluated directly.

The finite identities need no extrapolation from that replay.
To obtain finiteness for Erdős 1052 one would still need to force
an inequality violation or a separate global obstruction for all
sufficiently large candidates. The displayed tests alone do not
do this.
