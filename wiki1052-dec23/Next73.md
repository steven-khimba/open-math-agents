# The next short drop and a smaller bound on the pair

Under x=1/2 take the matched first jumps of [FirstPair73](FirstPair73.md).
Then the next short jump is exactly 2g and g≤1/16.

Write B,W for the actual short and long reverse products through
their first jumps and subsequent negligible factors before the
next positive jump (or to the end). There are finitely many
positive jumps since all remaining sizes are ≥2g. Thus

    Z−Z₀=V/B+δ,      G−G₀=L/W+ε,

with V,L positive small and δ,ε nonnegative of upper height
−3g. Write z=Z₀, μ=(s/z²−v)/C*, ν=s/(C* z³), τ=ν/z.
All are positive small. With Δ=Z−z, equation (1) gives

    G−G₀=μ Δ−ν Δ²+τ Δ³+O(2^{(−4g+o(1))H}).

Inverting the first two terms gives

    W=ρ B+σ+O(2^{(−g+o(1))H}),
    ρ=L/(μ V),     σ=L ν/μ².

Thus W=ρ B+σ exactly by separation. The cubic coefficient
of L/W in powers of V/B is ν²/μ. Subtraction gives

    μ δ = (ν²/μ−τ)(V/B)³+ε+O(2^{(−4g+o(1))H}).

The coefficient is positive since ν z−μ=v/C*>0.
Thus δ has height −3g, forcing the next short jump to be 2g.

## Excluding g=1/8

Use g as unit here. The jumps 1,1,2 exhaust all output mass.
Then a is W times a positive small rational, m=B D where D
has height two, δ=e/(B D) with e positive small, and ε=0.
Put H₁=h−C* G₀, so H₀=H₁−C* L/W. Expand the preceding
cubic comparison one order further, retaining a remainder of
upper height −4 in these units. It gives

    e/(B D)=k/B³+O(2^{(−4+o(1))gH}),   k=(ν²/μ−τ)V³/μ>0.

To get a polynomial for D we need one more order of precision.
Use the exact formula

    H₀=(u X²+K)/(X+T/(Q P²)),
    X=α Z+(Z+I T/T')/P,
    P=(M a B D−T')/(Q I).

Here and below O_i denotes upper height −i. Since
D=(e/k)B²+O_{−1}, we have 1/P=d₄/B⁴+O_5 with d₄ small,
by the affine formula for W. Hence

    H₀=v Z+s/Z+d₄(u−K/(α z)²)(z+I T/T')/B⁴+O_5.

Expanding the affine reciprocal in H₀ and 1/Z through order
four now gives δ=k/B³+k₄/B⁴+O_5 with k₄ small rational.
Indeed the linear coefficient in δ is v−s/z²≠0 and terms
in δ/B use only k. Inverting shows D=(e/k)B²−(e k₄/k²)B+O_0.
The remainder has small denominator and is itself small.

Thus D, P, and r=α P Z+Z+I T/T' are polynomials in B with
small coefficients, using α P+1=M a B D/T'. The identity

    (H₁ W−C* L)(T/Q+P r)=W(u r²+K P²)

holds formally since B has positive height. At the real root
of the first linear factor W is nonzero and both r and P
must vanish by positivity. The right side then has at least
a double zero and the left a simple zero, a contradiction.
