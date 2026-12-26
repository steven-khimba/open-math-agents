# Three suppliers of a common cube

**Later result.** [ParentExclusion](ParentExclusion.md) conditionally excludes the strict shortfall for two shares tending jointly to one. The discussion below records the earlier stage.

**Proposed conditional reduction for Erdős 1052.** This uses the truncated
Vojta input and the geometric arguments in [SaturatedPaths](SaturatedPaths.md),
[TerminalRadical](TerminalRadical.md) and [TwoTerminalCircuit](TwoTerminalCircuit.md).
The external input and geometric deductions have not been independently
verified. All logarithms are binary.

Take a sequence of unitary perfect numbers with a=ν₂(n) tending to
infinity, two distinct odd primes x,z dividing n and

    (t_x+t_z)/a → 1,      log rad(n)/a ≤ 3−ε,       ε>0 fixed.

Here X_v=v^e_v is the full power in n, t_v=ν₂(X_v+1), P=2^a, a seed
divides P+1 and u→v means v divides X_u+1.

After passing to a subsequence, x,z occur once each, with the same
sole supplier y. **The full power at y is exactly y³.** Each of its
three copies comes from a distinct nonseed r_i. Moreover

    r_i = R_i(T),    i=1,2,3,

for a common rational parameter of bounded denominator and fixed,
pairwise nonassociate irreducible polynomials over ℚ. Write d_i=deg R_i
and e_i=e_{r_i}. There is a fixed irreducible C over ℚ of degree D
dividing all three R_i^e_i+1, with y dividing the numerator of C(T).
Writing L for the degree of the squarefree part of the product of
all R_i and R_i^e_i+1, we require

    2 ≤ d_i,      Σ d_i < D ≤ 2d_i d_j  (i≠j),      L ≤ 3D.

These conditions have not been shown inconsistent. The statement
does not cover diffuse binary shares or unrestricted radical growth.

## Why the exponent is three

Use the small field K and limiting rates b,c,s of TerminalRadical,
and put R=lim log rad(n)/a in the ultrafilter. One share tending to
one is excluded by TerminalRadical (1). Thus both are positive and
TwoTerminalCircuit applies. In particular x,z,y are pairwise
independent over K, jointly of transcendence degree two. We have

    b_y=s_y ≥ max(c_x,c_z) ≥ 1/2.

Here all primes apart from x,z have c=0. For any independent tuple
of full powers, their height rates sum to at most R. Indeed take
the product of the lines marked at 0,∞,−1. Every finite prime
counted belongs to n and the log canonical degree on each line is one.

