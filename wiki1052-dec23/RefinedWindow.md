# A larger abundance gap by accounting for the size of the missing factor

Use [DualWindow](DualWindow.md), including its notation, standard
prime-distribution inputs and proof of uniformity over subsets.
All logs are natural. For every unitary perfect n and sufficiently
large T, uniformly in n,

    A(T)−A(T²)       ≤ log 2 − 0.056,
    A(T)−A(T^2.16)   ≤ log 2 − 0.0014,
    A(T)−A(T^2.163)  ≤ log 2 − 0.0004.                             (1)

Here A(T) sums log(1+1/X) over odd full powers X≥T. In particular
at least 0.0002 of the log abundance lies below
(10000(a+1))^(1/2.163) for sufficiently large a=ν₂(n), since
at most a+1 powers occur and those beyond 10000(a+1) cost at
most 0.0001. If abundance below T tends to zero as T,a→∞, the
[global supplier estimate](CommonSupply.md#a-global-bound-using-only-primes-with-many-distinct-suppliers)
forces reciprocal sum ≥log log T−O(1) even among primes with at
least T^2.163 distinct simple suppliers.

## Moduli just above the square root

Use the classical average Brun–Titchmarsh estimates of Fouvry
(1984 and 1985), as tabulated in
[Li, historical table on p. 2](https://arxiv.org/pdf/2508.18285v3#page=2).
We use the following upper envelope for the coefficient of
x/(φ(q)log x) for almost all q of size x^θ, at residue −1,

    C(θ) = 48/(47−56θ)       for 1/2<θ<8/15,
           10/(9−10θ)       for 8/15<θ<3/5,
           8/(3−θ)          for 3/5<θ<2/3.

Arbitrarily small fixed positive slack is allowed. Indeed through
53/104 one has 12/(25−40θ)≤48/(47−56θ), and the logarithm subtracted
in the first two ranges of the 1984 estimate is nonnegative through
10/19. The next 1984 range extends to 11/20. Use the 1985 bounds
starting at 8/15, dropping a nonnegative logarithm through 4/7.
These are the older results reported in the table. No numerical
sieve integrals from Li's improved estimate are used.

For fixed 1/2≤v≤2/3 the log-weighted count of factors
√x<q≤x^v of p+1 over primes p≤x, divided by x, is at most
∫_(1/2)^v C(s) ds + o(1). Use the dyadic integration argument
of DualWindow (2) on each open range with coefficient C(θ) plus
fixed slack. Exceptional moduli have arbitrary log-power saving.
On each dyadic interval C varies by O(1/log x) away from the
finitely many endpoints. Endpoint strips cost o(1) by ordinary
Brun–Titchmarsh. Mertens gives the integral, then let the slack
decrease. Uniformity in v follows by monotonicity on a finite mesh
and continuity of the integral.

## Discounting a missing supplier

Take 3/2≤t≤b≤2.163, x=T^t and D as in DualWindow. After discarding
copies beyond the first and factors below T, the remaining log
weight divided by x is at least R(t)−o(1), where

    R(t)=1/2−∫_(1/2)^(1/t) C(s) ds   for t≤2,
         1−1/t                        for t≥2.

Put c=3.97 and α=4c/17. A missing prime p in D with just one
remaining distinct factor q contributes at most

    α log x + (log q−α log x)_+.

The sum of the excess terms divided by x over even the full set
of primes p≤x is at most

    c ∫_α^1 (1−α/s) ds + o(1) ≤ 2(1−α)²/α + o(1).

Indeed apply DualWindow (2) to upper step approximations of
(1−α/s)_+ at s=log q/log x, then use Mertens and refine the mesh.
At most two remaining factors occur. With two, the smaller is
in [T,√x] since p+1 is even. By Bombieri–Vinogradov through
√x/log^B x and ordinary Brun–Titchmarsh for the final strip, these
p number at most ((log(t/2))_++o(1)) x/log x. Charge them an
extra (1−α) log x each, up to a negligible log(1+1/x) error.
Replacing α log x by α log p in the first charge costs o(x)
altogether by the prime number theorem.

The simple-to-simple part is negligible as in DualWindow, and the
remaining targets in D cost coefficient c by (2) there. Thus with

    F(t) = max(0, R(t)−2(1−α)²/α−(1−α)(t−2)_+/2),

we have

    F(t) ≤ α Σ_{p∈D, p≤x} log p/x
          + c Σ_{q∈D, q≤x} (log q/log T)/(t q) + o(1).

The replacement weight is

    w(t) = (1+(c/α)(t/b)^(1+c/α))/(α+c).

Direct integration gives α w(u)+c u ∫_u^b w(t) dt/t²=1.
Hence the same double counting as in DualWindow yields

    A(T)−A(T^b) ≤ log b − ∫_(3/2)^b F(t) w(t) dt/t + o(1).

The [rational certificate](check_refined_window.py) uses a mesh
of 1/6000. For the upper integral of C it extends the endpoint up
to the next grid point and uses right sums within each range. For
the lower integral it uses the left values of R and w and the right
values of the penalty and denominator. Fourth roots are rounded
down by two integer square roots and logarithms bounded by the
atanh series. [Results](refined_window.log) give strict margins
in (1). The asymptotic sieve arguments have not been formalised.
The estimate leaves longer intervals and tight limits open.
