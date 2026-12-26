# Perfect powers in trees with any fixed number of comparable payments

Use the notation of [ForkPowers](ForkPowers.md), allowing up to k
marked vertices per trimmed tree for any fixed k≥1. Fix M≥1. Call a
nonempty tree balanced if its largest marked exponent is at most M
times its smallest. Write a=ν₂(n) and B=F+2J as before. All logs
are binary except where indicated.

For unitary perfect n with a large, the total marked weight on balanced
trees containing a repeated odd prime satisfies

    Σ T ≪_{k,M} (B+1)(a/log a)^(k/(k+1)).                         (1)

This written argument uses no abc input. There is no restriction
on how the marked vertices branch or on the other trees. If balanced
trees with a repeated prime account for a positive fraction of a, then
B ≫ a^(1/(k+1)) (log a)^(k/(k+1)). This leaves both entirely simple
trees and widely separated marks uncontrolled.

## A uniform counting lemma

Start with any finite rooted tree with d≥1 marks labelled 1,…,d,
all leaves marked. At each vertex form the polynomial

    P_v = O_v X_v ∏ P_child − 1,

with positive integer O_v and X_v the associated variable at a mark,
or 1 elsewhere. Write P for the root polynomial. It is multi-affine,
with leading coefficient A=∏O_v on the product of all d variables.
Suppose all coefficients have magnitude ≤2^(H/100). For fixed e≥2,
there are O_{d,M,e}(1) integer vectors h in [H,MH]^d with all rows
positive at X_i=2^h_i and P=x^e for a positive integer x. The constant
is independent of the tree and coefficients. Take H sufficiently large,
as bounded H is immediate.

### The geometric step

Through any such point put X_i(s)=2^h_i exp(u_i s) for a nonzero
real vector u. Reverse direction if necessary so that a deepest
varying mark has negative slope. Its descendants are constant and
its own row reaches zero in finite positive time. Hence the interval
from zero on which all rows stay positive has a finite right endpoint b.
All rows are continuous and finite there. A nonroot row cannot vanish
at b since its parent would equal −1. Thus only the root vanishes.

On [0,b) the natural logs of the rows are concave by induction.
Indeed g_v=ln(P_v+1) is affine plus the sum of the child logarithms,
and y ↦ ln(exp(y)−1) is increasing and concave on y>0. At the root
g extends smoothly through b, with g(b)=0 and g(0)>0. Consequently
g'(b)≤−g(0)/b<0. The root has a simple zero. In particular P cannot
agree identically on this line with the e-th power of any finite
sum of real exponentials.

### Interpolation and counting

As in [the two-variable argument](ForkPowers.md), write
P=A 2^(Σh_i)(1+t). Then |t|≤2^d 2^(−0.99H). Taylor expansion of
(1+t)^(1/e) to degree K=ceil(4dM+10), followed by multiplication
by (A 2^(Σh_i))^(1/e), approximates x with error below 2^(−2H).
Indeed the error is O_{d,M,e}(2^((dMH+H/100)/e)|t|^(K+1)).
The columns are 2^((Σh_i)/e−m·h) with 0≤m_i≤K.

Split by coordinate residues modulo e and boxes of side εH where
R=(K+1)^d and ε=1/(4Rd(K+1)). Scale each column by its minimum
on the solutions in a nonempty box and residue class, dividing by
that minimum. Entries are integers ≤2^(d(K+1)εH). Take r independent
columns spanning these columns and append x. Every minor of order
r+1 has magnitude at most (r+1)! 2^(rd(K+1)εH−2H)<1 by subtracting
the approximant. Hence x lies in the span. With z_i=2^(h_i/e) we get
a Laurent polynomial Q in the monomials ∏ z_i^(1−em_i) such that

    G(h) = P(z₁^e,…,z_d^e) − Q(z)^e = 0

at every solution in the class. It is an exponential sum with boundedly
many terms c_v 2^(v·h/e) and integer vectors v of bounded size.

Start with the full space and recurse on affine subspaces containing
solutions. In positive dimension G cannot vanish identically on the
subspace by the geometric step along any line through a solution.
Combine terms whose vectors differ by a normal to the subspace,
absorbing the constant ratios into their coefficients. Remove zero
coefficients. At a solution there must be at least two surviving terms.
The two largest in magnitude have ratio between 1 and the number of
terms. For each ordered pair v,w this places the integer (v−w)·h in
an interval of bounded length, regardless of the coefficient ratio.
Each possible integer gives a proper hyperplane section since v−w
is not normal. The branching number is bounded at each of at most d
steps, and a point contains at most one vector. This proves the lemma.

## Counting trees

Write D=log(WV) as in [ForkRigidity](ForkRigidity.md). Multiplying
the row identities over each tree cancels the internal edges regardless
of k, so ΣD≤B+1. Every unmarked row costs at least one bit. By
[TwoReturns, local estimate](TwoReturns.md), with ρ=k/(k+1),

    T ≪_k a^ρ (1+D)^(1−ρ) + 1+D.

Set L=(log a)/(100(k+1)2^k), U=(log a)^2. Trees with D≥L satisfy
(1) in total by summing this bound. Among the rest at most 8·2^L
trees contain a base ≤8·2^L by disjointness. Their contribution is
o((a/log a)^ρ) by the same estimate. All remaining inputs are whole,
since any incomplete input contributes at least its base to W.

For balanced trees with minimum mark ≤U we have T≤kMU.
There are at most B+1 trees with D>0 since WV is integral. For D=0
all vertices are marked and O_v=1. There are boundedly many shapes
and O_{k,M}(U^k) choices of marks, each determining the root power
and thus at most one tree. These contributions satisfy (1).

In each remaining nonsimple balanced tree choose a deepest repeated
vertex with power q^f. Every child is a prime occurring once.
Its subtree has d≤k marks with minimum h>U. Its polynomial above
has coefficient sum in absolute value at most 2^(2L+k), since
each row costs at most a factor 2O_v in this norm and there are at
most L+k vertices. Also log(q^f)≤kMh+L, by dropping the subtractions.

If f is even choose e=2. Otherwise choose an odd prime e dividing f.
Then w=q^(f/e) satisfies w+1 dividing q^f+1. At a marked vertex
the entire binary factor divides w+1 by oddness of the alternating
quotient. At an unmarked vertex w+1>O_v, so it contains a child
prime. Each child has size at least 2^h−1. Follow a path down to the
first mark, whose row has at least this size. Moving back up,
each unmarked multiplier is even so the size never decreases. Thus
log w≥h−2 and e≤2kM+2 for large a.

Group h dyadically from U. The lemma applies with ratio 2M and
coefficient bit bound 2L+k≤U/100 for large a. For each d the number
of expanded polynomials is at most 2^((2L+k+2)2^d). A polynomial
with several representations can use any representation positive at
a given solution for the geometric step. Hence the number of possible
q^f is O_{k,M}(a^(1/(50(k+1))) log a). Distinct trees give distinct
powers. Multiplying by the local bound for D<L gives o((a/log a)^ρ).
This proves (1).
