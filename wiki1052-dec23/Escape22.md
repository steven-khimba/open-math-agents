# Arbitrary cycle overlap on a sparse set of recipients

Use natural logs and the capacities of [Escape21](Escape21.md).
For a circulation 0≤f_pq≤ν_q(X_p+1) log q write F_p for its
throughput at p. Put

    B(T) = Σ_(odd p, X_p≥T) log(1+1/X_p) F_p/log X_p,
    d_q = Σ_(simple p≥T) f_pq/log p.

Here simple means odd of exponent one. The binary vertex is
allowed. There is no restriction on the lengths of cycles, how
they are decomposed, or on overlap at edges from repeated primes.

**Unrestricted exceptions.** Allow any M recipients, chosen after
seeing the circulation, to have arbitrary loads. If all remaining
loads d_q are at most D≥1 then, uniformly,

    B(T) ≪ min(1, (log(2+M)+log D+log log T)/log T).              (1)

Consequently any fixed positive amount of weighted tail abundance
requires at least T^c distinct odd recipients **each** with more
than T^c active simple suppliers from above T, for some fixed c>0.
In particular arbitrary overlap on T^o(1) vertices cannot support
such a tail with T^o(1) load elsewhere.

**Unbounded exception sets.** For any fixed ε>0 one may instead
allow unrestricted loads on a set S with, uniformly for large y,

    #{q in S : q≤y} ≪ y / (log y (log log y)^(1+ε)).              (2)

There is no upper cutoff on the primes in S. Off S allow

    d_q ≤ exp(log q/(log log q)^(1+ε))

for all sufficiently large q. Then

    B(T) ≪_ε (1+log log log T) / (log log T)^ε.                    (3)

Constants here can depend on the uniform constants and cutoffs
in these hypotheses. In particular (3) holds if the set of odd
vertices whose **actual exponents** exceed this threshold obeys
(2), since d_q≤e_q for odd q. The saturating circulation of
Escape21 then gives (3) for the full odd abundance tail. The
argument also applies to a circulation restricted to an arbitrary
subgraph, testing only loads used there.

## A bound for payments to a prescribed prime set

For simple p, a payment to q costs at most

    ν_q(p+1) log q / (p log p)                                   (4)

in weighted abundance. Repeated copies beyond the first in (4),
summed over all p≥T and q, cost O(1/log T). Indeed in [X,2X)
put h=log X. For q^i≤√X with i≥2, Brun–Titchmarsh costs
O(X/h) in the unnormalised sum by convergence of
Σ_(q,i≥2) log q/φ(q^i). Larger q^i≤3X cost O(X^(7/8))
by counting multiples and extracting X^(−1/8) from 1/q^i,
leaving the convergent sum of (log q)/q^(3i/4).
Divide by Xh and sum over doubling bands.

In any set S of M primes,

    Σ_(q in S) log q/(q−1) ≪ log(2+M),

by Mertens through (M+2)² and monotonicity above that point.
Hence first copies to q≤√X in S cost O(log(2+M)/h²) in
the band by Brun–Titchmarsh. For q>√X in S there are at most
O(M√X) possible p by counting multiples, so these copies cost
O(M/√X). We can assume M≤T^(1/4) as otherwise (1) follows
from the total abundance bound. Summing proves that S costs
O(log(2+M)/log T). Use [Escape21, equation (2)](Escape21.md#a-weighted-statement)
on the other recipients and add O(1/√T) for repeated odd sources.
This proves (1) and the stated consequence by taking M,D of
order T^c with c sufficiently small, including 2 in S.

## An estimate sensitive to the distribution of S

For j≥1 write

    S_j = {q in S : exp(2^j) ≤ q < exp(2^(j+1))},
    s_j = Σ_(q in S_j) 1/q,       E(s)=s(1+log⁺(1/s)), E(0)=0.

Let J=floor(log₂(log T)) where log₂ denotes logarithm to base
two. The first copies to any S, without a cardinality hypothesis,
cost at most an absolute constant times

    (1+Σ_(1≤j<J−1) 2^j s_j)/log T
        + Σ_(j≥J−1) E(s_j) + 1/log T.                           (5)

To see this, q below exp(2^(J−1)) are at most √T, and the same
Brun–Titchmarsh calculation as before gives the first term.
The finitely many q<exp(2) are included there.

Fix now a block with H=2^j, so H≤log q<2H. We may include
all simple suppliers p regardless of T. For p≥exp(4H),
sum the previous small-q bound bandwise using
Σ_(S_j) log q/(q−1) ≪ H s_j. This costs O(s_j).

For the remaining p=mq−1, we have 2≤m≤exp(4H). Fix
0<θ≤1/8. First count the part m≤exp(θH), disregarding
membership in S_j. In each doubling q-band [Q,2Q) intersecting
the block, the prime pair upper sieve of
[WindowLoss](WindowLoss.md#large-factors-of-a-shifted-prime)
applied with x=2mQ gives

    O(mQ/(φ(m) H²) + √(mQ))

choices. The sieve here only needs both forms to exceed x^(1/40),
which holds throughout this range. Weighting by O(1/(mQ)) and
summing first over m and then over O(H) bands costs

    O(θ + 1/H).

Indeed Σ_(m≤exp(θH)) 1/φ(m) ≪ 1+θH and the square-root
errors are exponentially small.

For m>exp(θH) count at each q separately. In a doubling m-band
[U,2U) the number of primes mq−1 is O(U/log(2U)) by
Brun–Titchmarsh modulo q at 2Uq. Thus this part costs

    ≪ Σ_(q in S_j) (1/q) Σ_(bands U) 1/log(2U)
    ≪ s_j (1+log(1/θ)).

Take θ=min(1/8,s_j) when s_j>0, omitting empty blocks.
The block cost is O(E(s_j)+1/H), proving (5) since the sum
of 1/H from J−1 onwards is O(1/log T).

Under (2), partial summation gives s_j≪j^(−1−ε). In (5)
the initial weighted sum divided by log T is O_ε(J^(−1−ε))
by geometric decay, while the entropy tail is
O_ε((1+log J)/J^ε). Apply the local load bound of
[Escape21](Escape21.md#ordinary-circulations-and-a-growing-threshold)
to the complement of S. This proves (3). More generally any
fixed summable envelope for E(s_j) suffices for a vanishing tail,
since the initial weighted sum is then o(log T).

The use of actual log capacities is essential for the estimate
on unrestricted recipients. Mere membership in a cycle can use
an arbitrarily small fraction of a simple vertex's log height.
The estimates do not exclude arbitrary overlap on a denser
set of large-load recipients.
