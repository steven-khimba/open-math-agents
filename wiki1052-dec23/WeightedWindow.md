# A weighted loss in the abundance of large simple primes

Use natural logs. For a unitary perfect n let a=ν₂(n) and X_p=p^ν_p(n)
for its odd prime bases. Uniformly as T tends to infinity,

    Σ_(T≤X_p<T²) log(1+1/X_p) ≤ log 2 − 1/230,
    Σ_(T≤X_p<T^2.009) log(1+1/X_p) ≤ log 2 − 1/10000.              (1)

These inequalities hold for all sufficiently large T. In particular
for all sufficiently large a,

    Σ_(X_p < (40000(a+1))^(1/2.009)) log(1+1/X_p) ≥ 1/20000.

Indeed at most a+1 rows occur, so the part above the extended window
costs at most 1/40000 at this choice of T. The full odd log abundance
is log 2−log(1+2^(−a)). If instead abundance below T tends to zero,
then [CommonSupply](CommonSupply.md) forces primes having at least
T^2.009 simple suppliers to carry reciprocal sum log log T−O(1)
or more.

This strengthens [WindowLoss](WindowLoss.md) using the same classical
inputs. The logarithmically weighted shifted-prime decomposition also
appears in [the average Brun–Titchmarsh paper, equations (5)–(6)](https://arxiv.org/pdf/2508.18285#page=3).
No numerical tables or improved distribution theorems from that
paper are needed.

## Removing the top end

The number of primes p≤x with a prime q|p+1 larger than x^0.9949
is at most (0.044+o(1))x/log x. To see this write p=mq−1, m even,
m≤2x^0.0051, and use the [Selberg quadratic form](../erdos1052-research/research/erdos1052/erdos1052-binary-transfer-support-tail.md#a-uniform-prime-pair-sieve)
with z=x^0.49 and all squarefree moduli ≤z. At a prime l the
number ν(l) of forbidden residues of q is one for l|m and two
otherwise. The prime pair exceeds z in each coordinate. Put

    G_m(z)=Σ_(d≤z squarefree) ∏_(l|d) ν(l)/(l−ν(l)).

The bound for each m is (x+1)/(m G_m(z))+O(z^(2+o(1))).
For the error, the inversion formula in the linked proof bounds
the absolute sieve weight at d by ∏_(l|d)(1−ν(l)/l)^(-1):
factor the local weight of d out of the sum over multiples of d
and bound the remaining sum by G_m(z). This is at most a fixed
power of log z by Mertens. Each pair of moduli incurs residue
error at most 2^ω([d,e])=z^o(1). The total error after summing
over m is o(x/log x).

Set C=(1/2)∏_(l>2 prime)(1+1/(l(l−2))). We have
G_2(z)∼(C/2)log² z. Indeed the squarefree coefficient function
is the Dirichlet convolution of τ(d)/d with a function whose
local generating polynomial at l is

    (1+ν(l) X/(l−ν(l)))(1−X/l)²

using m=2. The absolute sums of the nonconstant coefficients are
O(1/l²) for odd l. Thus the convolving function is absolutely
summable with sum C by evaluation at one. Use dominated convergence
and Σ_(d≤z) τ(d)/d ∼ (log z)²/2 by summing the harmonic series twice.

Changing one odd prime l|m from two residues to one reduces G
by a factor at worst (l−2)/(l−1). Indeed the sum excluding l
through z/l is no greater than the sum excluding l through z, so
the ratio is smallest when those two sums coincide. Finally

    Σ_(m≤u even) (1/m) ∏_(l|m,l>2) (l−1)/(l−2) ≤ C(1+log u)

by expanding the product and summing multiples of twice each odd
squarefree divisor. The resulting coefficient is at most
2(0.0051)/(0.49)²<0.044, as claimed.

## Lower bound on shifted pairs

Put β=0.995. For fixed 1/2≤α≤5/8 let

    f_α(p) = Σ_(q prime, q|p+1, p^α<q≤p^β) log q/log p.

There is at most one such q for large odd p, since two odd factors
above √p would have product greater than (p+1)/2.
The [Bombieri–Vinogradov](https://kskedlaya.org/18.785/bombieri.pdf)
calculation in WindowLoss subtracts x/2+o(x) from the sum of
log(p+1) over primes through x for first factors up to
√x/(log x)^B. All extra copies cost o(x). For the range from
that cutoff to x^α use [Brun–Titchmarsh](https://ndl.ethernet.edu.et/bitstream/123456789/23715/1/Hugh%20L.%20Montgomery.pdf#page=109)
and partial summation with Σ_(q≤y) log q/(q−1)=log y+O(1).
The cost divided by x is at most

    2 ∫_(1/2)^α du/(1−u)+o(1) = 2 log(1/(2(1−α)))+o(1).

Discard the top end just estimated and p≤x/log² x. On the
remaining range x^0.9949≤p^β for large x. Dividing by log x gives

    Σ_(p≤x) f_α(p) ≥ (c(α)−o(1)) x/log x,
    c(α)=max(0,0.456−2 log(1/(2(1−α)))).

For j from 1600 through 2008 take α_j=max(1/2,1000/j) and use
this estimate on T^(j/1000)≤p<T^((j+1)/1000). Every counted q
exceeds T. Partial summation gives reciprocal-weighted contribution
at least c(α_j) log((j+1)/j)−o(1), since the lower boundary term
is O(1/log T) by the prime number theorem. The sum through j=1999
exceeds 0.045 and through j=2008 exceeds 0.047, up to o(1).

## Upper bound from the unitary identity

For either window write D for the sum of 1/p over primes inside it
which are absent or have exponent different from one. The weighted
contribution with such a first prime p is at most D. For both
primes simple, q can receive from just one p by unitary perfection.
These contributions total at most Σ_(q≥T) q^(−1/β)=o(1).

For each remaining q sum log q/(p log p) over primes p≡−1 mod q
between q^(1/β) and q². Partial summation of Brun–Titchmarsh
gives at most

    (2+o(1))/(q−1) ∫_(1/β)^2 du/(u(u−1)) + O(1/(q log q))
      = (2 log 100+o(1))/q.

Here u=log p/log q, the endpoint term is O(1/(q log q)) and
differentiating 1/log p adds a relative O(1/log q). The estimate
is uniform in q. Hence the total pair weight is at most
(1+2 log 100+o(1))D. The coefficient is below 10.211.

Mertens bounds the simple log abundance by the log of the upper
exponent minus D+o(1), and repeated prime powers above T have
total contribution O(T^(−1/2)) by splitting their bases at √T.
Now 0.045/10.211>1/230 and
0.047/10.211−log(2.009/2)>1/10000. This proves (1).

[Exact rational bounds](check_weighted_window.py) certify the
finite sums and final comparisons by a geometric remainder for
the atanh series ([output](weighted_window.log)). They do not
test the asymptotic sieve. The estimate still allows abundance
spread over many windows or concentrated on fixed small powers.
