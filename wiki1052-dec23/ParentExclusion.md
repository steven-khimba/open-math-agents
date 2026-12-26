# A threefold radical bound for two concentrated binary shares

**[Strict threefold bound for two shares](StrictPair.md).** Under the same geometric inputs plus the summability argument of RadicalForest, two nearly total shares force log rad(n)≥(3+δ)a for some δ>0. A seed can send at most twice its log base rate to distinct seeds. [Lean arithmetic](StrictPair.log).

**Proposed conditional theorem for Erdős 1052.** Use the rational-point
truncated Vojta input and the written geometric deductions of
[TwoTerminalCircuit](TwoTerminalCircuit.md), [ReturnSurface](ReturnSurface.md)
and [SaturatedPaths](SaturatedPaths.md). These inputs have not been
independently verified. The new polynomial inequality is independent
of these inputs and has a [Lean proof](ParentExclusion.lean).

Let n be unitary perfect, a=ν₂(n), P=2^a, X_v=v^e_v the full power,
and t_v=ν₂(X_v+1) for odd prime factors v. All logs are binary.
For every ε>0 there exists η>0 such that for sufficiently large a,

    t_x+t_z ≥ (1−η)a    implies    log rad(n) ≥ (3−ε)a                 (1)

for any distinct odd prime factors x,z. There is no bound on log n.
This excludes the strict shortfall investigated in [CubicParents](CubicParents.md)
and [ParentOrders](ParentOrders.md), including the coprime case.

More generally, with an error o(a) uniform over pairs,

    log rad(n) ≥ min(2a+t_x+t_z, a+4 max(t_x,t_z)) − o(a).            (2)

The first term wins whenever 3 max(t_x,t_z) ≥ a+min(t_x,t_z).
This is a non-strict limiting bound. It permits equality, larger
radicals and diffuse binary payments. It does not prove finiteness.

## A polynomial lemma

Let f,g be distinct nonconstant coprime polynomials over any field
of characteristic zero. Write f+1=GA and g+1=GB with A,B coprime.
Then the number of distinct geometric roots of fgAB satisfies

    deg rad(fgAB) ≥ min(deg f,deg g)+1.                               (3)

Indeed fB, −gA and B−A are nonzero and sum to zero. The first
two are coprime since f is coprime to A, g to B, f to g and A to B.
Mason–Stothers gives

    deg f + deg B + 1 ≤ deg rad(fgAB) + max(deg A,deg B).

Use deg f=deg G+deg A and deg g=deg G+deg B. This is the theorem
pairBound in [Lean](ParentExclusion.lean), using Mathlib's Polynomial.abc.
The sign in the Lean radical does not change its degree.

An independent check is the logarithmic derivative of fB/(gA).
It equals f′/(f(f+1)) − g′/(g(g+1)). It has only simple poles,
all among the roots of fgAB. At infinity it is O(T^(−1−min(deg f,deg g))).
It is nonzero since fB and gA are coprime and nonconstant. Comparing
the degrees of its numerator and denominator gives (3).

## The exceptional configuration

Pass to an ultralimit with a growing and R=lim log rad(n)/a finite.
Use K for the small field and b_v,c_v,s_v for the limiting log prime,
binary payment and difference divided by a. Put M=max(c_x,c_z).
If either share vanishes, the positive one suffices by
[TerminalRadical](TerminalRadical.md). When both vanish, seeds
(primes dividing P+1) cost one unit and nonseeds at least one by
the binary budget there.

Now suppose both are positive and R<2+c_x+c_z. By TwoTerminalCircuit,
x,z have a common sole supplier y of odd exponent e≥3. Write b=b_y.
We have b≥s_y≥M, and e distinct primes supply y once each.
The primes x,z,y are pairwise independent over K and jointly of
transcendence degree two. We prove

    R ≥ 1+(e+1)b.                                                     (4)

