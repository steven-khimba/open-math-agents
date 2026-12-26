# Removing repeated powers from trees with two retained payments

Let a=ν₂(n) in a unitary perfect number. Use the trimmed trees of
[ForkRigidity](ForkRigidity.md) with up to two full binary payments
marked in each branch, comparable or incomparable. Write T for the
sum of marked exponents in one tree, F=a+1−ΣT, and J for the sum
of log(full power / incoming edge) over all trimmed vertices. Put
B=F+2J. Logs are binary.

**Result.** With the rational abc input below, uniformly in the
tree and marks, the total retained weight on trees containing any
odd vertex of exponent greater than one satisfies

    Σ_{nonsimple trees} T ≪ B (a/log a)^(2/3) + a^(3/4).             (1)

Thus B=o(a^(1/3) (log a)^(2/3)) forces (1−o(1))a bits on trees
consisting entirely of primes occurring once in n. In particular
this conclusion holds at prime a as well as at powers of two.
A positive proportion on nonsimple trees requires the stronger
lower bound B ≫ a^(1/3) (log a)^(2/3).

Without abc the same estimate holds for nonsimple trees with
one mark or two marks whose sizes have ratio bounded by any
fixed constant, with the implied constant allowed to depend
on that bound. The remaining cases include large collections
of entirely simple forks, so (1) does not prove finiteness.

## An elementary two-variable perfect-power count

Fix M≥1 and an integer e≥2. Consider a polynomial

    P(X,Y)=G(αX−β)(γY−δ)−R = AXY−BX−CY+D

with positive integers G,α,γ,R and nonnegative β,δ, at least
one positive. Suppose the expanded coefficients have absolute
value ≤2^L. For H sufficiently large in terms of M,e, with
L≤H/100, there are O_{M,e}(1) pairs

    H≤i,j≤MH,    α2^i>β,    γ2^j>δ,    P(2^i,2^j)=x^e>0           (2)

with x a positive integer. No primality or order restrictions
are needed. The bound is uniform in the coefficients.

### Forcing an exact interpolation

Write X=2^i, Y=2^j. For t=(−BX−CY+D)/(AXY) we have
|t|≤3·2^(L−H). Expand (1+t)^(1/e) to fixed degree
k=ceil(4M+10), then multiply by (AXY)^(1/e). The Taylor
remainder in x is at most

    O_{M,e}(2^((2MH+L)/e) (3·2^(L−H))^(k+1)) < 2^(−2H).

The approximant is a real linear combination of the columns
2^((i+j)/e−mi−nj), 0≤m,n≤k. Separate the e² residue classes
of (i,j) modulo e and cover the range by boxes of side εH
where ε>0 depends only on M,e. On each box scale each column
by the reciprocal of its smallest entry among the solutions.
The resulting entries are integer powers of two between 1 and
2^((2k+2)εH), since exponent differences are integers.

Take any independent subset of the scaled columns spanning their
column space, of size r≤(k+1)². Append the column of integers x.
Every (r+1)-row determinant is an integer. Subtract the approximant
from the last column. Its determinant now has absolute value at most

    (r+1)! 2^(r(2k+2)εH−2H) < 1

for ε=1/(4(k+1)²(2k+2)) and H large. Hence x is exactly in
the span, also when the number of rows is just r. Using
z=2^(i/e), w=2^(j/e) there is one Laurent polynomial Q per box
and residue class, a combination of z^(1−em) w^(1−en), with

    Q(z,w)=x,      P(z^e,w^e)−Q(z,w)^e=0                         (3)

on every solution. The coefficients may be arbitrarily large.

### Why there are only boundedly many points

Through any solution consider z=z₀t^u, w=w₀t^v for integers
(u,v)≠(0,0), t>0. The restriction of P(z^e,w^e) has a simple
positive zero. Indeed on the interval containing t=1 where both
brackets are positive, the log of their product times G is a
concave function of log t. Each summand log(U exp(rs)−V) has
second derivative −r² U exp(rs) V/(U exp(rs)−V)², using natural
logs here. If a varying bracket has a positive subtracted constant,
move towards its zero, stopping at the first zero of either bracket.
The log tends to minus infinity. Otherwise only a pure monomial
bracket varies, since at least one subtracted constant is positive.
Move in the direction in which it tends to zero. At t=1 the log
exceeds log R, so it crosses that level with nonzero derivative
by concavity. Thus the restriction cannot be an e-th power of
a Laurent polynomial. This proves that the difference in (3)
is nonzero, even on every such curve through a solution.

Combine like terms in (3). There are boundedly many monomials
with bounded integer exponents. At any zero the two largest
absolute terms have ratio between 1 and the number of terms.
For each ordered pair of terms this confines an integer
u'i+v'j, (u',v')≠(0,0), to an interval of bounded length.
Hence all points lie on boundedly many lines with bounded
integer normals. On each nonempty line use the direction
(u,v)=(v',−u') in the preceding paragraph. After clearing
negative powers, (3) restricts to a nonzero polynomial in t of
bounded degree, with a different positive t for each point.
This proves (2). The number of boxes and residue classes is fixed.

## Trimming and discarding small cases

