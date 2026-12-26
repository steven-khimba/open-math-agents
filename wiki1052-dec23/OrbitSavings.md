# When the period eliminates the savings entirely

Keep the notation and hypotheses of [ReturnPeriod](ReturnPeriod.md).
For every fixed 0<c<1 we improve its estimate to

    λ Σ (cu−v)₊ ≤ B₀+o(1),       B₀=(3−2√2)/4.                 (1)

If gcd(b,r)=1 and ord_b(r)≥b^η for some fixed η>0, the
left side tends to zero. Consequently, in [TwoGeneration](TwoGeneration.md)
for r=3 we can replace B by B₀, or by zero under that order
hypothesis. At β=0 these give coefficients 1.91421356… and 2.
In the latter regime, for every fixed θ<1,

    Σ_{m≤b^θ} H = o(N).                                         (2)

Indeed use the same orbit count below for
all points with v≤θ, not just positive savings. We spell out
the small-layer adjustment below.

## Long intervals via elementary Fourier sums

As in ReturnPeriod, keep g=b/d≤G for fixed G and put
D=b/lcm{g:g|b,g≤G}, T=ord_D(r) when there are eligible points.
In a fixed range h=O_r(S), any point with v≤θ<1 starts
a disjoint run of ≫_θ L zero digits in the periodic expansion
of 1/D. It suffices to show such runs together cover o(S)
digit positions in the range. Pass to subsequences with
either T/S→0 or T≥δS for some fixed δ>0.

In the latter case the residues r^j/D modulo 1 on an interval
of length H₀ comparable to S are equidistributed as b grows.
Indeed write e_D(x)=exp(2πix/D), fix a nonzero integer m,
and average the sum of e_D(m r^j) over shifts 1≤k≤K=⌊εS⌋
for a small fixed ε>0. The cost in the normalised mean is
O(K/H₀). Each residue among x=r^j or y=r^k repeats O_δ(1)
times. The double sum of e_D(mxy) is

    O_{δ,m}(√(H₀ D K))

by Cauchy–Schwarz in x and completion over x modulo D:
each y has O_δ(gcd(m,D)) companions y′ with m(y−y′)=0
modulo D. Divide by H₀K and use D≤b and S²=b log r log b.
The result tends to zero for fixed ε. Let ε decrease to zero
and apply the Fourier criterion for equidistribution.

For fixed n the proportion of starts of n consecutive zero
digits is consequently r^(−n). All but at most n positions
per designated run begin such a word. There are O(S/L)
runs, so letting n increase proves the required o(S) coverage.

## Short intervals in the period variable

When T/S→0 and T≥D^τ with τ>0 fixed, the same equidistribution
holds by using complete periods. For a fixed frequency m≠0
pass to modulus D′=D/gcd(m,D). The frequency becomes a unit
and the orbit projects onto a subgroup of size ≥T/gcd(m,D)
since each residue has at most gcd(m,D) lifts. Thus the
complete-period mean tends to zero by the subgroup theorem
reported in [Bourgain, Remark (2), p. 351](https://www.numdam.org/item/10.1016/j.crma.2007.01.019.pdf#page=3).
The incomplete period costs O(T/S). Apply the same digit test.
When ord_b(r)≥b^η and gcd(b,r)=1 we have T≥ord_b(r)/(b/D)
by projection, so these two regimes suffice.

For (2), the h range is O_r(S) by u²≤v. For g>G we have
u≤√(θ/G). Discard d<b^(1−ε) at cost o(N) and use the
spacing in SelfProfile on what remains, giving O_θ(N/G)+o(N)
for this tail. For (1) use the tail estimate in ReturnPeriod.
Finally send G to infinity.

## Arbitrary short periods via reflection

No order assumption is needed here. Omit z=1 since v=log 2/L
and u²≤v, so such points contribute o(1) by spacing. Reuse
the period sum in ReturnPeriod for T/S→0. For each eligible
position i let I_i be the ℓ_i zero positions starting at −h_i
modulo T, and put J_i=n−I_i with n=floor(log_r D).
Both collections separately consist of disjoint sets.
An overlap of I_i and J_j implies

    z_i z_j r^(k+k′−n) ≡ 1 mod D

for 0≤k<ℓ_i, 0≤k′<ℓ_j. If k+k′≥n the left side is
strictly between 1 and D by r^ℓ_i z_i≤D and r^n>D/r.
Otherwise z_i z_j≡r^(n−k−k′) mod D. The right side
is below D and divisible by r, so z_i z_j≥D.
Thus v_i+v_j≥1−O_G(1/L) at every overlap.

The short-period integral bound allocates to each occupied
position weight f(v_i)/T up to o(1) total error, where

    f(v)=v/(1+√v)−v/2.

Share this equally between I_i and J_i. A singly covered
position costs at most max(f)/(2T)<0.023/T. At a doubly
covered position concavity of f and its decrease from 1/2
onwards bound the cost by (f(1/2)+o(1))/T. Since f(1/2)=B₀,
summing proves (1). This unconditional numerical improvement
uses only the elementary long-interval proof and reflection.
