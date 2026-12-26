# The strip bound for blocks with internal transfers

The [compressed tree argument](TreeStrip.md) checks out. In
particular composing two unary links gives the positive odd
subtraction AE+BF, and all discarded subtrees cost only o(a)
bits in aggregate. The condition on the **sum** away from the
exceptional vertices matters. Small individual steps alone do
not justify that compression.

Here is a further written consequence. It permits unbounded
branching, merging and cycles **inside** a block, with no charge
for the individual internal payments. A second version permits
large cut errors assembled from many small coefficients.

## The cut formulation

Keep the assumptions on a and the seed full power Z of rate z in
TreeStrip. Choose disjoint nonempty sets of odd rows, excluding
the seed, arranged as a bounded forest of blocks. On each forest
edge take a product Q_w of payments from the parent block to the
child block w. Root products come from the seed. Use disjoint
payments, with the root products pairwise coprime. Let I_v,O_v be
the products of all remaining odd inputs and odd outputs across
the boundary of block v, respectively. Include inputs from 2 in
I_v. Assume log(I_v O_v)=o(a) for each block. Let

    s_v = Σ_{p in v} ν₂(X_p+1),           X_p=p^ν_p(n),
    h_v = min_{p in v} log X_p,
    B_v = 2^s_v O_v ∏_{w child} Q_w − I_v Q_v.

Logs are binary. Then

    Σ_{all blocks} s_v ≤ (z(1−z)+o(1))a

under **either** of these hypotheses, which may be mixed by block.

1. h_v ≥ log Q_v − o(a).
2. The binary digits of B_v are supported on boundedly many
   intervals of width o(a). Their locations are unrestricted.

The second hypothesis also follows if B_v is a sum of positive
integer multiples of powers of two with subexponential term count,
all coefficient logs o(a), and the exponents in boundedly many
intervals of width o(a). Group by interval and take out the
smallest shift. To see the digit formulation even with carries,
each group then occupies width o(a) and adding boundedly many
groups extends the occupied intervals by only a bounded amount.

In particular for **one** block receiving a product Q of any number
of payments from the seed and negligible other inputs and odd
outputs, a violation of the quarter bound forces both a row
exponentially smaller than Q and a cut difference B with digits
on arbitrarily many separated scales. No restriction is placed
on the distribution of binary costs within the block.

## Reduction to positive subtractions

Internal transfers cancel exactly. Thus

    1+B_v/(I_v Q_v) = ∏_{p in v} (1+1/X_p) ∈ (1,2].

Consequently B_v is a positive odd integer and

    B_v ≤ 2 I_v Q_v (a+1) 2^(−h_v).

This follows by bounding one minus the reciprocal abundance
by the reciprocal sum. There are at most a+1 odd rows. Hence
hypothesis 1 gives log B_v=o(a), a special case of 2. Also
log Q_v equals s_v plus the sum of child log sizes up to o(a),
with no error proportional to the block size. Summing over the
forest recovers the binary cost from the root log sizes. Remove
zero-rate subtrees by absorbing their outputs into O_v, taking
subsequences fixing the limiting rates first.

Write each B_v as a bounded sum of positive small integer
coefficients times powers of two by grouping the digit intervals.
Use the weight group of TreeStrip enlarged by these shift rates.
Every remaining Q_v has positive rate D_v, with

    D_v = rate(s_v)+Σ D_w.

Here rate(s_v) means the limit of s_v/a. Replace each shift by
its Laurent monomial with coefficient in the small field K.
The formal subtraction polynomial B_v has positive coefficients
and weights in [0,D_v], because B_v≤I_v Q_v. Its constant term
is a binary unit since B_v is odd. At most the weight-D_v term
can cancel the leading term of the product. The difference of
their coefficients is strictly positive in K. Indeed the actual
evaluation Q_v is positive of rate D_v, and lower weight terms
cannot realise that rate. The constant term of Q_v is a binary
unit by induction, since if s_v=o(a) the prefactor 2^s_v O_v
is even. This proves the required support and top coefficient
facts for each block, even with a top-weight subtraction.

The Laurent strip and jet arguments of TreeStrip now apply to
the root products. Under strict failure of the bound the root
polynomials involve only the variable T of weight 1/d, and
each irreducible factor divides c(1+uT^d)^j−1. The nonconstant
subtractions prevent direct descent by factoring I_v Q_v+1.
The next step repairs this.

## Descent by a positive reciprocal expansion

Divide Q_v by its leading monomial including its coefficient,
calling the result F_v. Write U=∏ F_w over the children.
Normalising the product before subtraction gives

    F_v = (U−c₀−E)/(1−c₀),

where 0≤c₀<1 and E is a sum of positive coefficients times
strictly negative weight monomials. Each weight k<D_v in B_v
contributes a term of weight k−D_v. In particular E contains
weight −D_v. With W=1/U the exact formal expansion is

    1/F_v = W ∑_{n≥0} [(c₀(W−1)+EW)/(1−c₀)]^n.

All sums are locally finite above every fixed weight since there
are only finitely many generating negative shifts. By induction
every coefficient on the right is nonnegative, the constant is
one, and every negative shift from every descendant's E occurs
with a strictly positive coefficient. The reciprocal expansion
of a root involving only T can have only multiples of 1/d as
weights. Uniqueness therefore forces every D_v and every shift
in B_v to be a multiple of 1/d in rate, and then the same holds
for s_v/a in the limit. The group has rank one. This argument
prevents an internal irrational shift from being lost by
cancellation against the subtraction at a higher block.

## Real and complex roots

Write n_v=dD_v. At a positive real argument R above the largest
child root, Q_v(R)/R^n_v is strictly increasing with positive
derivative. Indeed it is a positive constant times a product
of positive increasing normalised child values, minus a sum
of positive multiples of nonpositive powers of R. The subtraction
includes a strictly negative power from the constant term of
B_v. Its leading limit leaves a positive constant. The numerator
of Q_v is negative at the largest child root, or at zero for a
leaf. This proves existence and simplicity of its largest positive
root r_v and positivity above it.

For complex x with |x|=R≥r_v, the triangle bound
|B_v(x)|≤B_v(R) and induction on the child factors give
|Q_v(x)|≥Q_v(R). The constant-coefficient argument of TreeStrip
places every root of every root polynomial on the same circle
of radius r, with (x/r)^d=1. Equality now descends through the
products and subtractions. In particular |B_v(x)|=B_v(r)
forces every monomial of B_v to have positive real phase, since
its constant term is positive. Equality in the reverse triangle
bound then forces the product before subtraction to have the
same phase. Recursing shows (x/r)^k=1 for every positive exponent
k in any B_v and every binary prefactor of that tree.

Let g be their gcd. Conversely these rotations preserve the tree.
The root polynomial has exactly g simple roots, so its degree
is g and g divides d. This recovers precisely the binomials of
TreeStrip. Their common positive root excludes two coprime root
products. With one tree the weight group gives gcd(g,d)=1 and
hence g=1. The same single-child discriminant argument finishes
the contradiction. This proof assumes the strip and discriminant
arguments cited in TreeStrip. No arbitrary digit-density estimate
for the cut errors has been proved.
