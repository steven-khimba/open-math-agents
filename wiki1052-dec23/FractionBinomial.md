# Localising the fractional bound to the factor containing the seed

Use the proposed [all-share comparison](AstraFractionNext.md) with
the tree and small-error hypotheses of [Fraction3](Fraction3.md).
Require Z to be a prime power, but allow arbitrary a. Omit roots of
zero limiting payment. All logs are binary.

In a strict failure of Σ β_i τ_i ≤ z(1−z), all positive vertex rates
on the selected trees are rational, after taking limits. Write d for
their least common denominator, T=2^floor(a/d), s=a mod d fixed by
extraction. Then the irreducible rational factor of 1+2^s T^d
carrying the prime of Z must be **nonbinomial**. In particular failure
requires gcd(a,d) to have an odd prime factor or both 4|d and
a≡2 modulo 4. The common divisor condition concerns the actual tree
rates.

Indeed apply the weighted jets of Fraction3 and use the single factor
in the first ideal as in [Genus3](Genus3.md). The growing prime
belongs to just one factor by pairwise resultants, since any fixed
prime contributes o(a) by lifting. The normalised first jet cost
can only decrease. After algebraicity, equality of the upper weight
and mz and inversion against this factor give

    P(T,0)=c f(T)^j,

where f is that irreducible factor, normalised at zero. Each Laurent
factor of every retained tree divides P(T,0)−1 by the weighted
quotient argument, even at a fractional share. This already forces
univariate trees and rational rates by [TreeStrip](TreeStrip.md#the-root-comparison).
Here initially take 1/d to generate the rational part of the weight
group as in TreeStrip. Once all rates are rational this gives exactly
the denominator claimed.

Suppose f is a binomial. Necessarily f=1+u T^D for positive rational
u, since the original polynomial has no positive zero. Polynomial
division gives D|d, d/D odd and u^(d/D)=2^s. With γ=D/d, put
a'=γa. This is integral since u is rational, and f(T)=1+2^(a')
at the sample. The outer-circle comparison now uses D in place of d,
so the sole surviving tree has one positive exponent g dividing D.
As gcd(g,d)=1 this gives g=1. Its full rate is 1/d, and the
normalised seed rate in units of a' is v=z/γ=j/m.

If v=1 then Z/f(T) is a small positive rational by divisibility up
to a small multiplier, contradicting the positive-axis contact at −1.
Otherwise a strict violation requires

    β > d z(1−z) = D v(1−γv) ≥ D v(1−v).

The single-binomial comparison of AstraFractionNext applies with
degree D and slope v. Its only irreducibility requirement is that
of f, already known. Equivalently the base variable is unchanged
since floor(a'/D)=floor(a/d). This contradicts the displayed
inequality. Finally the binomial irreducibility argument in
[TwinStrip](TwinStrip.md#an-irreducible-binomial) requires only
coprimality with the odd part of d and absence of the indicated
split at 4. This proves the claimed restriction subject to the
cited drafts. The nonbinomial fractional case is still open.