P and y are independent. Otherwise start on the saturated P-line,
adjoin y algebraically and expose X_y+1. Adding the independent
x-line marked at 0,∞,−1 costs at most −c_x in slack since x is
already covered. This is impossible. Hence 1+e_y b_y≤R<3, forcing
e_y=3 by the odd lower bound in TwoTerminalCircuit. In particular
both shares are at least (1+ε)/3. A seed q→y would give independent
P,q,y by the [surface reduction](RateReturn.md#reduction-and-the-surface-case)
on the path through x. That would give R≥1+b_y+3b_y≥3 since X_q
pays y. Thus all three suppliers are nonseeds.

## One pole

By TwoTerminalCircuit the r_i together generate a field F of
transcendence degree one over K, each is independent of y and all
lie in the relative algebraic closure of K(x,z). Thus x is algebraic
over F(y). The nonseed surplus bound of TerminalRadical gives

    b_y + Σ b_{r_i} + s_x + s_z ≤ R−2 < 1.

On the smooth projective curve of F let B be the reduced union
of the poles of the r_i. The height functional is degree times
λ>0 by the curve comparison of TerminalRadical. Integrality makes
the truncated count of B negligible, so 2g−2+deg B≤0. Thus the
genus is zero with one or two geometric poles.

If there are two poles the marked curve is saturated. Expose
X_{r_1}+1 and take the product with the independent y-line marked
only at 0,∞. This stays saturated because y is already covered.
Adjoin x and (y³+1)/x algebraically. The argument in
[RateReturn](RateReturn.md#reduction-and-the-surface-case) applies
with this marked curve as the first factor. In detail the pole
divisor of r_1 is bounded by a fixed multiple of the pulled back
reduced boundary, so its real height of rate b_{r_1}>0 forces
negative canonical height on the resolved surface. The Euler field
y∂/∂y fixes the curve and preserves the old boundary. The
[integer factor argument](ReturnSurface.md#algebraic-factors-of-qb1)
then puts both integral factors in K[y], contradicting independence
of x,y.

The sole pole is K-rational. Choose a coordinate T with that pole,
so F=K(T), r_i=R_i(T) with polynomials initially over K. The height
rate of T is λ, its denominator has negligible log by integrality
of r_1 and the polynomial equation, and b_{r_i}=d_i λ. Any two
nonconstant factors over K would have positive height rates and
negligible denominators. Their numerators would both have positive
rates, impossible for a prime product after negligible cancellation.
This proves irreducibility. Associates are excluded by the positive
height rate of the ratio of two distinct primes.

## Descent to fixed rational coefficients

Reduction at the moving prime y embeds K into a residue field of
characteristic zero. The residue α of T exists and is algebraic over
K because R_i(α)^e_i=−1. Let C be its minimal polynomial over K.
The nonzero C(T) has height rate Dλ and its numerator is divisible
by y. Hence

    Dλ ≥ b_y > Σ b_{r_i} = λ Σ d_i.

Extend any ℚ-derivation ∂ of K to K(α). Each R_i(α) is a root of
unity, so (∂R_i)(α)+R_i′(α)∂α=0, where ∂R_i acts on coefficients.
Consequently (∂R_i)R_j′−(∂R_j)R_i′ vanishes identically since its
degree is less than D and it vanishes at α. Extend ∂ to K(T) by
setting ∂T=−(∂R_1)(T)/R_1′(T). This extension fixes all r_i.

The ideal of relations on the three r_i over K is therefore stable
under every coefficient derivation. In each bounded degree take a
reduced row echelon basis in a fixed monomial order. Differentiating
a basis row gives another element of the space with every pivot
entry zero, hence the zero row. Its coefficients are constants of
all ℚ-derivations, thus algebraic over ℚ by a transcendence basis
argument. The only such elements in a field of rational sequences
are rational. This proves descent of the ideal to ℚ.

The descended curve is geometrically integral since it becomes so
over K. Its smooth projective model has genus zero and one geometric
pole in the union for the three coordinate functions, by base change.
This pole is rational over ℚ. Choosing a coordinate there over ℚ
changes T by an affine transformation over K, preserving λ and D.
The R_i now have rational coefficients. The rational root theorem
applied to R_1(T)−r_1 after clearing fixed denominators bounds the
denominator of T uniformly. The new residue is a root of a fixed
rational polynomial R_1^e_1+1. Its minimal polynomial over ℚ remains
irreducible over K by relative algebraic closure of ℚ in K. Thus
C too can be taken over ℚ. All fixed equalities and divisibilities
hold on a common ultrafilter set, giving the asserted subsequence.

## Degree tests

Embed ℚ(α) into ℂ. At (α,conjugate α) the two polynomials
R_i(T)R_i(U)−1 and R_j(T)R_j(U)−1 vanish because the images are
roots of unity. They have no common component. Both coordinates
would vary on such a component, and at a pole of T on its smooth
completion U would have to be a common finite zero of R_i,R_j.
Their resultant in U is therefore nonzero, has degree at most
2d_i d_j in T and vanishes at α. This proves the upper bound on D.
If the smallest degree were one, twice the next smallest would be
less than the sum of all three, impossible.

Finally T,y are independent. Mark the T-line at infinity and the
L distinct geometric zeros of the product in the statement, and
the y-line at 0,∞ and the three zeros of y³+1. Away from fixed bad
primes every counted prime divides n. The product inequality gives

    (L−1)λ + 3b_y ≤ R < 3.

Since Dλ≥b_y≥1/2 this forces L<3D+1, as claimed.

[Lean](CubicParents.lean) checks only five numerical implications
([output](CubicParents.log)). The geometric, descent and resultant
arguments are written proofs awaiting review.
