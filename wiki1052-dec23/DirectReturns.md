# Direct returns and the need for Mersenne primes

Let n be unitary perfect and X_p=p^e_p the full power of p in n.
All logs are binary. A prime is split if at least two rows X_p+1
supply it, including the row at two.

**Direct returns.** For distinct odd primes x,q, if q divides
X_x+1 and x divides X_q+1, an odd e_x forces

    ν₂(X_q+1)=1.                                                (1)

In particular two rows both paying at least two binary copies
cannot supply one another. When e_x is odd, every returning q
has oddpart(X_q+1)=(X_q+1)/2, even if e_q is arbitrarily large.

## Reciprocity

If ν₂(X_q+1)>1 then q≡3 modulo four and e_q is odd.
In this case x is a quadratic nonresidue modulo q because
x^e_x≡−1, e_x is odd and −1 is a nonsquare. Hence

    (x/q)=−1,      (q/x)=(−1/x).

Quadratic reciprocity gives (x/q)=(−1/x)(q/x)=1, a contradiction.
This proves (1). When x≡3 modulo four, a returning q must
also have odd exponent since −1 is a nonsquare modulo x.
Thus q≡1 modulo four in this case.

## A bound for the total incoming weight on direct returns

For every odd x with odd exponent and every q|X_x+1 odd let
f_{xq}=ν_q(X_x+1). Put

    B_x = Σ_{q|X_x+1, q odd} (f_{xq}/e_q) log oddpart(X_q+1).

These charges use the full recipient power, and apply to seeds
as well. The incoming multiplicities add to at most e_q, so

    Σ_x B_x ≤ Σ_{q odd} log oddpart(X_q+1)
            = log(n/(2^a(2^a+1))),     a=ν₂(n).

For nonseed sources the sum is at most log(ZW) by the
[accounting in SharedExponent](SharedExponent.md), since the
charge per copy outside R is at most log q. By (1),

    Σ_{q returning to x} f_{xq}(log q−1) ≤ B_x.                  (2)

For any D≥2 the direct returns with ord_q(x)≥2D therefore
account for at most B_x/(1−1/log(2D+1)) bits of the outgoing
weight. This follows from q≥2D+1. In particular as e_x grows,
the [order cutoff](OrderPowers.md) shows that the total weight
on direct returns is at most

    (1+o(1)) B_x + o(e_x log x).

Here the omitted small-order copies cost o(e_x log x) uniformly,
by taking D=√e_x and using the elementary divisor bound and
lifting in OrderPowers. This conclusion needs no abc input.

## When x is the only split prime

Let d be an odd prime power dividing e_x and put L=log d.
Use the primitive factor A_x of [SharedExponent](SharedExponent.md)
and let E be the contribution to B_x from its copies alone.
Suppose E≤C L and log x≤C L^δ, with C>0 and δ≥0 fixed.
Then **all but O_C(1+E^(2/3)) prime copies of A_x are
distinct simple Mersenne primes in n**. This applies to every
copy, including the largest ones, and permits x to divide 2^a+1.

Indeed q≥2d+1 for each prime of A_x. Repeated recipients in n
cost at least (log q)/2 per copy by the inequality
oddpart(q^f+1)≥q^(f/2) for f≥2. Direct returns cost at least
log q−1 by (1). These exclusions cost O_C(1) copies in total.
For each remaining simple q put u=oddpart(q+1). The log cost
is log u. At most E/Y copies have log u>Y, where
Y=(1+E)^(1/3).

If 1<u≤2^Y, every odd child of q is unsplit, since x is
the only split prime and q does not return to x. Follow any
unsplit child and continue until no unsplit child remains.
The full powers decrease and the first child has full power
at most u. Thus the terminal successor is 2^t x^h≤2u for
some t≥1,h≥0. These integers are distinct across the choices,
since the roots are larger than 2^(Y+1) for large d and the
unsplit paths cannot meet. Counting the two exponents gives
at most (Y+2)^2 choices. Adding the exclusions proves the claim.

The [prefix estimate](PrimePowerSieve.md#bounding-the-first-factors)
requires at least (1/(1+δ)−o(1)) L/log L prime copies in A_x
by reaching the final height d log x. The initial height is
O(L+log x+E), the growth factor is 1+O(L log x), and at most
one event is a correction. Consequently at least

    (1/(1+δ)−o(1)) L/log L

distinct simple Mersenne primes occur in this one factor. Each
index t satisfies t≡1 modulo ord_d(2). Moreover the first
Mersenne prime occurs by position O_C(1+E^(2/3)), giving

    log ord_d(2) ≪_{C,δ} (1+E^(2/3)) log L.

For a set of distinct prime powers d|e_x with minimum d₀
and total charge E₀, the same count gives at most

    2E₀/log d₀ + O((1+E₀)^(2/3))

exceptions in the entire union if log d₀>(1+E₀)^(1/3).
Indeed q≥2d₀+1 and the primitive prime sets are disjoint by
their orders. This allows many large indices to force separate
Mersenne primes without a bound on the exponent of the split
prime itself.

The argument leaves possible large charges and small orders.
Finite checks covered 410 direct returns with odd source
exponent and all five known examples, including the pair
3,5 in 90. The written proof awaits independent review.

## The exact dyadic restriction on a mutual pair

For any two odd primes with q dividing p^e+1 and p dividing q^f+1,
put A=ν₂(p−1), B=ν₂(q−1), α=ν₂(e), β=ν₂(f).
Then α<B and β<A by multiplicative orders. The case A=B=1
is impossible. In all other cases either

    α=B−1 and β=A−1,     or     α≤B−2 and β≤A−2.

Indeed ord_q(p) has dyadic valuation α+1. Therefore p is a
nonsquare modulo q precisely when α=B−1, by Euler's criterion.
Interchanging the primes gives the other condition. If A=B=1
both symbols would be negative, contradicting quadratic reciprocity.
Otherwise the two symbols agree, as claimed. This extends the
odd-exponent test above to every direct pair.

When e=f=2 the stronger [Fibonacci descent](FibonacciCycles.md)
determines the possible pairs and their remaining outputs exactly.
