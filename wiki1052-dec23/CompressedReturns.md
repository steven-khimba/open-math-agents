# Large binary payments require loss beyond two transitions

Use the full truncated Vojta input of [ReturnSurface](ReturnSurface.md)
and [SaturatedPaths](SaturatedPaths.md). These are proposed written
deductions, with no independent verification of the external proof
or the geometric arguments. Logs are binary.

Take a path of distinct prime bases in a unitary perfect n, starting
at P=p^f, H=log P, f→∞, with every later prime odd. The vertices
carry full powers X₀=P,…,X_l. For each transition let M_i be the
entire payment to the next prime and write

    X_i+1 = o_i M_i,    X_(i+1) = j_i M_i,    d_i=log(o_i j_i).

Fix C≥1 and assume log X_i≤CH. Let D_m be the sum of d_i after
omitting the m largest entries, or all if fewer. The endpoint
payment t=ν₂(X_l+1) is not part of this cost.

* If p is odd, for each fixed m, D_m=o(H) implies t=o(H).
* If p=2, D₂=o(a) implies t=o(a), with a=f.

Equivalently for each ε>0 a terminal payment ≥εH forces D_m≥δH
for some δ>0 depending on ε,C,m in the indicated ranges. This
applies on the canonical simple forest from 2 with C=1, j_i=1
and **no restriction on path length or on side branching**.
For a path there the d_i are the log factors left after following
the selected edge, including the first factor left in 2^a+1.
The bound concerns their sum after two deletions. It does not force
three individual transitions of linear cost.

