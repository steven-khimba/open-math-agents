# Linear primes are unavoidable on every infinite return path

Work in the countable limiting odd ancestry of [Backwards5](Backwards5.md)
and its finite algebraic classes over ℚ from [Classes6](Classes6.md).
This is conditional on those deductions, including the truncated
Vojta input. Write λ_A for the height per degree in class A,
b_v for the base rate, H_v=e_v b_v, and c>0 for the terminal
payment. The sum of the base rates is at most C.

**Every class is a rational curve with one common rational pole.**
Choose a rational parameter at that pole, oriented to tend to
positive infinity. Every prime v in the class is an irreducible
polynomial up to scalar, with degree d_v=b_v/λ_A. Call v linear
if d_v=1.

On **every infinite simple backwards path**, infinitely many steps
leave a linear prime for a supplier in a class of strictly smaller
λ. Removing the linear primes leaves no infinite simple backwards
path. In fact every vertex then has only finitely many remaining
ancestors. Moreover

    Σ_{v linear} H_v = ∞,       Σ_{v linear} b_v ≤ C.

The necessity holds throughout the graph, even if the terminal
itself is nonlinear. No upper bound on the size of one class is
assumed.

## Why the slack plus binary contact is strictly positive

On any of the fixed models below whose field contains an ancestor,
let the budget be normalised truncated count minus log canonical
height plus normalised boundary proximity at 2. This budget is
strictly positive. Indeed if it were zero, expose that ancestor's
shift and follow a fixed finite directed path to the terminal.
The rules of [RamificationDepth](RamificationDepth.md#a-local-estimate-with-a-positive-initial-cost)
never increase this budget. Each new transcendental prime is already
covered, and finite pullbacks have effective log discrepancy.
Expose the terminal shift q₀+1. Its binary order has positive rate,
so on this fixed resolution one reduced component has strictly
positive local cost at 2. That cost plus final slack is at most
initial budget, impossible. Strictness here need not be uniform.

Apply this first on the smooth curve of a class to the reduced
union of all poles of the prime coordinates. Its count and binary
contact are negligible by integrality. Thus (2−2g−deg poles)λ>0.
There is just one rational pole and the genus is zero. In a
rational parameter T with that pole at infinity every prime is a
polynomial. The denominator of T divides a fixed integer by the
rational root theorem applied to one prime polynomial minus its
integer value. Every nonconstant factor would have positive rate
and bounded denominator. Two such factors cannot multiply to a
prime up to a fixed scalar. This proves irreducibility. Positivity
of each leading coefficient follows from the chosen orientation.

For two different classes A,B take the product of their curves
as in [Classes6](Classes6.md#the-cost-of-crossing-between-two-classes).
One may expose arbitrary finite lists of shifts and prime coordinates
on each curve. On a curve each new reduced point adds at most
its height minus proximity at 2 to the count, up to bounded error.
Thus each factor's budget is at most its λ. On the product the
proximities add while the count loses each shared prime once.
Hence if W is the set of positive-rate primes whose reductions
are covered on **both** marked curves, then

    Σ_{v∈W} b_v < λ_A + λ_B.                                        (1)

Apply to finite subsets first. The strict gap can depend on the
chosen marks, which are fixed in this assertion.

## The linear crossing rule

If u in A supplies v in B distinct from A then d_v λ_B < λ_A+λ_B.
Thus whenever λ_A ≤ λ_B, v is linear and is the only recipient
in B hit by A. In fact there is no payment from B to A in return,
since it would also cost at least λ_A in (1). For a fixed t>0
take all classes with λ>t. This is a finite set. Every payment
entering it hits a linear prime. Two distinct outside classes
cannot share two such primes by (1) on the two outside curves.
If b_v ≥ 2t even two outside classes sharing v are impossible.

Along every simple backwards path λ tends to zero by summability
of b, so strict decreases occur infinitely often. Between different
classes a step leaving a nonlinear prime strictly increases λ.
In particular, from a nonlinear prime of class scale t a backwards
path staying nonlinear has at most C/t distinct vertices in its
entire reachable set. This proves the claimed finite closure.

For the divergence assertion use the cycle-deleted walk of
[Backwards5](Backwards5.md#occupation-bound). It visits infinitely
many linear primes and each expected visit count is at most H_v/c.
Summing proves the claim. In fact the sum of incoming weights
at linear primes **from strictly smaller classes in λ** is infinite,
by the same argument applied to the traversed edges. Each edge has
expected traversals at most w_uv/c. Since all repeated-copy costs
are summable, the divergence persists for single-copy edges.

## Several smaller classes at the same target

For 0<δ<1, the field generated over ℚ by **all** supplier classes
A of a given v with λ_A ≤ (1−δ)b_v has transcendence degree
strictly below 1/δ. More generally, for any independent selection
of such class parameters,

    Σ_A (b_v−λ_A) < b_v.

Indeed for r independent parameters form the product of r curves,
marking the shifts that pay v. The budget argument is unchanged,
and the shared prime v now saves (r−1)b_v. Strict positivity gives
the displayed inequality. A maximal independent selection has
cardinality equal to the rank of the whole collection. This
also holds if payment is replaced by any nonzero order at v of
a rational function on the source curve. Mark its zeros and
poles instead of the shift. There need not be a bound on the
number of classes in a field of the resulting rank.

## Internal payments into real zeros

Write P_v for the prime polynomial. On an internal edge u→v
the polynomial P_v divides P_u^e_u+1 by irreducibility and the
Bézout identity at the moving prime v. If P_v has a real root,
then e_u is odd and P_u takes value −1 there. Consequently P_v
divides P_u+1. In particular P_u has a real root further to the
right than the rightmost root of P_v. Different recipients give
nonassociate polynomials by primality of their evaluations.
Thus all internal payments to recipients with a real zero cost
at most Σ b_u ≤ C, even counting multiplicities. Indeed the
lifting identity at a large odd v gives ν_v(X_u+1)=ν_v(u+1)
since e_u is fixed and u≡−1 modulo v. Hence almost surely
only finitely many of these transitions occur on either walk.

## Two linear suppliers cannot share a larger prime

Fix a class A and a target v with b_v>λ_A. At most one linear
prime in A supplies v. In fact suppose two do, say u and
r=αu+β with α positive rational and β rational. Modulo v the
two shifts vanish, so the two rational polynomials

    Y^e_u + 1,      (αY+β)^e_r + 1

have a common irreducible factor whose value at u is divisible
by v. This follows by Bézout, with denominators bounded. Its
degree exceeds one since log u/a tends to λ_A. At a complex
root ζ both ζ and αζ+β are nonreal roots of unity of even order.
If β=0 then α=1 by absolute values. Otherwise

    1 = α² + β² + αβ(ζ+ζ^−1).

Thus ζ+ζ^−1 is a rational algebraic integer strictly between
−2 and 2, and the same holds for the second root by inversion
of the affine map. The trace −1 gives odd order three and is
excluded. The remaining possibilities have imaginary parts of
absolute value 1 or √3/2. Their ratio α is positive rational,
so the imaginary parts agree and the traces agree too. Again
α=1 and β=0, contradicting distinctness.

It follows that across **all** classes, at most one linear
supplier of base rate ≤b_v/2 can pay any v. Indeed two different
classes would contradict (1). Such an edge pays one copy since
the abc repeat bound at u is b_u<b_v. These edges therefore
cost at most C globally.

## A bounded degree version by the trace pairing

Fix a target v and a positive integer D. Among suppliers u with

    b_u ≤ b_v/2,       d_u ≤ D,

there are at most O(D log(2D)) distinct ones, uniformly in v and
the algebraic classes. All pay one copy. Thus for any fixed D
the total weight of such edges is finite over the entire graph.

Indeed all these suppliers are in one class A by (1). Reduce its
parameter T at the moving prime v. The resulting element α in
the ultraproduct of the residue fields is algebraic over ℚ
since any one of the supplying polynomials satisfies
P_u(α)^e_u=−1. If its degree is m then m λ_A ≥ b_v by evaluating
the minimal polynomial at T. Each d_u≤m/2, so the roots of
unity P_u(α) are distinct. They span a rational subspace of
dimension at most D+1.

Here is the elementary bound used on that subspace. Given N
distinct roots of unity, take the Gram matrix using the
normalised trace of x times the complex conjugate of y in a
common cyclotomic field. A ratio of order n contributes
μ(n)/φ(n), by summing the primitive n-th roots. The trace of
the matrix is N. Each row has sum of squares O(log(2N)).
For n≤N² bound it by Σ 1/φ(n), since there are at most φ(n)
ratios of that order. This sum is O(log(2N)) by expanding
n/φ(n)=Σ_{d|n} μ²(d)/φ(d) and using convergence of
Σ 1/(d φ(d)). For n>N² each entry squared is ≤2/N² since
φ(n)≥√(n/2), immediate on prime powers and multiplication.
Cauchy–Schwarz on the eigenvalues gives rank ≫ N/log(2N).
This proves the asserted bound.

## Products sharpen the bound for a jump in base size

For any integer k≥2 let N count the suppliers u with d_u≤D and
k b_u < b_v. Then, with an absolute constant,

    binom(N+k,k) ≪ (1+kD) log(2+kD).                                (2)

Indeed all monomials of total degree at most k in the N supplier
polynomials are distinct by unique factorisation, including the
empty product. Each has degree strictly below m, so evaluation
at α preserves distinctness. Their values are roots of unity in
the span of 1,α,…,α^(kD). Apply the same trace argument. In
particular for k=2 the count is O(√(D log(2D))). For general k
one may take D ≤ b_v/(kλ_A) as an upper bound on the degrees
up to integer rounding. If N≥k the ratio b_v/λ_A must therefore
be at least a constant times 4^k/k^(3/2), by the central binomial
bound. Thus a large jump shared by many primes requires an
exponentially finer class scale.

On either walk of Backwards5 the expected number of steps with
k b_u < b_v and d_u≤D is at most C/c times the maximum count
in (2), by the edge occupation bound. In particular for each
fixed D, almost surely only finitely many steps more than halve
the base rate backwards while entering degree ≤D. The argument
still allows an infinite succession of moderate drops, or
arbitrarily large degrees at the large drops. Neither the linear
crossing rule nor (2) resolves those alternatives.

[Exact arithmetic checks](check_linear7.py) compare trace Gram
ranks with power-basis ranks on 177 families of roots of unity
of orders dividing integers up to 60. They also check 4,096
rational slope and trace choices in the affine argument.
[Output](linear7.log). These finite checks do not address the
geometric input or existence of a limiting graph.
