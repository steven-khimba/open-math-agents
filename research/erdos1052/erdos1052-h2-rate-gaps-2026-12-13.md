# Gaps between terms restrict the branching of a repeated source

Take the [square-source forest](erdos1052-h2-square-scales-2026-12-13.md)
with X=p^e, p odd prime. Write H=log₂ X, T for the sum of all
binary costs including the source, I=∏ I_i and D=U∏ O_i.
There are m vertices below the source. The first estimate allows
all of these parameters to vary.

Expand the recurrence for IX as a signed integer sum of powers
of two, retaining the odd multipliers in the coefficients. Sort
the distinct binary exponents, including exponents whose terms
might cancel. For any consecutive pair v<u and any fixed ε>0,

    u−v ≤ H/e + εH + O_ε(1+m+log₂(DI)).                       (1)

Thus a repeated source cannot have large holes in its expansion.
This is a restriction on all adjacent gaps, not just the first
or last one.

## Proof

Every denominator in a monomial divides I by disjointness of the
subtrees. Each cleared term has coefficient of magnitude at most
DI. A term selects the vertices where the positive product was used
instead of −1, an ancestor-closed subset of the m+1 vertices. There
are at most 2^(m+1) terms. The unique empty choice contributes −I.
Let B=m+1+log₂(DI). The product of all equations gives

    IX ≤ 2^T D ≤ 2^(m+1) IX,

so T≤H+B. Write IX=L+R, with L containing the terms through v.
Then L is odd, |L|≤2^(v+B), and 2^u divides R. If R=0 then
H≤v+B so u−v≤2B. Otherwise |R|≤2^(H+2B+1).

Put g=gcd(|L|,|R|), necessarily odd. Divide the three terms by g
and move negative summands across the equality. The largest positive
term is at least IX/g and the radical of the primitive triple is
at most

    p I · (|L|/g) · 2|R|/(g 2^u).

Indeed the factor from IX/g divides pI, and all but one binary copy
in R/g can be removed. By the [constant form of abc](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean)
the log radical is at least (H+log₂ I−log₂ g)/(1+ε)−O_ε(1).
Comparing the two bounds and dropping the favourable gcd term proves
(1). The same proof allows grouping equal powers and deleting groups
with zero sum.

## The limiting shape

Return to bounded m and DI with X tending to infinity. Pass to the
subsequence of the [two-scale result](erdos1052-h2-square-constant-2026-12-13.md)
with e=2^h and rate λ_i=lim t_i/H. Order the positive-rate vertices
by ancestry, ignoring intervening zero-rate vertices. An ideal means
a subset containing all positive-rate ancestors of each member.
Every ideal lifts to an ancestor-closed subset by adding the necessary
zero-rate ancestors. Conversely every expansion term gives an ideal.
Consequently the limiting exponents divided by H are exactly

    { Σ_{i in J} λ_i : J an ideal }.

These include zero and one. Their largest consecutive gap is at most
1/e by (1), letting ε tend to zero. There must therefore be at least
e+1 distinct sums, hence at least e+1 ideals. In particular a chain
of r positive-rate vertices needs r≥e.

If there are only h+1 positive-rate vertices, more than half of all
subsets must be ideals. A chain of three would allow at most four of
the eight membership patterns, so the positive-rate forest has height
at most two. It is a union of isolated vertices and stars. A star
with k≥1 children allows fraction (1+2^(−k))/2 of its subsets.
Three stars give at most (3/4)^3 < 1/2, and two with one having
at least two children give at most (3/4)(5/8)<1/2. Thus apart from
isolates the possibilities are a single star or two disjoint edges.
The all-isolated case is allowed.

## The two four-descendant configurations

In the two minimal full-payment shapes of the linked note put
M_j=2^j−1. The slow index b satisfies b=o(H), while a and c have
positive rates with a+c=H+o(H).

* For p²=4 M_b M_a M_c−3 the rates are 0, min(a,c)/H,
  max(a,c)/H and 1 in the limit. The middle gap implies
  max(a,c) ≤ 3 min(a,c)+o(H).
* For p²=4 M_b (2^a M_c−1)−3 the rates are 0, a/H and 1
  in the limit. Both gaps must be at most 1/2, forcing
  a=c+o(H).

The latter follows directly as well: the consecutive gaps in
4 M_b 2^(a+c) − 4 M_b 2^a − (4 M_b+3) are a,c after absorbing
M_b into coefficients of log size o(H). The preceding proof uses
only those coefficient bounds and the odd constant term.

The script experiments/h2_rate_gaps.py checks the ideal classification
on all parent-before-child encodings up to eight vertices and the
two rate tests on 40,000 positive integer pairs. Neither necessary
region is empty. This does not yet exclude either configuration.
