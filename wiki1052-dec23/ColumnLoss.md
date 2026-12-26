# A two-step loss estimate with a growing number of frequent primes

Use the return paths of [ReverseColumns](ReverseColumns.md), with
binary logs. In a unitary perfect n start at p with N=ν_p(n) log p,
take paths back to p with nonempty disjoint odd interiors, distinct
bases and no internal p. Every edge carries all copies of its target
in its supplier's full power plus one. Write H for the log of the
last payment on each path and J for the sum over interior vertices
of log(full power / incoming payment). Define

    B=N+1_{p=2}−∑H+2J,        t=log log N.

For fixed 0<δ<1/2, let S consist of odd primes up to N^δ, other
than p, receiving payments from at least N^(1/2−δ) distinct odd
primes that occur once in n. Add p to S if p is odd. Put l=|S|.

## Growing range

Suppose 1≤l≤t^(1/16). If any odd prime q≤(log t)/8 with 2 a
primitive root modulo q is missing from S, then, uniformly,

    B ≫_δ √N · 2^((t+t^(1/9))/(2(l+1))).                          (1)

The first part of the exponent gives (log N)^(1/(2l+2)).
The extra factor tends to infinity uniformly even at the upper
end of this growing range. For fixed l the earlier result has
a stronger gain. For l=0 use [EndpointInterval](EndpointInterval.md).

For example at p=2 the missing-prime condition holds if even one
of 3, 5, 11 or 13 has fewer than N^(1/2−δ) simple odd suppliers
and N is sufficiently large. More generally, if B is below the
bound with its implied constant, **every** primitive-root prime
through (log t)/8 must have that many suppliers, unless it is
the odd starting prime itself. This alternative needs no assumption
on the distribution of primitive roots.

