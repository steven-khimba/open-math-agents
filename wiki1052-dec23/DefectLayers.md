# The forest defect adds across cyclotomic factors

Use the [whole-power forest and notation of DefectCarry](DefectCarry.md).
For every factorisation a=bc with c odd and d>1 dividing c, put

    g_d = bd/rad(d),    p_d = least prime factor of d,
    H_d = g_d (p_d−1),  R(H) = log H · log log H / log log log H.

All logs are binary. For every ε>0 there is an absolute threshold
H₀(ε) such that

    Δ + 2 log c ≥ (1−ε) Σ_{d|c, d>1, H_d≥H₀(ε)} R(H_d).          (1)

In particular, for a=kℓ^r with k a fixed power of two and ℓ a fixed
odd prime, as r tends to infinity,

    Δ ≥ (1−o(1)) (log a)² log log a / (2 log ℓ · log log log a).    (2)

The estimate applies in particular to Δ=a+1−V for the maximal forest
obtained by stopping at the first prime with several suppliers. It
allows arbitrarily many branches. It does not bound Δ from above.

## 1. Keeping the full powers together

Use the [valuation accounting in LayerDensity](LayerDensity.md#accounting).
For d|c let F_d=Φ_(2d)(2^b). Put the entire seed payment to each
prime q into its first index i=ord_q(2^b)/2, whether selected or
not. Denote the resulting product at d by Y_d. Then

    δ_d Y_d = U_d F_d,    ∏ U_d = ∏ δ_d divides c.

Indeed q divides 2^(bj)+1 for j|c precisely at multiples of i, and
its valuation there is the initial one plus v_q(j/i), by lifting.
Thus the only copies that move are one q from each later factor
at i q^s dividing c, s≥1. U_d counts the gains and δ_d the losses.
All primes of U_d have first index d.

Give each selected tree the index of its root. Within group d take
E₀ to be the unselected part of Y_d. The polynomial construction
of DefectCarry applies unchanged with 1+f_d(2)=Y_d, including when
the group is empty. Write P_d=1+f_d(1), the product of its multipliers.
Then ∏ P_d=P≤2^Δ. Put

    z_d=log(P_d U_d δ_d),        Σ z_d ≤ Δ+2 log c.                (3)

## 2. A lower bound on binary weight

Fix d>1 and suppress d from the notation for H,p,g,U,F. Let
r=rad(d), x=2^g, n=φ(r), so F=Φ_(2r)(x) has degree n in x.
Since the first indices of primes of U are d, none divides
x+1=2^(b d/r)+1. We claim, writing w for binary weight,

    H ≤ 2 w(UF) + 2 log U + 6.                                    (4)

If r has an odd number of prime factors, Möbius inversion gives
(1+x)F≡1 modulo x^p. In binary, the sum of UF and its g-place
left shift equals U in the lowest gp places. Let s=⌊log U⌋+1.
At each bit j with s+g≤j<gp, the carry entering that bit is one.
Otherwise the two low j-bit words add to exactly U, so the first
is at most U and its g-place shift fits in j bits. This makes U a
multiple of x+1, impossible. Since the output bit is zero and
the carry one, precisely one of the two input bits is set. Each
bit of UF is counted at most twice. Hence 2w(UF)≥H−s.

If r has an even number of prime factors, use the leading end
of the same product. With natural logs,

    ln(F / [x^n(1+x^(−1))])
       = −ln(1+x^(−p)) + Σ_{j|r, j>p} μ(r/j) ln(1+x^(−j)).

The tail has absolute value at most x^(−p)/(x²−1) as the indices
are odd. Since ln(1+y)>y/2 for 0<y<1, the expression is negative,
with absolute value below 2x^(−p). Consequently

    0 < x^n+x^(n−1)−F < 4 x^(n−p).

Multiplying by U gives a positive difference L below 4U x^(n−p).
The leading integer U(x^n+x^(n−1)) is divisible by 2^(g(n−1)).
For t=⌈log(4U)⌉+g(n−p), if t<g(n−1), subtracting L≤2^t forces
ones at every position t through g(n−1)−1. Thus
w(UF)≥H−⌈log(4U)⌉, also when the right side is nonpositive.
This proves (4).

## 3. Upper bound from the forest and summation

Let z=z_d. The coefficients of δ_d(1+f_d) are nonnegative integers
with total δ_d P_d≤2^z. If there are L leaves, there are at most
1+(1+z/L)^L terms including the constant, by the antichain count.
Also (L+1)!≤2^z. For an empty forest only the constant occurs.
By subadditivity of binary weight, evaluation at two gives

    w(U_d F_d) ≤ (1+z) [1+(1+z/L)^L]

for L≥1, and at most 1+z otherwise. Together with (4), this forces
z→∞ uniformly with H. As in DefectCarry, the factorial gives
log H≤(1+o(1)) z log log z / log z. Inverting and using (3) gives
(1). In (2) one has H_(ℓ^j)=k(ℓ−1)ℓ^(j−1) for 1≤j≤r.
On εr≤j≤r the leading logs are j log ℓ+O(1) and the remaining
logarithmic ratio is asymptotic to log r/log log r uniformly.
Summing, then letting ε tend to zero, gives (2). The correction
2 log c is lower order.

[Integer controls](check_defect_layers.py) check both signs of the
coefficient argument and the movement of prime copies. [Output](defect_layers.log).