For odd p this also settles the growing-exponent case of
[TreeTail](TreeTail.md#more-than-one-unrestricted-vertex) for any
fixed number of unrestricted vertices, with no independence test.
Indeed, if a mark pays ≥εH then the path to it has at most a fixed
number of transitions at marks, unrestricted vertices or branch
points, provided the tree is trimmed to those distinguished vertices.
After trimming, any removed subtree has no distinguished vertices.
Its entering payment has log at most the sum of its log O costs,
by multiplying the row equations and using I≥1. Absorb those
payments in the remaining O. The total log loss on all other
transitions is o(H). The height cap follows from the small total
extra inputs. Thus such a mark cannot exist.

## Compression

Break the path at the omitted transitions. In every remaining stretch
start at X and end at W. There are positive integers A,B and C₀≥0
with

    A W=B X+C₀,         A(W+1)=B X+C₀+A.

Start at (A,B,C₀)=(1,1,0). A step with j(W+1)=o W' updates this
triple to (Ao,Bj,j(C₀+A)). After s steps C₀≤sAB by induction.
The number of steps is o(H)+1 since every step except possibly
the first has o≥2. Thus all three coefficients, including C₀+A,
have log size o(H), even for an empty stretch. This gives a
positive affine shift at each break and at the final payment.
Write these shifts as F_i(X)=b_i X+c_i with positive integers of
log size o(H).

## Starting at an odd prime

At a break the next base q divides F_i(X). The full next row is
q^e, of log size O(H). The support argument below works even if
the missing input there is large.

Use the sequence model of SaturatedPaths with S={2}. Include the
finitely many small coefficients from the start by a transcendence
basis of their field over the rationals, using its zero and infinity
boundary. The starting power P is independent of these coefficients
by height. The initial count and local boundary cost at 2 are o(H),
and the log canonical bundle on the product of lines is trivial.
Finite extensions, resolution and exposure of a rational function
preserve saturation and negligible boundary cost at 2 as proved in
[SaturatedPaths](SaturatedPaths.md#enlarging-the-boundary). Expose
F_i(X) as such a function. For a transcendental next row use the
new line with zero and infinity boundary. Its only support is q,
already paid for by F_i(X), and it is odd. For an algebraic row
use the finite extension step. Iterate a fixed number of times.
The final F_i(X) therefore has 2-valuation o(H), as required.

In fact the same proof at **any** starting prime p applies to any
moving prime set S of total log o(H) avoiding p and the bases just
after the breaks. It bounds the total valuation weight on S in
all path successors by o(H) when S also avoids bases inside the
stretches, since their intermediate payments then cost only the
nonexceptional o_i. The condition on interior bases is needed for
this last sum.

## Starting at 2

Suppose t≥εa. If any base q immediately following a break has
log q=o(a), restart at its full power q^e if that power has log
comparable to a, using the odd-origin argument. Its exponent then
tends to infinity. More precisely choose the **last** such small
base after taking limits of all break base and power logs divided
by a. If its full power has log o(a), the following shift also has
log o(a), so it cannot lead to a next large base or to the terminal
payment. Thus every break base is large. Their exponents are
bounded by the cap and may be fixed. With no break the final shift
of 2^a has valuation o(a) by its positive constant term.

Write P=2^a. With two breaks the data are

    q | b₀ P+c₀,     r | b₁ q^e+c₁,     ν₂(b₂ r^d+c₂) ≥ εa,

where all b_i,c_i are positive with log o(a), and e,d are fixed.
With one break omit the middle step and use q in the final shift.

Use the small coefficient field k of ReturnSurface and valuation
v=lim ν₂/a. The generic-centre argument of SaturatedPaths applies
to these affine shifts verbatim. Each is a rational function of the
present coordinate and the small coefficients, which are included
at the outset. The initial valuation has centre P=0 generic over
the coefficient field. Each new prime has v=0. A transcendental
step has residue transcendental over the previous residue field.
Thus the last prime must be algebraic over the preceding field,
since its residue satisfies a nonzero polynomial with coefficients
in k. If q is algebraic over k(P), all coordinates therefore lie
on the curve of [VojtaChildren](VojtaChildren.md#a-curve-over-the-small-field).
In the parameter u>0 with P=λu^N they are polynomials, as are
the integer quotients. The polynomial b₀λu^N+c₀ is positive
for u≥0. Its factor q has positive leading coefficient and is
therefore positive on that half-line. The next positive affine
shift of q^e and its factor r have the same property. The final
shift has positive constant term and v(u)>0, impossible.

## The remaining surface case

Here q is independent of P and r is algebraic over k(P,q).
We detail the changes to the [surface proof](ReturnSurface.md).
On the product of the P,q lines use 0,∞ on both and the single
additional point b₀P+c₀=0 on the first. Equivalently replace P
by P'=b₀P/c₀. It still has height a+o(a), negligible log radical,
and archimedean log a+o(a) in the sense log|P'|=a+o(a).
The only support of q occurs in P'+1 up to the small denominator.
Thus the count is ≤a+o(a), and the base log canonical height is
a+o(a). The archimedean contribution of infinity still makes
μ(K)<0 on the resolved finite cover, exactly as in ReturnSurface.
Use its negativity lemma and the Euler derivative q∂/∂q fixing
k(P) for the two integers r and w=(b₁ q^e+c₁)/r.

In the Puiseux variable z=q^(1/N), the same finite-dimensional
derivative argument gives Laurent polynomials for r,w, with the
individual terms having log denominator o(a). Their product is
b₁ z^(Ne)+c₁. The lowest terms now multiply to c₁, of height
o(a), hence each has height o(a) and exponent zero. Every root
of the product is algebraic over k. The constants of the factors
are in k, so all coefficients are algebraic over k. For any term
αz^j, the rational sequence (αz^j)^N/q^j lies in k by relative
algebraic closure. Since log q ≫ a its q-order vanishes. Hence
N divides j and the coefficient belongs to k. This yields r∈k[q].
It is nonconstant because log r ≫ a. But the residue of q is
transcendental over k. Thus b₂r^d+c₂ has nonzero residue, the final
contradiction.

[Local Lean output](StrictReturn.log) checks the compression update
and a sign implication. [Arithmetic controls](check_strict_return.py)
cover 87 actual path segments and 25,000 synthetic steps
([output](strict_return.log)). They do not verify the surface argument.
