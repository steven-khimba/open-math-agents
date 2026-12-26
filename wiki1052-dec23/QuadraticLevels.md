# Several occupied levels of a quadratic seed factor

In the moving case of [FractionGeneral2](FractionGeneral2.md), **two
or more occupied levels are impossible for b=2**. Two levels are
excluded by power sums alone. The other cases use the monodromy and
Faltings reduction in [CompositeStrip](CompositeStrip.md). No
half-degree cap or equality of the fractional shares is needed.

Write the scaled seed polynomial as

    G(c T^l),       G(X)=X²−sX+1,       c>0,       D=2l.

Here s=1 in the ordinary case and s=±√2 in the split case. Divide
out its constant scalar first. The small rational field K contains
the coefficients of G(c T^l), even when c itself is irrational.
Write Q for the product of the selected tree polynomials. By the
earlier reductions Q is squarefree, its degree H is at most 2l,
and all selected roots have the same j-th power of the seed value.

## Equal counts on conjugate levels

All positive tree roots give one positive level w, since G is
positive on the real axis. Each tree polynomial is irreducible
over K and has a positive root. Thus each maps onto the whole
orbit of w and no other levels occur. For M occupied levels the
number of selected roots at each is H/M. The Galois action
preserves the grouping by equal T^l because that relation is
defined over K.

In fact the levels are w times all M-th roots of unity. Each is
w times a j-th root of unity. Their product lies in K and is real,
so the product of those roots of unity is ±1. Hence w^M lies in K,
and the minimal polynomial of w is X^M−w^M by degree.

## Power sums exclude every even M

For the selected roots α set p_n=Σ α^n. Then

    p_n ≥ 0,          p_n>0 implies p_(2n)>0.                    (1)

Indeed p_n/n is the degree-n coefficient in the logarithm of the
reciprocal of the leading-term normalisation of Q, in the variable
1/T. At a tree vertex the reciprocal has the form W/(1−E), where
W is the product of the child reciprocals and E has zero constant
term and nonnegative coefficients. For a usual subtraction at
degree N>0 take E=a T^(−N) W with a>0. More generally the
[block recurrence](Compression3.md) gives
E=(c₀(W−1)+B W)/(1−c₀), with 0≤c₀<1 and B the remaining
nonnegative subtraction of strictly negative T-weights. Constant
subtrees normalise to one. The logarithm is

    log W + Σ_{i≥1} E^i/i.

Induct on the children for log W. A positive contribution at n
from E^i gives a positive contribution at 2n from E^(2i).
Products of trees add the logarithms. This proves (1).

For even M, the level −w occurs. The two solutions of G(X)=−w
are nonreal conjugates, and complex conjugation preserves the
selected set. Hence both groups occur with the same positive
number h of selected roots. Galois transport gives the same count
h in **each** group on **every** level. At level u the two solutions
have sum s and sum of squares s²−2+2u. Summing and using Σu=0,

    c p_l = M h s,            c² p_(2l) = M h (s²−2).

For s<0 the first is negative. For s=1 the second is negative.
For s=√2 the first is positive and the second zero. All contradict
(1). In particular there is no two-level exception.

## Genus excludes M≥3

In this range each level contains at most 2l/3 selected roots.
Thus every occupied group is partial. If l=1 this alone is
impossible. Otherwise each occupied level has at least four
configurations: for one group there are two placements and at
least two phases, and for two groups there are at least two
independent phases in each.

Measure the branch contributions as in CompositeStrip, multiplying
ramification by j and dividing by the sheet count. A level with
one group of rotation period r≥2 contributes
1/2+(1−1/r)/2≥3/4 at the two branch values away from zero and
infinity combined. With two groups of the same type the contribution
is (3/2)(1−1/r)≥3/4. Different types give at least
1/2+1/4+1/4=1. Thus the sum C is at least 3M/4.

The cycle cost at infinity is at most H/(2l)≤1. At zero, if the
level-type word is aperiodic the cycle cost is one. If it repeats
v≥2 times, then v divides M, and the extra cost is at most

    Σ_{1≤i<v} 4^(gcd(v,i)−v) ≤ (v−1)4^(−ceil(v/2)) ≤ 1/4.

Indeed the shift through i repeats fixes at most the indicated
fraction by considering the v copies of just one occupied type,
using the independent uniform choices of configuration. When M=3
the only possible repeat count is three, giving extra cost ≤1/8.
Therefore C exceeds the two cycle costs together, even for M=3
where 9/4>2+1/8. Riemann–Hurwitz gives genus greater than one,
contrary to the moving divisor-cover condition.

This leaves only one occupied level. The proof does not address
the partial selections on that level.

## Finite checks

I adapted the permutation enumeration of
[CompositeStrip](check_composite_strip.py) in memory to keep at least
three occupied levels with equal selected counts, allowing H up to
2l. For 1≤l≤4, 3≤j≤8, 2lj≤24 and 3≤H≤2l there were 22 parameter
triples, with 40 surviving components. The minimum genus was 10.
The zero-cost numerical comparison passed for all repeat counts v≥2
dividing 3≤M≤1000. On 500 synthetic products with recursive positive
subtractions, exact coefficients of −X Q′(X)/Q(X) for the normalised
polynomial in X=1/T were nonnegative through degree 40 and all
10,000 doubling implications passed. These checks do not certify
the general cover argument.
