# Large prime powers and the next odd payment

The [earlier order estimate](OrderTail.md) used rational abc to
obtain large **primes** with multiplicity one. We can retain the
nearly quadratic cutoff unconditionally for **prime powers**. Their
prime bases still have very small total reciprocal weight. An
additional cut calculation controls returns through the same primes.

## A uniform estimate for one row

Write H=e log q for q prime, e a positive integer, using natural logs.
For each odd r dividing q^e+1 set

    d_r = ord_r(q)/2,    M_r = r^ν_r(q^d_r+1).

Here the exponent on q is d_r. For fixed 0<ε<1, retain the r with

    d_r ≥ e^(1−ε),       M_r > e^(2−ε).

As e grows, uniformly in q,

    ∑ retained log M_r ≥ H(1−O_ε(e^(−ε/3))).                       (1)

Moreover, for q≤e the retained bases satisfy

    ∑ retained 1/r ≤ e^(−1+ε+o(1)).                                (2)

To prove this, d=d_r divides e with odd quotient and r≡1 modulo
2d. The lifting-the-exponent identity gives

    ν_r(q^e+1) = ν_r(q^d+1) + ν_r(e/d).

The product of all removed extra powers divides e, so these copies
cost at most log e in total. The factor at 2 costs at most log(q+1)
by parity and odd-power factorisation. For each d the product of its
M_r divides q^d+1, giving log size at most 2d log q. In particular
the loss for small d is at most 2τ(e)e^(1−ε) log q.

For a fixed d the terms with M_r≤Y have total log size at most

    min(2d log q, Y log Y/(2d)) ≤ √(Y log Y log q).

This uses r≤Y and the spacing 2d between possible bases. Take
Y=e^(2−ε) and use τ(e)=e^o(1) to obtain (1). For (2) list the
distinct bases at a fixed d in increasing order. The ith is at
least 1+2di. There are O(e log q) of them, so the reciprocal sum
is O((1+log(e log q))/d). Sum over the at most τ(e) eligible d.
This last argument still works if the M_r cutoff is dropped.

## Consequence for unitary perfect numbers

Let a=ν₂(n), e_v=ν_v(n), H_v=e_v log v, X_v=v^e_v. Consider
a band of simple primes p in [X,2X) with e_p=1. Fix 0<ρ<1 and
κ=min(ρ/10,1/1000). Take any nonempty set Q of odd prime divisors
q≤X^κ with e_q≥X^(1−2κ). Write E=∑_Q H_q. Apply (1) with ε=κ
to each q and let R be the union of the retained bases. Then

* Every retained payment has M_r>X^(2−ρ) and ord_r(q)>2X^(1−ρ).
* The distinct receiving primes satisfy ∑_R 1/r≤X^(−1+ρ) for large X.
* The log weight W from Q to R, counting all copies, satisfies
  W≥(1−O_κ(X^(−κ/4)))E. In particular ∑_R H_r≥W.

The first two assertions use (1−2κ)(2−κ)>2−ρ and
(1−2κ)(1−κ)>1−ρ, with room for X^κ choices of q in (2).
For the third use the incoming valuations of ∏(X_v+1)=2n.
This permits unrestricted sharing. The sets Q, R and the simple
primes of the band are disjoint, since X_r≥M_r>2X eventually,
even when the base r itself is inside the band.

By [selection of the band](OrderTail.md#selection-of-the-band),
a tail ∑_{odd X_v≥T} log(1+1/X_v)≥δ>0 forces such a band above
T^b for any fixed 1≤b<exp δ, with ∑_Q 1/q≥log log T−O(1).
Every q then receives at least X^(1−2κ) distinct simple payments
from this band. The sieve in that selection does not use abc.

## How much leaves on the third step?

Let I count the log weight into Q∪R from **all** bases outside it,
including 2. Let U count the log weight from R to odd primes outside
Q∪R. Set L=∑_R ν₂(X_r+1) log 2. Then

    U + L ≥ I − O_κ(X^(−κ/4)) E.                                  (3)

Indeed let B count all payments from R into Q∪R in log weight.
The incoming totals give W+I+B≤E+∑_R H_r. Outgoing totals give
∑_R H_r≤U+L+B. Subtract and use (1). This works with arbitrary
cycles, including payments within R.

If every e_q in Q is even then 4 divides 2d_r for every retained
incidence, so r≡1 mod 4 and L=|R| log 2. Since each r receives
at least (2−ρ)log X in weight and the total odd output of Q is
less than E, we have

    U ≥ I − (log 2/(2−ρ) + o(1)) E/log X.                          (4)

Even without an upper bound on E, the total odd output of R is
at least (1−O(1/log X))E in this case. If I≥E/√log X, almost
all the entering weight must leave towards outside odd primes.
If I is smaller, E>I√log X, so the middle rows alone incur this
larger size cost. In particular

    log n − a log 2 ≥ (2−o(1)) E + U,

by charging Q, R and the outside odd recipients separately.
More precisely let I_Q and I_R split I by endpoint. Since
∑_R H_r≥W+I_R and E≥I_Q, substitution of (4) gives

    log n − a log 2 ≥ (2−o(1)) E + I_Q + 2I_R
                      ≥ (3−o(1)) I_Q + 2I_R.

This size inequality holds regardless of the ratio E/I.

One may apply (4) just to the even-exponent subset by rebuilding
R for it. In the growing least-split case the
[large groups](WideGroups.md#when-the-least-split-prime-grows)
provide such a subset with at least floor(M) distinct bases in
the same band. Their upper cutoff X^(1/(log t)²) and lower
supplier count floor(X^(1−3/log t)) suffice for each fixed κ
eventually. The general tail selection makes no parity guarantee.

There is still no bound on E relative to I. Outside recipients
may include the original simple suppliers, and many different
transfers may share a small group of odd primes. The estimates
do not force indefinitely many new vertices.

## Checks

The [Lean file](OrderPowers.lean) checks the lifting identity, the
modulo-four step and the cut inequality ([axioms](OrderPowers.log)).
The [integer controls](check_order_powers.py) check the layer
products, lifted copies, harmonic spacing and third steps
([results](order_powers.log)). The asymptotic proof is written.

    bash check_order_powers.sh
    python3 check_order_powers.py
