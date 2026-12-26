# Growing trees of primes with many suppliers, or large powers of two in exponents

Let n be unitary perfect, e_p=ν_p(n) and j_p=ν₂(e_p) at a prime
dividing n. All logarithms are natural. Put each odd prime p in its
dyadic band [X,2X), with X a power of two, and write h=log X.

**Claim.** Apart from odd bases p≥T of total reciprocal weight
O((log T)^(−0.12)), uniformly in n, every such base has the following
property. It can be taken as the root of a tree of distinct odd
prime divisors of n. For h sufficiently large put

    D=floor((log log h)/4),      B=6.

The tree has B children per vertex down to depth D, except that
a vertex v may stop early only if

    j_v > h_v^0.1,        h_v = log(left endpoint of v's band).

At such a stop **every odd factor prime of v^e_v+1 is 1 modulo
2^(j_v+1)**. At every branching vertex v, writing H=h_v, each
child r has

    exp(H^0.15) ≤ r ≤ exp(H^0.7),
    r | v^(2^j_v)+1,     ord_r(v)=2^(j_v+1).

The entire sibling set is paid by at least exp(H−H^0.8) distinct
primes in v's own band, all with the same j as v. In particular
e_r≥exp(H−H^0.8). Throughout the proof one may prescribe any subset
of the odd bases as eligible roots and require that the common
suppliers at the first step belong to that subset. The exceptional
weight bound then concerns just those roots.

Consequently any fixed positive amount of escaping abundance
forces such trees from simple primes, which cannot stop at the
root. Indeed the reciprocal sum of full powers of exponent ≥2
above T is O(T^(−1/2)) by splitting their bases at √T. A positive
reciprocal sum of smaller bases of indirect square pairs above T
also forces these trees, with the first common suppliers themselves
smaller bases of such pairs. These conclusions concern divisibility
and counts of copies, without asserting a fixed fraction of log
weight travels on the displayed edges.

With depth divided by a further factor of 3/2, the
[distinct exit argument](DistinctExits.md) adds a new odd prime
after every early stop below the root, avoiding previously used
vertices. [Exact tests](check_supplier_trees.py) cover the random
selection identity, order calculations and exponent margins
([output](supplier_trees.log)). The asymptotic proof is written.

## Uniform estimates in a band

The proof extends [Routing](Routing.md) and [PowerPaths](PowerPaths.md).
It uses [Tao's quantitative Linnik theorem, Theorem 2(i)](https://terrytao.wordpress.com/2015/02/22/254a-notes-7-linniks-theorem-on-primes-in-arithmetic-progressions/)
and the [Selberg upper bound](../uniform1052/Ancestry.md#a-uniform-sieve-for-the-chain).
Neither abc nor Vojta is used.

For each 0≤j≤h^0.1 put k=2^j. Let R_j be the primes r≡1 mod 2k
in [exp(h^0.15), exp(h^0.7)]. Uniformly,

    Σ_{r in R_j} k/r = (0.55+o(1)) log h.                           (1)

Indeed real characters of power-of-two modulus are induced from
conductor dividing eight, since every unit 1 mod 8 is a square
modulo every larger power of two. This follows by lifting a root
modulo 2^a using either itself or itself plus 2^(a−1), for a≥3.
The fixed primitive real L-functions have no zeros near 1. Thus
Theorem 2(i) applies with log x/log(2k) tending uniformly to
infinity. Its other relative error O(log²(2k)/(2k)) tends to zero
for growing k, and use the fixed progression prime number theorem
for bounded k. Prime powers contribute O(√x log² x), negligible
on this range. Partial summation gives (1).

Use any subsets R'_j of R_j with omitted k/r sum ≤1 for each j.
Work in any progression p≡1 mod M with M a power of two including
1 and log M≤h^0.75. Define

    w_j(p)=#{r in R'_j : p^k≡−1 mod r}.

The number of primes in the band and progression for which
w_j(p)<(log h)/8 for **some** j≤h^0.1 is

    ≪ X / (M h^1.12).                                               (2)

To prove this fix j. Select each r in R'_j independently with
probability 3/4. Forbid zero at all odd primes up to X^0.01,
and the k roots of −1 at each selected r. There are exactly k
by cyclicity. For large h all the r are in the sieve range.
On writing p=1+Mm these forbidden classes remain distinct. Use
the quadratic upper sieve on an interval of length N=X/M with
squarefree moduli ≤N^(1/8). The unrestricted denominator weights
have mean log modulus at most

    (0.01+o(1))h + h^0.7 Σ_{r in R_j} k/r < (log N)/16.

At least half the denominator survives by Markov's inequality.
The total error is O(√N) uniformly in k, since the two-modulus
residue error including weights is at most the product of those
moduli as in the linked proof. Mertens gives an upper bound

    O(N/h) ∏_{selected r}(1−k/(r−1)) + O(√N).

Average over the random choice. The left side being bounded
becomes the sum of 4^(−w_j(p)) over primes in the progression
and band. The expected product is at most

    exp(−(3/4) Σ_{r in R'_j} k/r) = h^(−0.4125+o(1)).

Multiply by h^(log(4)/8) to bound the lower tail. Summing over
j costs O(h^0.1), and 0.4125−log(4)/8−0.1>0.13. This proves (2).
No distribution of the chosen exponents among the bases is assumed.

## Recursive removal without a depth loss

Fix a sufficiently large absolute H₀. Call all bases with h<H₀
good for the recursion. Process higher bands in increasing order.
A prime of n with j_p>h^0.1 is good as a possible early stop.
For the others, delete from R_j the primes of n already declared
bad. All candidate children have smaller bands. **Keep absent
primes in the sieve.** If such a prime actually divides p^k+1
for j=j_p, it necessarily divides n since e_p/k is odd.

We prove by induction that bad bases in every band and every
progression above satisfy

    # bad ≤ C X / (M h^1.12),                                        (3)

with an absolute constant C. Suppose this holds on lower bands.
For r in a band with log endpoint u meeting R_j, u≥h^0.15−log 2.
Consequently log(2k)≤u^0.75 for h large. Apply (3) there with
M=2k. The omitted k/r sum is at most

    C Σ_{u≥max(H₀,h^0.15−log 2)} u^(−1.12) ≪ C H₀^(−0.12),

where u runs through multiples of log 2. Choose C larger than twice
the absolute implied constant in (2), then H₀ so large this cost
is below one. This order of choice works since (2) is uniform
over the retained sets. Therefore (2) bounds the first failures.

For each remaining low-j base choose the first floor((log h)/8)
eligible children in increasing order for its actual j_p. Group
these bases by j_p and the entire list chosen. The number of groups
is at most

    (1+h^0.1) exp(h^0.7 (log h)/8) = exp(o(h^0.8)).

Declare bad both the failures of the actual list test and every
base in groups of fewer than exp(h−h^0.8) members. The latter
cost ≤X exp(−h^0.8/2) even before imposing the progression, which
fits the other half of (3) because log M≤h^0.75. This completes
the induction. Every member of a surviving group pays every
prime on its list. To prescribe a set of roots, repeat just the
grouping step on its members using the same good children from
the unrestricted construction. The small-group loss has the same
bound. With M=1 summing (3) divided by X gives the stated tail.

## Extracting a tree with no collisions

With B=6 and D as stated, every log endpoint H through depth D
satisfies log H≥0.14^D log h, since the next log endpoint is at
least H^0.15−log 2≥H^0.14. In particular every vertex stays above
H₀ for sufficiently large starting h. The smallest list length
is at least floor(0.14^D (log h)/8), whereas the entire tree has
at most 2·6^D vertices. The former dominates since

    (6/0.14)^D ≤ (log h)^(log(6/0.14)/4) = o(log h).

Thus at each step choose six children not used anywhere earlier.
Truncating a list preserves its common suppliers. The order and
early-stop statements both follow since the order of v modulo
any odd divisor prime of v^e_v+1 divides 2e_v but not e_v, with
exact order 2k on the chosen list.

For example, without early stops this gives 6^D distinct leaves.
The proof permits all branches to stop at the very first generation
of high-exponent recipients. It gives no upper bound for n and
does not exclude concentration on a fixed set of full powers.
