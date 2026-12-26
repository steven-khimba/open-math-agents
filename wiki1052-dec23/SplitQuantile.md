# A uniform tail bound using single copies and residue classes

Let n be unitary perfect, a=v₂(n), and X_p=p^v_p(n). A simple supplier is an odd prime p with X_p=p. A unit payment to an odd prime q means v_q(p+1)=1. Use natural logs and put

    A(T) = ∑_{odd X_p ≥ T} log(1+1/X_p),
    s(T) = ∑_{odd q<T with ≥T^(1/3) simple suppliers making unit payments} 1/q.

Fix an integer d≥2. In each band [X,2X) with X=T·2^j, j≥0, write

    t = log(log X / log T),   η = 1/(100(1+t)²).

For each reduced class r modulo d let H_r(X) be the sum of 1/q over primes

    T ≤ q ≤ X^η,    q ≡ r mod d,

receiving unit payments from at least X^(1−2η) distinct simple suppliers in this band. Empty sums are zero. Define

    M_d(T) = max_X min_r H_r(X).

The same band must work for all the classes. The maximum exists since n is finite.

**Uniform estimate.** As T grows, independently of n,

    A(T) ≪_d exp(s(T)) (1 + M_d(T)) / log T.                       (1)

This allows a vanishing tail, small primes with many payments of higher valuation and arbitrary numbers of chains. It refines the type of sieve used in [Cumulative](Cumulative.md) in these respects, at the expense of its explicit leading constant. For d=8 the class 7 consists entirely of primes absent from the binary successor. Indeed 2 is a quadratic residue there and (q−1)/2 is odd, so the order of 2 is odd.

## Consequence for the first substantial amount of splitting

Use the [whole-power gap](WholeGap.md). For each odd prime q with at least two suppliers, including 2 if applicable, set

    Z_q = ∑_{distinct positive h=v_q(X_p+1), p odd} q^(−h),
    w_q = Z_q/(1+Z_q).

For all other q set w_q=0. For a≥38 let Q be the first prime for which the cumulative sum of w_q through Q is at least 10^(−12). The whole-power bound guarantees existence. Along any sequence Q→∞, there is a band with

    X ≥ exp(Q^c),    min_r H_r(X) ≥ c log Q                         (2)

for some c=c(d)>0. Thus every reduced class simultaneously has reciprocal mass at least c log Q in primes with X^(1−o(1)) distinct simple suppliers making unit payments in that band. This holds even if the least split prime is fixed.

To prove this, restrict to odd powers below Q. Mark those paying a split prime, and delete those marks and their ancestors along whole edges, within the restriction. Every odd prime paid in a marked row is below Q since X_p+1≤Q and is even. Each whole child is smaller than its parent. The remaining set is closed under whole payments, so has abundance at most 2−g with g=1/20000000000. As in the [tuple count](WholeGap.md#splitting-with-no-bound-on-the-number-of-suppliers), the reciprocal sum of deleted powers is at most 6S/(1−S) for S=∑_{q<Q}w_q. Indeed the chains from each mark X contribute at most 3/(X+1), and the possible odd split factors use only those q<Q. Therefore

    A(Q) ≥ log((2−2/(2^a+1))/(2−g)) − 6S/(1−S) > 10^(−11).

The last comparison follows from log(u/v)≥(u−v)/u for u≥v, a≥38 and S<10^(−12). Also s(Q)≤2S for large Q, since each prime counted there is split and has w_q≥1/(q+1). Apply (1). By Mertens the winning band has t≥min_r H_r(X)−O(1), so reducing c gives (2) and η=o(1).

In particular, put b=2^v₂(a). Every prime of 2^a+1 is 1 modulo 2b by its order. Either the split primes **outside** this binary support below 2b already have total weight w_q at least 10^(−12), or Q≥2b. In the latter case as b→∞, (2) gives a single band with reciprocal mass ≫log b in split primes 7 modulo 8, all outside the binary support, with X≥exp(b^c). Thus if splitting occurs only at binary primes, b is bounded absolutely, with no bound assumed on the number of such primes. More generally, a bounded reciprocal sum of split primes 7 modulo 8 forces Q bounded.

## Sieve for excluding exactly one copy

Fix a sufficiently small absolute κ≤1/100. For any set F of odd primes ≤X^κ, the number of primes p in [X,2X) with v_q(p+1)≠1 for all q in F is

    ≪ X/log X · exp(−∑_{q in F} 1/q).                               (3)

For each such p let D be the product of the members of F dividing p+1. Then D² divides p+1. For D>X^(1/8), summing the counts of multiples of D² up to 2X gives O(X^(7/8)), absorbed by Mertens. For each smaller D write p=D²m−1. Use the [two-residue upper sieve](../uniform1052/Suppliers.md#a-uniform-sieve) at scale N=2X/D²≥X^(3/4), taking κ small enough that X^κ is within its range. At each odd prime l up to the sieve cutoff not dividing D, forbid D²m≡1 modulo l, and additionally forbid m≡0 at members of F not dividing D. At primes dividing D impose no conditions. The count is at most

    O( N/log X · exp(−∑_{q in F} 1/q) ∏_{l|D}(1−2/l)^(−1) + √N ).

Indeed the extra exclusion costs a factor 1−1/(l−1)≤exp(−1/l). Omitting a double exclusion multiplies the product by (1−2/l)^(−1). The main terms sum to the asserted bound since ∏_{l odd prime}(1+1/(l(l−2))) converges. The sum of errors is O(√X log X), proving (3).

## Summing the bands

In each band take F initially to consist of the odd q<T through X^κ omitted from s(T). Discard all simple suppliers making unit payments to these q. This costs at most T^(1/3)X^κ suppliers. By Mertens,

    ∑_{q in F} 1/q ≥ log log T − s(T) − O_κ(1),

since X≥T. For t above a fixed absolute constant we also have η≤κ and X^η≥T. Choose a reduced class minimising H_r(X) in this band. Add to F the primes in that class in [T,X^η] omitted from H_r(X), discarding at most X^(1−η) additional suppliers making unit payments. By Mertens in a fixed arithmetic progression the additional reciprocal mass is at least

    (t + log η)/φ(d) − M_d(T) − O_d(1)
      ≥ t/(2φ(d)) − M_d(T) − O_d(1).

Here log η=−log 100−2 log(1+t). Applying (3), the band contribution to log abundance, apart from the discards, is

    ≪_d exp(s(T))/(log T · log X)
        · min(1, exp(M_d(T)−t/(2φ(d)))).

This covers the early bands by changing the constant. Summing with step log 2 in log X amounts to integration in t, giving (1) since the integral of the minimum is 2φ(d)(1+M_d(T)). The first band's endpoint error is absorbed as well.

The first discards cost O(T^(−2/3+κ)) in total reciprocal weight. For the second, η log X ≥ c₀√(log X · log T) for an absolute c₀>0 since exp(t/2)/(1+t)² has a positive minimum on t≥0. Hence ∑_j X^(−η)≪T^(−c₁) for some c₁>0, by integration in log X. Higher powers cost O(T^(−1/2)) by splitting their bases at √T. These errors are absorbed in (1).

This is a written proof using the earlier finite gap calculation. The conclusion permits splitting among small primes and does not establish finiteness.
