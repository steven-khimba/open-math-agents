# A two-variable sieve for almost all binary exponents

All logs are binary. Use [ForkRigidity](ForkRigidity.md) notation.
For any unitary perfect n with a=ν₂(n) choose any spanning tree
from 2, mark up to two payments to 2 per first branch, and trim
to their paths. Write F for the total unmarked binary payment and
J for the sum, over trimmed vertices, of log(full power / incoming
edge). No condition on ν₂(a) is needed.

**Result.** Given 0<ε<1, outside a set of at most

    O_ε(A / (log log A)^(1−ε))

integers a in [A,2A], every such choice satisfies

    F + 2J ≫_ε a^(1/3) (log log log a)^(2/3).                    (1)

This improves the uniform [two-return estimate](TwoReturns.md)
for almost all integer exponents, including almost all odd ones.
The exceptional set is independent of the choices and of n.
It could include every exponent of an unknown unitary perfect
number. The argument does not give a density statement relative
to those numbers, nor even relative to prime exponents.

We use the [base-2 Artin density input and verification record](ArtinForest.md#inputs-and-provenance),
in particular the [external formal statement](https://github.com/markprizmic1-source/artin-lean/blob/2d3fe54851211576235cba6c82e85b45a2ba8dda/Solution.lean#L34-L39).
We use only positive relative density among primes. This is a
written implication of that input, whose proof was not rebuilt here.

## A sieve in the two exponents

Let P(x,y)=αxy+βx+γy+δ have integer coefficients of magnitude
at most log N. Suppose αβδ(αδ−βγ)≠0. Then uniformly

    #{1≤i,j≤N : P(2^i,2^j) is a positive prime power}
        ≪ N² / log log N.                                        (2)

Use primes p between (log N)^6 and Z=N^(1/10) at which 2 is
primitive. All the indicated nonzero factors remain nonzero
modulo p for large N. Let h=p−1. On the full h by h grid the
solutions modulo p are the graph

    y=−(βx+δ)/(αx+γ),   x=2^i, y=2^j,

with at most two nonzero x excluded. The zero and pole are
distinct and the zero is nonzero. Thus the probability μ_p on a
complete period equals 1/p+O(1/p²). By partial summation using
the density input, Σ μ_p ≍ log log N.

For any nontrivial pair of frequencies on this grid the sum of
the corresponding unit complex characters over the graph is
O(√p). Indeed it is a multiplicative character sum of x and
the displayed fraction. Take a character of order h and express
both characters as powers of it. Replace negative exponents by
residues modulo h and omit the excluded points. The resulting
polynomial has at most three distinct roots. If the second
frequency is nonzero, its multiplicity at −δ/β is nonzero modulo h.
Otherwise use the multiplicity at zero. Thus the polynomial is
not an h-th power up to a constant. This is the [multiplicative
Weil bound, Lidl and Niederreiter, Theorem 5.41](https://www.mathnet.ru/links/4b0194ddb93ebd7580c0bf2c02a05d4d/im283_eng.pdf#page=2).

For q<p in the sieve let k=q−1 and g=gcd(h,k). Uniform sampling
modulo lcm(h,k) in each coordinate is independent sampling on
the two grids conditioned on agreement modulo g in both coordinates.
The conditioning factor is g². Expand the two agreement indicators
in additive characters modulo g. The constant term gives μ_p μ_q.
Every other term is a product of two nontrivial graph sums divided
by h²k², since a nonzero frequency modulo g lifts to a nonzero
frequency on both grids. Thus the absolute covariance is at most

    O(g²/(pq)^(3/2)).                                            (3)

This estimate allows the periods to overlap. For fixed q one has

    Σ_{p>q} gcd(p−1,q−1)² / p^(3/2)
      ≤ Σ_{d|q−1} d² Σ_{m>q, m≡1 mod d} m^(−3/2)
      ≪ σ(q−1)/√q,

where σ is the ordinary divisor sum. The inner bound follows by
integral comparison including the first term, using d≤q. Summing
(3) therefore costs O(log log Z). In detail, for Q<q≤2Q prime,

    Σ σ(q−1)/(q−1) ≪ Q/log Q.

Expand as a sum of reciprocal divisors. For d≤√Q use the
[Brun–Titchmarsh bound for progressions](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/07.0_pp_76_107_Principles_and_first_examples_of_sieve_methods.pdf)
and Σ 1/(dφ(d))<∞. For d>√Q use at most 2Q/d multiples,
costing O(√Q). Dyadic summation gives the claim.

On the actual N by N grid each single or joint probability differs
from its full period value by O(Z²/N), by discarding boundary
strips. The total joint error is O(Z⁴/N). The number of sieve
primes hitting a random pair has mean ≍log log N and variance
O(log log N), including the diagonal. A prime power has at most
one hit. Chebyshev proves (2).

## Applying the sieve before choosing a

Put H=(ε/8) log log log A and B=F+2J. For each nonempty trimmed
branch use X,W,V,D=log(WV),T as in ForkRigidity. Then

    ΣD ≤ B+1,       log X ≤ T+D,      T ≪ a^(2/3)(D+1)^(1/3)+D+1.

The last estimate is the local bound of TwoReturns since the
number of unmarked vertices is at most D. In fact one can replace
a there by d=ord_X(2)/2. Indeed d divides a with odd quotient,
X divides 2^d+1, and the local proof uses only this divisibility
and the abundance inequality on the branch.

Branches with D≥H carry at most O((B+1)(A/H)^(2/3)) bits.
Assume B≤A^(1/3)H^(2/3), as otherwise (1) holds already.
Empty branches contribute at most B+1 bits by cancellation.
Branches with 0<D<H and W>1 contain distinct bases below 2^H,
so together contribute o(A) bits. Those with 0<D<H and only
one mark contribute O((B+1)(√(AH)+H))=o(A) by the one-mark
estimate. Here a positive D is at least one.

For D=0 all vertices are marked. The singleton gives X=3 at
most once. The two-vertex case is X=2^t(2^s−1)−1 with t≤2,
as proved in [TwoReturns](TwoReturns.md#applying-the-estimate-at-2).
The last power is a Mersenne prime, so s is prime. Indeed an even
power is impossible modulo 4 and an odd exponent greater than one
leaves a nontrivial odd geometric quotient in its successor.
Regarding the t payment as unmarked gives s≪√A by the one-mark
estimate. Distinct terminal bases give distinct s, so these branches
carry O(A/log A) bits in all.

It remains to consider 0<D<H, W=1, with two marks. At a marked
vertex introduce a variable x or y for the extracted power of two.
Every other multiplier is included in V. Substitution up the tree
gives X=P(2^i,2^j) as in (2). For comparable marks it has form
αxy−b x−c with α,b,c positive, using x at the higher mark. For
incomparable marks it has form

    L(B₁x−C₁)(B₂y−C₂)−R,

where L>R≥1 and B_j,C_j≥1. Indeed a chain through the join and
upwards has multipliers at least two, so the sum of strict prefix
products is less than the full product L. Thus the constant is
positive and the determinant is −L B₁ B₂ R≠0. In both cases each coefficient has magnitude at most 8V. A chain ending at a mark has subtraction
at most twice its multiplier product by the geometric series,
and the shared chain has R<L. Consequently there are O(2^(4H))
possible coefficient tuples.

Group d in bands M≤d<2M up to 2A. For M≥√A the local bound gives
i,j,log X ≤ N=ceil(C M^(2/3) H^(1/3)) for an absolute large C.
Apply (2) to each tuple, since 8·2^H≤log N eventually. A candidate
X fixes d independently of n and can occur for at most 2A/M
exponents in the target interval. At any one exponent count
each candidate once, since first edges have distinct bases.
The total available bits in this band over all exponents are

    ≪ 2^(4H) (N²/log log A) N A/M
    ≪ 2^(4H) A M H / log log A.

For M<√A use N=ceil(C(M^(2/3) H^(1/3)+H)) and omit the sieve
saving. The sum of these smaller bands costs
O(2^(4H) A (√A H + H³)). Thus the union of all candidates can
supply A/2 bits at only O_ε(A/(log log A)^(1−ε)) exponents,
by summing the geometric series and dividing by A/2.
Elsewhere at least A/2 bits must come from the earlier categories,
so the large-D bound forces (1).

[Local Lean checks](ForkSieve.lean) cover the two determinants,
graph uniqueness and the one-hit inequality ([axioms](ForkSieve.log)).
[Finite tests](check_fork_sieve.py) check complete graph counts,
character sums numerically, the exact CRT counts and divisor bounds
([results](fork_sieve.log)). These do not formalise the analytic
estimates or the final asymptotic argument.