Use W,V,D₀=log(WV) as in ForkRigidity, with W multiplying extra
inputs and V the remaining outputs. Then ΣD₀≤B+1. By the local
polynomial estimate of [TwoReturns](TwoReturns.md), since there
are at most D₀ unmarked vertices,

    T ≪ a^(2/3)(D₀+1)^(1/3)+D₀+1.

We can assume B≤a^(1/3)(log a)^(2/3), otherwise (1) follows
from ΣT≤a+1. Set L₀=(log a)/100 and U=(log a)². The trees with
D₀≥L₀ contribute O((B+1)(a/log a)^(2/3)). The additive one is
harmless in (1). Among the others, those meeting an odd base
≤8·2^L₀ number at most 8·2^L₀ by disjointness and cost
o(a^(3/4)). Every input left is whole. All remaining individual
outputs after taking out marks and tree edges are ≤2^L₀.

Zero cost gives a singleton or pair as in TwoReturns. The singleton
has first power 3. In a pair the terminal is a Mersenne prime and
the first power is 2^t(2^s−1)−1 with t≤2. Once small bases are
excluded it is 5 or 3 modulo 8, hence not a square. The unary
argument of [SimplePaths](SimplePaths.md#excluding-odd-factors-of-an-interior-exponent)
excludes any odd prime factor of its exponent. So these trees
are simple. There are at most B+1 other trees left.

For one mark, or two with smaller mark ≤U, keep just the larger
mark without changing any vertices. At most U additional bits
are charged to the remaining outputs. The one-mark polynomial
estimate gives T≪√(a(U+L₀+1))+U+L₀+1. Over B+1 trees this is
O((B+1)(a/log a)^(2/3)), as required.

## The lower arms

Both remaining marked exponents i,j exceed U. At a vertex whose
subtree has just one mark, expansion gives Q=A'2^h−E with
h=i or j, 1≤E<2A' and A'≤2^L₀. Each such subtree is a path.
The argument in SimplePaths excludes odd factors of the exponent
of Q. For a square, group by E and by h in intervals [T₀,3T₀/2)
from U upwards. At most one distinct square occurs per group by
the difference-of-squares calculation there, since L₀=o(U).
Thus O(2^L₀ log a) trees suffice to discard all repeated powers
on the lower arms, costing o(a^(3/4)).

## The common part

At any remaining vertex whose subtree has two marks, its full
power Q is a polynomial of the form (2). For incomparable marks
the two children of the join are the lower arms αX−β and γY−δ.
The join and the chain above it multiply their product by G and
subtract R>0. For comparable marks use X at the higher mark,
so its bracket is X itself and the second is the lower arm.
The chain starting at the higher mark again gives G and R.
In both cases R≤2G, Gαγ≤2^L₀, β≤2α and δ≤2γ, allowing a swap
of variables. Hence all expanded coefficients are ≤8·2^L₀ in
absolute value. The number of possible expanded tuples is O(2^(4L₀)).

Suppose Q=q^f with f≥2. For the unrestricted result the only
external input here is the [rational abc inequality](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L459-L467)
with fixed loss 1/10, as in [Height](Height.md). Its proof
was not rebuilt locally. Order i≤j, swapping the brackets if needed.
Write

    Q+(B' 2^i−D)=(A 2^i−C)2^j,

where B' denotes the expanded coefficient called B in (2).
The added term is positive: if B'=0 the constant D is −R.
The gcd removed is at most 2^(i+O(L₀)), but it need not be paid
in full. In fact the added term may share a power of q with Q.
If that power is g, dividing by g leaves the radical bounded by
q times (B' 2^i−D)/g times 2(A 2^i−C). Thus the loss of log g
in the radical covers the loss on the height side. We obtain

    0.9(i+j) ≤ (i+j)/2 + 2i + O(L₀+1),

since log Q=i+j+O(L₀). This gives j≤5i for large a.

If f is even take e=2 in (2). Otherwise take an odd prime e|f.
Any vertex strictly above the join or higher mark has only one
child and no mark, so the unary argument excludes this case.
At the join put w=q^(f/e). Since w+1 divides Q+1 and exceeds
the remaining multiplier, it contains one of the two lower
child primes. At the higher mark of a chain 2^h divides w+1
for its marked exponent h by oddness of e. In either case
log(w+1)≥min(i,j)−1. Thus e≤7 for large a. For the version
with a given ratio bound M one similarly has e≤M+3, without abc.

Cover min(i,j) by dyadic intervals from U to a+1. Apply (2)
with twice the ratio bound and L=L₀+3 on each interval, for
each expanded tuple and each allowed e. The resulting
O_M(2^(4L₀) log a) different Q suffice to cover all remaining
nonsimple trees since bases are disjoint. Their total weight is
O_M(2^(4L₀) log a · a^(2/3)(1+L₀)^(1/3))=o(a^(3/4)).
This proves (1).

[Lean](ForkPowers.lean) checks local algebra, curvature numerator,
scale comparison and the integer gap ([axioms](ForkPowers.log)).
[Finite controls](check_fork_powers.py) test the restrictions to
lines, expansions, dominant terms and rational Taylor approximations
([counts](fork_powers.log)). They do not prove the determinant or
global argument, which are written proofs.
