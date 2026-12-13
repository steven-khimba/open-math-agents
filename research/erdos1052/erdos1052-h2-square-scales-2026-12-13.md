# A growing square source needs two different scales

Let X=p^e be an odd prime power and take a finite descendant forest
as in the [odd-divisor argument](erdos1052-h2-forest-rank-2026-12-13.md),
this time without splitting the source. Thus

    X+1 = 2^t U ∏_{roots i} (x_i/I_i),
    x_i+1 = 2^t_i O_i ∏_{children j} (x_j/I_j).

The x_i are distinct full odd prime powers at distinct bases. The
packets x_i/I_i are integral and greater than one. Assume a bounded
number m of vertices and bounded odd product U ∏ O_i I_i. No binary
cost is bounded by hypothesis. Logs are binary.

**Result.** If X tends to infinity and e≥2, after passing to a
subsequence e is constant of the form 2^h with h≥1. At least h+1
vertices have t_i comparable to H=log X. In addition there is an
unbounded simple prime vertex with log x_i=o(H) immediately below
a vertex of log size comparable to H (possibly X itself). There
is also a forest root of log size comparable to H and cost one.
In particular m≥h+3. This gives finiteness of possible repeated
source powers with at most three descendants and bounded residuals,
allowing partial packets.

## A lower bound on the number of large costs

For now include t among the costs. Fix the shape by subsequence
and take limits λ_i of costs divided by H. Multiplication through
each subtree gives log x_i equal to the sum of its subtree costs
plus O(1), since every abundance factor is between one and two.
Thus the λ sum to one, and the log size ratios converge to subtree
sums. Pass also to a limit θ of 1/e.

For each positive cost rate λ keep the source and all vertices
with subtree sum at least λ. The kept set is ancestor closed.
Let M/N in lowest terms be the product of abundance factors
1+1/x on the kept rows including X. Then

    0 < (M−N)/M ≤ 2^(−λH+o(H)),   log M ≤ H+O(1).

The latter follows by cancellation: N divides X times the product
of kept I_i. The radical of MN divides 2p times the bounded residual
product times the product of the first omitted x_i on each branch.
The omitted subtrees are disjoint and every cost in them has rate
strictly below λ. Thus the log radical is at most

    (θ + Σ_{λ_i<λ} λ_i) H + o(H).

Apply the [constant form of abc](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean)
to N+(M−N)=M. Using rad(M−N) ≤ M−N and then letting the exponent
increment tend to zero gives

    λ ≤ θ + Σ_{λ_i<λ} λ_i.

In increasing order the first j positive rates therefore sum to at
most (2^j−1)θ. Hence θ>0 and we may fix e. If r rates are positive,
e≤2^r−1. This part applies also to a subtree taken as a new source.

An odd divisor d≥3 of the now fixed e would contradict the elementary
odd-divisor forest bound. To see that the split there is legitimate,
write P=p^(e/d) and split X+1 into P+1 and (P^d+1)/(P+1).
A root packet at q dividing P+1 can lose at most v_q(d) copies to
the second factor by odd lifting. Keep the portion in P+1, increasing
its I_i accordingly and leaving the other copies in the residual.
If the packet fits wholly in P+1 keep it there. Other roots go to
the second factor. All new residuals are bounded since d is fixed.
Thus e=2^h. This reasoning also shows any unbounded vertex with
odd exponent has exponent one after further extraction.

Now t=1 and every root prime is 1 modulo 4 since −1 is a square
there. Hence root costs are one. Some root has positive log size
ratio, distinct from the r≥h+1 positive cost vertices.

## The slower boundary cannot have fixed square class

Call a vertex fast if its subtree rate is positive. Freeze the first
nonfast vertices at their actual values and collapse everything below
them. Assume for contradiction that the product of these boundary
values has fixed square class along an infinite subsequence. Empty
boundary is allowed. All their logs are o(H). The odd residuals are
fixed after extraction.

Expand the recurrence for X from the fast vertices only. The unique
top term is

    L = c 2^T,     T = sum of fast costs including the source,

where c is the product of the retained odd multipliers and boundary
values divided by the corresponding packet denominators. Its rational
numerator and denominator have log size o(H). Every other term drops
the whole subtree of at least one fast vertex, so for some fixed δ>0

    X = L(1+E),    |E| ≤ 2^(−δH),

and E is a bounded sum of powers of two with rational coefficients
of log height o(H). Here and below a rational's log height is the log
of the larger absolute reduced numerator and denominator. Fixing T
modulo two gives L=d B² 2^(2 floor(T/2)), with fixed positive squarefree
integer d and rational B>0 of log height o(H).

Expand the positive square root using the binomial polynomial in E
through a fixed order J with (J+1)δ>2. The absolute error is below
2^(−H) eventually since log L=H+o(1). Each term is √d times a
rational of log height o(H) times a binary power with exponent an
integer linear combination of costs plus a bounded constant. Group by
the limit β of that exponent divided by H. Within each group the
exponents differ by o(H), so the combined term still has this form.
Drop negative rates, with total error O(2^(−εH)) for some ε>0.
Remove zero groups by subsequence. This gives

    √X = √d Σ_β Z_β + O(2^(−εH)),

where the distinct β are nonnegative, the largest is 1/2, and
Z_β = 2^floor(βH) times a nonzero rational of log height o(H).

If d>1 apply the [two-place Subspace Theorem](https://www.numdam.org/item/CM_1992__82_3_245_0.pdf)
to the vector (√X, Z_β) cleared by a common denominator of log size
o(H). At infinity take the approximation form and the Z coordinates,
and at two take all coordinates. For each cleared Z coordinate the
real and binary absolute values multiply to at most 2^o(H). The
cleared first coordinate is integral. Thus the product is at most
2^(−εH+o(H)), exponentially small in H while height is at most
2^(H/2+o(H)). Removing a common integer divisor cannot increase this
product. A fixed rational linear relation follows on a subsequence.
Dividing by the top Z coordinate forces both leading coefficients to
vanish by irrationality of √d. The remaining distinct rates preclude
a nonzero relation.

If d=1 the approximation must be exact eventually by clearing its
small denominator. To rule this out, rescale each multiplier 2^t_i
by s^λ_i for positive real s, holding all frozen terms fixed. Every
term of rate β in the square-root expansion scales by s^β (use
s^(1/2) for the leading square root). After squaring the exact
identity and subtracting the original recurrence, group terms by
rate. Each nonzero group has magnitude 2^(βH+o(H)) by the same
common-denominator argument, so the largest nonzero group could not
cancel. There are finitely many groups, hence eventually each is
zero and the rescaled recurrence is a square for every s>0.

This is impossible. At s=1 all retained rows are positive. As s
decreases towards zero, some positive-rate multiplier tends to zero
and its row must turn negative since all descendants stay bounded.
At the first zero any parent would already be −1, so the source
itself must be first. Its derivative is strictly positive there:
all descendants are positive there and the product rule propagates
a positive derivative from a positive-rate multiplier. The source
therefore changes sign.

The boundary product must consequently have unbounded squarefree part.
With boundedly many distinct prime powers this requires an unbounded
odd-exponent boundary vertex. By the subtree argument it is simple.
It is separate from the fast root and the positive cost vertices,
giving m≥h+3 as claimed.

The finite script experiments/h2_square_scales.py checks leading
degrees, sign-changing roots and omitted subtree sums on 4,129
synthetic trees with zero-one rates. It does not check the external
theorems or establish the asymptotic result in Lean. The argument
leaves unbounded residuals, growing forests and genuine two-scale
families unresolved.
