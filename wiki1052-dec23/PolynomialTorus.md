# Several returns close to a fixed ratio

This note uses the **bounded-degree** version of the truncated
inequality stated in [Theorem A of the OpenAI manuscript](https://raw.githubusercontent.com/openai/math/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L239-L249).
The external proof has not been independently certified here.
The rational-points case alone is insufficient for this argument.

Use natural logs. Fix a prime p. Suppose P∈ℤ[X] is nonzero
of bounded degree, has a positive real root, and its maximum
absolute coefficient is ≤exp(R), R≥1. For integers t,a>0,
put H=t log p, N=a log p. Suppose H→∞, R=o(H), and

    0≠P(p^t) divides (p^a+1)U,      U≥1,    log U=o(H).

Then

    H²=o(N R).                                                    (1)

The coefficients, factorisation and root field may all vary.

## A bounded-degree common divisor

Assume NR=O(H²). Choose a positive real root α and its
primitive irreducible factor L of fixed degree d after passing
to a subsequence. Its coefficients have log size O(R) by the
fixed-degree factor bound (also immediate from the root bound
and Gauss's lemma). Thus ht(α)=O(R) for absolute logarithmic
height. For K=Q(α), log |disc K|=O(R), since the leading
coefficient times α is an integral generator with conjugates
of log size O(R). We have

    log |L(p^t)|=dH+O(R)

by leading-term dominance. Set k nearest a/t, j=a−kt, and

    x=p^t/α,         y=α^k p^j.

Then x^k y=p^a, ht(x)=H+o(H), ht(y)=O(H) since
kR=O(H), and the combined log support of x,y is O(R+log p).
They are positive and x≠1, y≠−1.

At finite primes of K where α,p are units the common ideal
of x−1,y+1 has normalised log norm ≥H−o(H).
Here are details, using integer valuations at prime ideals
and dividing the final log by d. The norm of p^t−α is
L(p^t)/lead(L). At primes over p the valuation of α is
O(R), so the total contribution there is O(R). At any
other prime where α is not a unit, the valuation of p^t−α
is zero or negative, with total absolute log cost O(R).
For each rational prime ℓ≠p the remaining positive valuations,
weighted by residue degrees, therefore sum to at most
v_ℓ(p^a+1)+v_ℓ(U) plus the local denominator loss. The
positive valuations total dH+o(H) in log norm. Truncate
each to the valuation of p^a+1 at its prime ideal. If any
truncation occurs over ℓ, the retained residue-degree sum
there is at least v_ℓ(p^a+1), since ramification and residue
degrees are ≥1. Thus total loss is o(H). The retained ideal
divides x−1 and y+1 by x^k y=p^a.

## Exceptional curves

Apply the argument of [ShiftedTorus](ShiftedTorus.md) to
the surface with three boundary fibres per coordinate, using
0,∞,1 at x and 0,∞,−1 at y. The ideal norm argument for
the lcm of the two numerator ideals saves H−o(H) in the
normalised truncated count, including multiplicity in the
gcd. Numerator ideal log norms divided by d are bounded by
absolute heights. The discriminant term is o(H). Thus one
fixed exceptional curve contains an infinite subsequence.
The points cannot stay on a fixed zero-dimensional set by
the height of x.

On the normalisation use just the reduced zeros and poles
of x,y as before. If necessary extend the base to a fixed
number field defining the geometric component. The compositum
with K has bounded degree and log discriminant O(R+1):
one may take an integral primitive element by a bounded
integer linear combination of the two integral generators,
avoiding the finitely many coincidences of conjugates.
Lifting away from singular points does not enlarge this field.
The truncated count is still o(H), so the same degree argument
gives genus zero and exactly two geometric boundary points.
Consequently

    x^s y^v = λ

for fixed integers s,v not both zero and fixed algebraic λ≠0.
The shared ideal forces λ=(−1)^v: otherwise its difference
from this sign has fixed height but is divisible locally by
the common ideal of unbounded normalised log norm. Positivity
now gives λ=1. Hence α^(kv−s)=p^(−st−jv).
The exponent kv−s cannot vanish, since then st+jv=av
would vanish too, forcing s=v=0.

Thus α=p^(m/n) with coprime integers m,n, n>0. Its degree
is n by the valuation at p (or the rational norm), so n=d
and |m| log p=O(R). Its primitive polynomial is X^n−p^m
for m≥0, or p^(−m) X^n−1 otherwise. Its value has p-free
part p^(nt−m)−1. For M=nt−m, the gcd of p^M−1 and
p^a+1 is at most p^(M/2)+1: reduce a modulo M and use the
smaller of the remainder and its complement since p is a unit.
Thus U must have log at least MH₀/2−O(1) with H₀=log p,
contrary to log U=o(H). This proves (1).

## Application to trees with any fixed number of marks

Use the notation of [TwoReturns](TwoReturns.md), now with
natural logs, and N=e log p. Suppose a tree has at most k
marked vertices, k fixed. At each mark select an integer
n_v between 0 and a fixed M, not all zero, and set n_v=0
elsewhere. For any positive integer t put

    T=Σ h_v log p,
    R=1+#vertices+log(WV)+Σ |h_v−n_v t| log p.

If T→∞ and R=o(T), then

    T²=o(N R).                                                    (2)

Indeed t log p is comparable to T. Replace each marked
factor p^h_v by p^(h_v−n_v t) X^n_v in the recursive polynomial
of TwoReturns. At p^t it reconstructs the original row.
Multiplying the root by W/I_root and clearing negative p-powers
gives an integer polynomial of degree ≤kM and coefficient
log size O(R): every expansion term uses a subset of marks,
the denominator product divides W, and the number of terms
is at most 2^#vertices. Its value is the first edge times
W and the clearing power of p, with log overhead O(R).
It has a positive real root. At any vertex with n_v>0 the
unscaled polynomial is −1 at zero and positive at p^t.
At a positive zero of a child the parent equals −1, and
is positive at p^t. Iterate up to the root. Apply (1).

In particular for a two-mark branch at 2 with payments i,j,
T comparable to a^(2/3) and tree cost
1+#vertices+log(WV)=O(a^(1/3)), every fixed pair of
positive integers m,n satisfies

    |n i−m j| / a^(1/3) → ∞.

Choose t nearest i/m along a putative failure. The same
argument with one zero direction excludes a smaller payment
of order O(a^(1/3)). There is no assumption about the
2-adic valuation of a, about primality of the first edge,
or about which mark is above the other. The conclusion
still allows slopes that avoid every fixed rational window.
