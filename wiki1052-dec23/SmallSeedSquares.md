# A sum of two squares limits small seed suppliers

Write a=ν₂(n), Y=2^a+1 and use binary logs. Let

    s_c = (1/a) Σ_(r prime dividing Y, r≤a^c) log r.

For unitary perfect numbers with exactly four simple odd primes,
assuming only the rational abc input of [SimpleSize](SimpleSize.md),
for every fixed 0<ε<1/2 we obtain

    log n/a ≥ 19/3 + max(0, (9s_(5/2−ε)−5)/6, (3s_(3−ε)−2)/6) − o(1).   (1)

In particular near 19/3 at most 5/9 of the seed log weight can
be under a^(5/2−ε), and at most 2/3 under a^(3−ε). If almost all
the log weight is below a^(5/2−ε) the lower bound is 7−o(1).
The arithmetic exclusion below is unconditional and does not
require the geometric input in [LocalSeedOrders](LocalSeedOrders.md).

## A uniform count for a balanced split

Let M divide 2a, M≥a^(1−3η), with 0<η<ε/12 fixed. Count triples
of integers q,r,s>1 all congruent to 1 modulo M with

    q²+1=2rs,        max(q,r,s)≤a^(3−ε).

Summed over all such M there are at most a^(1−ε+6η+o(1))
triples. Indeed write q=1+Mu, r=1+Mv, s=1+Mw. Take

    k=2(v+w−u)/M=u²−2vw.

It is integral, of absolute value at most 6a^(1−ε+6η), and

    (2u−kM)² + 4(v−w)² = 2k²M²+8k.                               (2)

To check this, v+w=u+kM/2 and 4vw=2u²−2k.
The case k=0 would force u=0. For M large the right side is
positive and polynomially bounded in a. The number of ordered
signed representations is at most four times its divisor count,
by unique factorisation in the Gaussian integers. Each gives at
most one triple. The elementary divisor bound gives a^o(1)
possibilities per k and a^o(1) possible M. This proves the count.

## Removing a negligible set of bases

Call r|Y prime a seed and write i(r)=ord_r(2)/2. Call it regular
when i(r)≥a^(1−η) and r≥a^(2−2η). Irregular seeds have total
log weight o(a). Indeed those at smaller indices have product
at most the product of 2^i+1 over all such i dividing a. At each
larger index, r≡1 modulo 2i gives O(a^(1−η)) possible small r.
There are a^o(1) indices in either case.

For any three regular seeds q,r,s (allowing r=s), the gcd of their
indices divides a and is at least a^(1−3η), since the index
complements a/i are at most a^η. The same holds for two indices.
In the latter case use M equal to their gcd. If r divides
(q²+1)/2 the integer s=(q²+1)/(2r) is also 1 modulo M, since
M is even and q≡1 modulo M. Thus the previous count applies
even if s is composite. Discard all square sources q occurring
in the counted triples, of total log weight o(a).

Here are the two consequences for the remaining regular sources.
In each case put h=(q²+1)/2.

* If q≤a^(5/2−ε), every regular seed divisor r of h exceeds
  a^(3−ε). Otherwise the complementary s≤a^(3−2ε+2η)
  would give a counted triple unless s=1. In that case
  r=h≥(1/2)a^(4−4η)>a^(3−ε), also impossible.
* If q≤a^(3−ε) and h has no regular seed divisor above a^(3−ε),
  its part outside the regular seeds is at least a^(1−3η).
  Indeed there are at most two regular factors with multiplicity
  since 3(2−2η)>6−2ε. With none, h itself suffices. With one,
  h cannot equal that factor by the same lower bound on h.
  With two, equality with their product is a counted triple.
  The remaining cofactor exceeds one and is 1 modulo the common
  gcd of the indices, proving the assertion.

Every prime r>a^(3−ε) occurs at most once in all these outputs
for q≤a^(3−ε), counting multiplicity. Indeed q<r excludes r²,
and two distinct roots of −1 modulo r in this interval would
sum to r, impossible for two odd q.

## Cost in the unitary perfect identity

We may assume log n=O(a). Write U,B as in [ResidueFlow](ResidueFlow.md)
and let E be the height divided by a of all U rows outside the
regular seeds. Write D=log n/a−19/3. By [GlobalObstruction](GlobalObstruction.md)
we have 4|a and the simple odd primes are fixed. The regular
seeds have total log weight a+o(a) by rational abc. The B rows
cost at least 3a−o(a) and the odd-exponent U rows have height
at least a−o(a). Thus the regular seeds have height at most
(7/3+D−E)a+o(a). After reserving two copies of each, this bounds
the normalised weight of regular seeds with exponent different
from two by 1/3+D−E+o(1). Also

    D ≥ 2E/3 − o(1).

Indeed the regular odd-exponent rows have height at least
(1−E)a−o(a), and at least one third of it is excess over two
copies. All regular seeds repeat for large a.

Let S_c be the normalised weight of the remaining regular square
sources below a^c. Their odd outputs have total log 2a S_c+o(a)
since the number of rows is o(a). Every prime in an odd output
is in U. Payments outside regular seeds are bounded by Ea
including multiplicities. At c=5/2−ε the first consequence
and uniqueness therefore give

    2 S_c ≤ 1−s_c+E+o(1).

Here the distinct large prime weight is bounded using log Y.
At c=3−ε split the sources according to whether they send to a
regular seed above the cutoff. Those that do have total normalised
weight at most 1−s_c by uniqueness and q<r. Each remaining source
costs at least (1−3η) log a in payments outside regular seeds,
so its log is at most three times that cost since ε>9η. Thus

    S_c ≤ 1−s_c+3E+o(1).

In both cases s_c≤S_c+1/3+D−E+o(1). Substitution gives respectively
D≥3s_c/2−5/6−o(1) and 2s_c≤4/3+D+2E+o(1)≤4/3+4D+o(1).
This proves (1). Larger seed bases and arbitrarily high ratios
log n/a remain possible.

## Version without rational abc

Put R=(log rad Y)/a. The same proof gives unconditionally

    log n/a ≥ 13/3+2R
      + max(0, (9s_(5/2−ε)−3R−2)/6, (6s_(3−ε)−3R−1)/12) − o(1).

Indeed use D=log n/a−13/3−2R. The regular seed baseline is now
2Ra+o(a), so the bounds on E and on nonsquare seed weight are
unchanged. The large prime allowance in both inequalities for S_c
is R−s_c instead of 1−s_c. Substituting proves the claim. This
form makes explicit where squarefreeness enters the numerical bounds.

[Exact controls](check_small_seed_squares.py) cover split recovery,
equal factors, composite cofactors and height comparisons
([output](small_seed_squares.log)). They do not prove the
asymptotic divisor estimates or the external abc input.