If a seed q supplies y, the path through q,y,x gives independent
P,q,y by [RateReturn](RateReturn.md#reduction-and-the-surface-case).
Their full powers have total height rate at most R by the product
of lines with 0,∞,−1. Since X_q pays y, this proves (4).

Otherwise take any three distinct suppliers r_i of y. By
TwoTerminalCircuit they generate a field F of transcendence degree
one over K, independent of y, and algebraic over K(x,z) after
compositum with that field. In particular x is algebraic over F(y).
Each has s_{r_i}<min(c_x,c_z)≤b. Thus e_{r_i}≥2 since r_i+1
would otherwise pay both y and its binary part.

## The parameter and the three pairs

Apply the [one-pole argument](CubicParents.md#one-pole) to these
three suppliers. Only the integrality, field assertions above and
the factorisation x·((y^e+1)/x)=y^e+1 are used. In the two-pole
case the saturated product with the y-line and the surface Euler
argument put x in K[y] for any fixed e, a contradiction.
Consequently F=K(T), r_i=R_i(T) with distinct nonassociate
irreducible polynomials over K, and T has height rate λ>0 and
negligible log denominator. We do not need descent to ℚ.

P,y are independent by the saturated P-line argument of CubicParents.
Indeed otherwise adjoin y algebraically, expose its shift and add
the covered independent x-line, giving negative slack. P,T are
independent by the [same surface argument as in ParentOrders](ParentOrders.md#keeping-the-seed-contribution).
If T were algebraic over K(P), use the saturated curve of P,T with
the shift of r_1 exposed, then the independent covered y-line.
Adjoining the two integer factors of y^e+1 again puts x in K[y].
Thus each of the pairs P,T and P,y and T,y is independent.

At the moving prime y the residue of T has a minimal polynomial C
over K since all f_i=R_i^e_{r_i} satisfy f_i(T)+1≡0 modulo y.
The valuation is trivial on K and T is integral there. For D=deg C,

    Dλ ≥ b

by the numerator of C(T). Each f_i+1 contains C exactly once,
since y occurs once in each evaluated shift and all polynomial
cofactors are integral at y. In particular C divides none of the f_i.

## Forcing the extra two roots

Write L for the number of distinct geometric roots of the product
of all f_i(f_i+1). At most one f_i can have degree D. If two did,
apply (3) with G=C. Both A,B would be constants. The roots of fg
would number at most D/2+D/2 since the exponents are at least two,
contrary to (3).

Choose the other two f,g, both of degree at least D+1. Use (3)
with G the full gcd of their shifts. Then fgAB has at least D+2
distinct roots. None is a root of C because C occurs simply in
both shifts. Adding back its D roots gives

    L ≥ 2D+2.                                                        (5)

This argument uses neither the orders nor their coprimality.

## Counting the union

Repeat the [seed count](ParentOrders.md#keeping-the-seed-contribution)
with H=eb. Use U for the radical rate of the squarefree product
of the L roots evaluated at T, V for that of y^e+1, W for their
union, A,B for the respective overlaps with seeds. Here the
letters A,B denote weights. The U set contains y. All its primes
belong to n up to negligible cost. Indeed, spread the finitely many
coefficients over the small parameter model as in
[TerminalRadical](TerminalRadical.md#two-prime-estimate).
Coefficient denominators, leading coefficients, bad reduction
of the marked points and denominators of T have total log cost
o(a). Elsewhere any counted prime divides one of the original
products. Thus U≤Lλ and V≤H. The three products of marked lines give

    (L−1)λ ≤ U−A,       H ≤ b+V−B,       (L−1)λ+H ≤ W.

These use the T-line with infinity and the L roots, the y-line
with 0,∞ and y^e+1=0, and the P-line with 0,∞,−1. Therefore

    R ≥ 1+W−A−B ≥ 1+(L−2)λ+H−b ≥ 1+H+b,

using (5) and Dλ≥b. This proves (4) and hence (2) by contradiction
along any sequence with a fixed proportional shortfall. In (1)
the minimum in (2) is at least (3−2η)a, so η=ε/4 suffices once
the uniform error is below εa/2.

[Lean output](ParentExclusion.log) records the polynomial proof
and the final real inequality pooled. The transfer to the parameter
curve, surface arguments, Vojta input and the full theorem remain
outside that formal check.