There is also a distribution-dependent corollary. Write π₂(x) for
the count of these primes up to x. The missing-prime condition is
automatic when l<π₂((log t)/8). Under the positive relative density
input recorded in [ArtinForest](ArtinForest.md#inputs-and-provenance),
this covers every l≤c log t/log log t for some absolute c>0
by the prime number theorem. The external proof of that input
has not been rebuilt here. Neither this corollary nor (1)
excludes high frequency at all the indicated primes.

## 1. Exact two-step control

This part holds for any finite set S of l≥1 odd primes and
any odd prime q outside it at which 2 is primitive. Define

    Δ=2^(1−q),     Y=2^(q+12)(l+1)²,
    ε=Δ/(1000(l+1)log Y),     σ=1−ε,
    S₀={r∈S : r≤Y},     M=q ∏_{r∈S₀} r.

Letters o are all positive even integers supported on {2}∪S.
On unit residues modulo M define T(x,y) as the sum of o^(−σ)
over letters for which ox−1=y modulo M. Write ||·||₁ for the
maximum absolute column sum. Then

    ||T²||₁ ≤ 1−Δ/2,        ∑_words (∏ o)^(−σ) ≤ 6M/Δ.             (2)

The sum includes every finite word that stays in the units
starting from some unit, including the empty word.

A column y with y=−1 modulo q is zero. At σ=1 and with just
the core S₀, all other columns sum to one by the
[Chinese remainder calculation](ReverseColumns.md#1-read-the-transition-matrix-by-columns).
In fact **at least Δ of this unit weight comes from x with
x=−1 modulo q**. To see it fix the odd part m of a letter.
For any i≥1 the number of sources on S₀ solving 2^i m x=y+1
is independent of i. At each r dividing m one has r−1 choices
if r divides y+1, and none otherwise. At each remaining r there
is one choice if r does not divide y+1, and none otherwise.
Modulo q the source is unique. Primitivity lets us choose
1≤i≤q−1 with 2^i m=−(y+1) modulo q. This one i has weight
at least Δ in the geometric sum ∑_{i≥1}2^(−i)=1. Sum over m.
The lower bound persists on adding letters or decreasing σ.

For general σ the nonzero column sum is exactly

    1/(2^σ−1) · ∏_{r∈S₀, r|y+1} (r−1)/(r^σ−1)
              · ∏_{r∈S outside S₀} (1−r^(−σ))^(−1).

It is ≤1+Δ/8. Indeed in natural logs the first factor and the
core together cost at most 4ε(l+1) log Y by differentiating
ln(r^σ−1) for σ≥0.9, including r=2. The remaining factors cost
at most 4l/Y since Y^ε≤2. The sum is below Δ/32, so the claimed
bound follows by exponentiation. In two steps the columns that
are zero contribute nothing, leaving at most
(1+Δ/8)(1+Δ/8−Δ)≤1−Δ/2. Summing even and odd powers in blocks
of two and counting at most M starting states proves (2).
This allows primes in S of arbitrary size, including primes
much larger than the modulus.

## 2. Uniform counting of endpoint exponents

Set L=2^((t+t^(1/9))/(l+1)), so log L ≫ t^(15/16) and
L=o(log N) uniformly. If B≤c₁√(NL), retain the collection of
[whole simple paths](ReverseColumns.md#2-applying-the-estimate-to-actual-paths)
there. Removing paths meeting a base ≤max(M,2^L) and those
paying outside S in the off-path odd factors costs o(N)
uniformly by disjointness. Indeed from the hypotheses on q,l,

    log(6M/Δ) = O(l(q+log(2l))) ≤ t^(1/10),
    ε ≥ t^(−1/4)

eventually. The removed weight is bounded by an absolute
constant times (M+2^L+2^L N^(1/2−δ))√(NL). At least N/3 remains.

For a fixed order of p modulo the first vertex and a fixed class
z as in ReverseColumns, the terminal prime plus one equals z x,
where x∈(1,2] comes from composing x ↦ 1+x/o on 2. All words
obey (2). Let r be the smallest prime of S and w=log r.
Fix the exponents of all other odd primes, at cost at most
(L+3)^(l−1) choices. The exponent j of r lies in an interval
of length at most (L+1)/w. The binary exponent is determined
by j and the fixed data. The points j w modulo one must lie in
a translate of the possible log x modulo one. We show that
there are at most

    O(L 2^(−t^(1/8)))                                              (3)

such j, with an absolute constant.

For clarity the two covering bounds used here are those of
[ReverseColumns §3](ReverseColumns.md#3-covering-a-small-interval),
with their constants kept visible. Put C=6M/Δ. At scale 1/D
the global count is O(C D^σ) intervals of length O(1/D).
For spacing η and an arc of length at most mη≤1/4, m≥2,
the local count at scale η is bounded by

    O(C m^σ) (2+lU)^(C₀(1+l+U/w)),    U=1+log(1/η),                (4)

where C₀ is absolute. Indeed, before the product passes 1/(mη),
record the prefix length ≤U and the prime and position of at
most U/w odd copies. For any one such pattern, different binary
exponents give intervals with disjoint interiors and length
≥mη, so only O(1) meet the arc after converting log coordinates.
The crossing letter up to product 1/η costs at most (1+U)^(l+1)
choices, then use the global cover on the remaining suffix.
Larger crossing letters fit in one interval per prefix. This
accounts for all l-dependence in (4).

If w≥2^(t^(1/8)), (3) follows by interval length. Otherwise
choose coprime b,d with 1≤d≤floor(√L), 0≤b≤d and
0<η=|d(w−floor(w))−b|≤1/floor(√L) by Dirichlet approximation.
If d≥2^(t^(7/16)), use the global cover at D=d. In any block
of d consecutive indices the points are within 1/d of a
translated grid of mesh 1/d. The count is O(C L d^(−ε)).
Here ε log d≥t^(3/16), which absorbs log C+t^(1/8).

For smaller d, [Matveev's real product bound, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
on r/2^floor(w) and 2, with exponents d and −b, gives
U≪w(1+log d) as in ReverseColumns. Therefore

    log(2+lU) ≪ t^(1/8),      1+l+U/w ≪ t^(7/16).

Take blocks of m=floor(L^(1/4)) indices in each residue class
modulo d, including partial blocks. The points have spacing η
on arcs of length at most mη≤1/4. Each interval of (4) contains
O(1) points, and the number of blocks is O(L/m+d)=O(L/m).
The resulting count is at most

    O(L) 2^(O(t^(9/16))−ε log m).

Since ε log m ≫ t^(11/16), this proves (3) also in this case.

## 3. Summing over orders

Each class contains O(L^l 2^(−t^(1/8))) paths, since the ratio
(1+3/L)^(l−1) stays bounded. By the [spacing bound](EndpointInterval.md#a-bound-on-the-weight-carried-by-any-one-u)
the total H per unit of class multiplicity is O(NL/log N),
with an absolute constant. Its separation margin is valid
uniformly since L=o(log N). The total surviving weight is thus

    ≪ N 2^(t^(1/9)−t^(1/8)) = o(N),

a contradiction. This proves (1).

## Scope and verification

[Lean](ColumnLoss.lean) checks the source choice given a generator
and the two-step matrix inequality ([axioms](ColumnLoss.log)).
The [exact replay](check_column_loss.py) tests the generator
choice and independently sums periodic columns at exponent one
([output](column_loss.log)). The analytic estimates and their
application to paths are written deductions. This is a lower
bound on a cost, with no established upper bound on that cost.

    bash check_column_loss.sh
    python3 check_column_loss.py
