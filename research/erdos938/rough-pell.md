# A uniform bound on intervening cube factors along varying Pell orbits

**Conditional written theorem.** Use the [least-seed classification](odd-pell.md).
Let x=P_m(t), with t the least seed for the squarefree part D of x²−2,
m positive and odd, and x²−2 powerful. Consider any sequence for which

    D → ∞,       least prime factor of m → ∞,

where the least prime factor of 1 is taken as infinity. For every
positive nonsquare integer Q in ((x−2)²,x²−2), put R=x²−1−Q.
Uniformly in Q,

    rad(QR) ≥ x^(2−o(1)).

For powerful Q=a²b³ with b squarefree this implies

    b = x^o(1),       R ≥ x^(1−o(1)).

In particular, for every fixed ε>0, eventually it suffices to check
b≤x^ε. The threshold is ineffective and may depend on the sequence.
The only interior square is the permitted middle term. The two
conditions on the sequence are attainable simultaneously. For j→∞
take M the product of odd primes through j, choose a minimal seed
divisible by M with D>j, and take m=T(t), as in [the counting
argument](odd-pell.md#how-many-seeds-escape-a-finite-list).
One can even insist on t²−2 squarefree and m=t²−2. For each fixed
odd M, put t=M(2i+1)≤H. For odd primes p not dividing M there are
at most two forbidden classes of i modulo p², by lifting the nonzero
roots of t²=2 modulo p. The primes dividing M and the prime 2
never interfere. Among N such indices the number lost is at most

    2N ∑_{n≥3} 1/n² + 2π(H) ≤ (8/9)N + o(N),

using 1/9+∫₃^∞ u^(−2)du=4/9 and the elementary prime counting bound.
Primes larger than H are irrelevant. Here M is held fixed as H grows.
For squarefree t²−2 the second coordinate is one, forcing t minimal.
Thus we can choose such a t>j at each stage and increase it strictly.
This explicit choice also has D=x^o(1) without three-term abc.

This deals with changing fields. It gives no such conclusion for a
single fixed field like D=23.

The assumptions are the [sharp higher abc inequality](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/SharpHigherAbc.lean)
and the homogeneous separable binary-form radical estimate used in
[the fixed-pair argument](pair-gap.md). The latter gives radical
at least H^(d−2−o(1)) for a fixed separable form of degree d at
coprime integer arguments of height H with nonzero value.
We use Siegel's theorem on integral points and Riemann–Hurwitz as there.
The higher abc input is stronger than ordinary three-term abc.

## Forcing a curve

Suppose rad(QR)≤x^(2−δ) infinitely often for some fixed δ>0.
Put s=√(x²−2) and V=x²−1+xs, W=x²−1−xs. Then VW=1.
Use the four nonzero coordinates

    V, W, −2Q, −2R

over ℚ(√D), with base ℚ. Their sum is zero. Both V and W are
algebraic integer units, so the normalised height is 2 log x+O(1)
by the two real places and the radical is at most log rad(QR)+O(1).
The relative ramification charge is O(log(4D)). This is o(log x)
even without invoking the fixed-pair abc bound when m→∞, since
D≤t² and x≥(t/√2)^m/√2. In general use the three-term inequality
on 2+(x²−2)=x². It yields rad(x²−2)≥x^(1−o(1)), since x is odd
and rad(x)≤x. Thus D≤(x²−2)/rad(x²−2)²=x^o(1) by powerfulness.
The ratio degree is at most two and the base cost is constant.

Choosing ε small enough that (1+ε)(2−δ)<2 forces the exceptional
homogeneous equation in V,W,−2Q. It pulls back to a nonzero polynomial
in x,Q. Indeed after division by W the two independent variables are
V² and −2QV, with V transcendental over ℚ for indeterminate x.
Multiplying by the expression with V,W exchanged gives a symmetric
polynomial, and V+W=2x²−2, VW=1.

## What varying D rules out

Pass to an irreducible geometric curve containing infinitely many
of these integral points. Distinct conjugates have finite intersection,
so this component is defined over ℚ. Discard singular points. Siegel
gives genus zero and at most two points at infinity on the smooth
completion. The rational points give a parametrisation over ℚ.
Write x=P/H with coprime integral binary forms of degree n≥1.
At primitive integer arguments of height L the denominator divides
the numerator in value, so |H| is bounded by the fixed resultant
up to a fixed factor. Hence x is comparable to L^n by compactness.

Let l be the number of distinct poles of x and j the number of
distinct geometric roots of F=P²−2H². The fibres of infinity and
±√2 consume 3n−l−j ramification, hence l+j≥n+2.
Apply the binary radical bound to the product of the distinct factors
of FH. Since H is bounded and F evaluates to H²(x²−2),

    L^(l+j−2−o(1)) ≤ O(rad(F)) ≤ O(L^n).

Thus l+j=n+2. No factor of F has multiplicity above two. Indeed a
degree-d factor with multiplicity e≥2 contributes at most O(L^d)
to rad(F), strictly below its allocation L^(ed/2) for e>2.
A simple factor contributes at most O(L^(d/2)), since distinct
factors share only bounded primes by resultants and F is powerful.
All allocations must be attained up to L^o(1). There are exactly
2j−2n=4−2l simple roots.

If l=2 every factor of F is double. Unique factorisation over ℚ
therefore gives F=cG² for a fixed rational c and rational form G.
Thus x²−2=c(G/H)² has a fixed rational square class, making its
positive squarefree part D fixed, a contradiction.
If l=1 the unique pole is rational. A second pole of Q would
also be rational by Galois invariance and Siegel. The two denominator
forms would then be powers of independent linear forms with bounded
values at the primitive arguments, bounding L. Thus x and Q are
polynomials in a rational affine parameter z with pole at infinity.
In this coordinate z has bounded denominator, again by integrality
of x and the resultant bound.

## Recovering an integral composition

Write f(z)=x. The polynomial f²−2 has exactly two simple roots α,β
and n−1 double roots. Its double roots are precisely the zeros of f′.
Comparison of leading terms gives

    (z−α)(z−β) f′² = n²(f²−2).

Translate by the rational centre c=(α+β)/2 and put h=(α−β)/2.
Differentiating and cancelling f′ gives, in w=(z−c)/h,

    (w²−1) f_ww + w f_w = n² f.

The polynomial solutions are multiples of the Chebyshev polynomial
T_n. Indeed its recurrence gives one solution and subtracting a
multiple to cancel the leading term leaves no nonzero solution of
lower degree, by comparison at the top degree. Evaluation at w=1
fixes the multiplier to ±√2. Even n is impossible since f(c) would
be ±√2. For odd n, T_n′(0)=±n, hence f′(c) rational forces √2/h
rational. Absorb the sign into w. We obtain x=P_n(u) with u rational,
where P_n(u)=√2 T_n(u/√2).

In fact u is integral. Put C_n(Z)=2T_n(Z/2), a monic integral
polynomial for n≥1 by the trace recurrence. The double-angle identity
gives C_n(2u²−2)=2x²−2. Thus 2u²−2 is a rational algebraic integer.
The square of the reduced denominator of u divides 2, forcing it
to be one. For x large, u≥3 since n is fixed and odd.
By [the orbit classification](odd-pell.md), n divides m.
As the least prime factor of m tends to infinity, necessarily n=1.

## Closing the linear case

Now Q is a rational polynomial in x. The interval forces
Q=x²+Ax+B. If it has a double root, Q is a rational square and thus
an integer square, excluded. If it shares a root with x²−2, rationality
gives Q=x²−2, also excluded. Otherwise the homogeneous product

    Y (X²−2Y²) (X²+AXY+BY²)

is separable of degree five. Clear fixed denominators and evaluate
at (x,1). Its radical is at least x^(3−o(1)). Since rad(x²−2)≤x,
we get rad(Q)≥x^(2−o(1)), contradicting rad(QR)≤x^(2−δ). This proves
the radical bound.

Finally for powerful Q we have rad(Q)≤ab≤x/√b and R<4x. Thus b≤16 x^o(1) and
rad(R)≥x^(1−o(1)). This also bounds the number of intruders by
x^o(1), since a fixed b≥2 gives at most one hit in a square-root
interval of length two.

[Lean checks](RoughPell.lean) cover the unit identity, one trace
recurrence step, differential cancellation and exponent bookkeeping.
[Audit](RoughPell.log). The curve argument is a written proof.
[Finite checks](rough_check.log) test the Chebyshev identities
through odd degree 51 and demonstrate the seed construction.
Run `bash check.sh RoughPell` and `python3 rough_check.py`.

This leaves open whether every sufficiently large candidate in this
sequence has a hit with b=x^o(1). A bound by x^ε for each fixed ε
does not allow a fixed cutoff. No infinitude claim for consecutive
triples follows.
