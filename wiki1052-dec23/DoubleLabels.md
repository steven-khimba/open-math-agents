# Two independent ways to identify a return in its class

Use binary logs and the one-mark convention of [DivisorReturns](DivisorReturns.md).
For a unitary perfect n, p^e ‖ n, N=e log p and t=log log N, select
paths p → q₁ → … → q_s → p with nonempty odd interiors, distinct
within and across paths, excluding p. Edges carry the entire part of
the parent's successor supported at the child. Write H=h log p for
the last payment, J for the sum of logs of full interior powers divided
by their incoming payments, and

    B=N+1_{p=2}−ΣH+2J,     e=bv, b a power of two, v odd,
    G=Σ_{d|v} (φ(d)/d) √(d/v).

**Claim.** Uniformly as N grows,

    B ≥ (2/√3−o(1)) G √(N t).                                    (1)

Fix 0<δ<1/2. Count the odd primes other than p up to N^δ receiving
payments from at least N^(1/2−δ) different odd primes occurring once
in n. Let l be this count plus one if p is odd. If l≤t^α for fixed
α>1, the constant 2/√3 in (1) can be multiplied by √(α/(α−1)).
In particular for l≤t^(1+o(1)), B/(G√(Nt)) tends to infinity.
More quantitatively,

    B²/(NG²) ≫ (φ(v)/v)^(1/(l+1)) l log(2+l) 2^(t/(l+1))            (1≤l≤t),
    B²/(NG²) ≫ t log(2+l)/log(2+l/t)            (l≥t).           (2)

These bounds require no missing small prime. For fixed small l the
[reverse argument](ReverseColumns.md) gives a stronger logarithmic
saving at 2. None of these estimates bounds B from above.

## Per divisor

Use the shortened first payments of [DivisorReturns](DivisorReturns.md),
equations (5) and (6). In group d|v put a=bd, Z=a log p, η=φ(d)/d.
The shortened odd first payment X divides p^a+1 and X≡1 mod a.
On a path let C multiply extra inputs after shortening, A multiply
remaining output factors and D=log(AC). Let U_d count unused shortened
bits, including binary ones. Then

    U_d+Σ log X ≥ ηZ−2−log v,    Σ_d (U_d+Σ D) ≤ B+log v+2.

By [path compression](PathSpacing.md), CX=A p^h−E with 1≤E≤2AC,
H−D−2≤log X≤H+D. Work only with d/v≥N^(−γ), γ=min(δ,1/20).
Omitted terms of G sum to o(1) by the elementary divisor bound
τ(v)=N^o(1) or smaller. Write ρ=φ(v)/v. The product formula gives G√ρ ≫ 1
since at each q the G factor is ≥1−1/q+1/√q and multiplying
by √(1−1/q) still gives ≥1 for all sufficiently large q.
Also η≥ρ≫(1+t)^(-4). Indeed for primes ≤log N use
s=1+1/t, Σ1/q≤2Σq^(−s)≤2 ln ζ(s)≤2 ln(1+t/ln 2),
and the larger prime divisors contribute O(1) to Σ1/q.

## Two roundings

Choose m→∞ with m=o(log N). We seek cost per bit
κ=(2/√3)√(m/Z). Only paths with D<κH need consideration.
If D=0 then X=3, p=2 by PathSpacing, impossible at large Z
since a is half the order at the first base. Otherwise D≥1
and H>√(3Z/(4m)). The collision in PathSpacing gives
H²≤14Z(D+2), hence H=O(√(Zm)), D=O(m) and H=o(Z).

Write k=floor(a/h), r=Z−kH. Modulo X the two positive integers

    p^(a−kh) E^k + A^k,     E^(k+1) + p^((k+1)h−a) A^(k+1)

both vanish. With F=log E, L=log A, this implies

    H ≤ max(r+kF,kL)+O(D+1),
    H ≤ max(kF,H−r+kL)+O(D+1).

If kF or kL is already ≥H−O(D+1) the following bound is direct.
Otherwise add the two remaining inequalities to obtain it,

    H² ≤ Z(F+L)+O(H(D+1)) ≤ Z(2D+1)+o(Z).                       (3)

Here H(D+1)=o(Z) uniformly. Thus D<κH implies D≤4m eventually.
All subsequent counts concern only these paths.

## Two labels

Discard paths containing a base ≤8·2^(4m). The remainder have C=1
by disjointness and the definition of C. By the odd-factor argument
and square spacing of [SimplePaths](SimplePaths.md), another
O(2^(4m) log N) paths suffice to leave only simple primes.
Indeed its suffix coefficients are ≤2^(4m), the constant terms
are ≤2^(4m+1), and the smallest H here dominates 4m. Each geometric
interval [T,3T/2) permits at most one square per constant term.
For bounds involving l, also discard any path paying an odd r≠p
in A outside the counted set. Since r≤2^(4m)≤N^δ these cost
at most 2^(4m) N^(1/2−δ) paths. Together all discards cost
o(ρZ) in log X since Z≥N^(1−γ).

Write A=P u where u is the final cofactor and P multiplies the
internal cofactors. By [EndpointInterval](EndpointInterval.md),

    X−1=P u p^h−R,   P<R≤2P,   E=R−1,   z=P u p^h/R.

For fixed z, the first label u identifies the path because
z<u p^h≤2z determines h and hence the last prime. Write z=f/g
in lowest terms. The second label w=R/g also identifies the path
since X=1+(f−g)w. Moreover w divides P u p^h, and w≤2P.
Thus both labels use only the l allowed primes, with p additionally
permitted for w. If both logs are ≥m, then D≥2m−1 and
F≤D−m+1. Equation (3) yields

    D/H ≥ (1−o(1)) D/√(Z(2D−m+1)) ≥ (1−o(1)) κ,

by monotonicity for D≥2m−1. For (2) we can instead use u alone,
giving D≥m and D/H≥(1−o(1))√(m/(2Z)).

## Counting small labels

Here a=Z/log p≥Z/H≥N^(1/3) eventually. Since A p^h≡R mod a,
two paths with h₁≥h₂ have A₁R₂ p^(h₁−h₂)≡A₂R₁ mod a
by direct substitution, even if p divides a. For distinct z these
integers differ, forcing H₁−H₂≥(log N)/4 since D≤4m.
There are O(√(Zm)/log N) classes. If each has at most M small
labels counting both types together, the exceptional log X is
O(Z m M/log N).

* For (1) take m=(1−ε)t, M≤2·2^m. This costs o(ρZ).
* For l≤t^α take m=(1−ε)t α/(α−1). For any s>0 a set of j
  primes admits at most 2^(sm) ∏(1−q^(−s))^(−1) integers below
  2^m by summing their inverse s-powers. For fixed s slightly
  above 1−1/α and below 1, the product has log O_s((l+1)^(1−s))
  =o(t), using q_i≥i+1. Choose s so sm<(1−ε/2)t. Again the
  loss is o(ρZ). In both results let ε decrease after taking limits.
* For l≥t use u alone. Put s=K log(2+l/t)/log(2+l) with large
  absolute K. When s≥1/2, (1) suffices. Otherwise the log of
  the product is O(√l log(2+1/s)+l·(2+l)^(−s/2)) by splitting
  at √(2+l). The first term is o(t) since s<1/2 implies
  l=O(t^(1/(1−1/(2K)))). The second is ≤t/4 for K large.
  Take m=t/(4s), again losing o(ρZ).
* For 1≤l≤t put y=l log(2+l), m=c y (ρ 2^t)^(1/(l+1))
  with small absolute c. When m≤y the preceding product estimate
  with t allowed primes gives a bound of order t log(2+t) for
  B²/(NG²), sufficient with a constant depending on c.
  Otherwise use u alone and s=l/m. Each Euler factor is at most
  1+O(m/(l log q_i)). Since log(i+1)≥(i/l)log(l+1) for i≤l
  and l!≥(l/exp(1))^l, M≤(C m/y)^l for an absolute C.
  Thus m M/2^t ≤ρ y c^(l+1) C^l. Choose c so exceptional
  weight is at most ηZ/4 uniformly. Here m=o(log N) even at l=1.

In every group the unused bits pay full cost. For the other
nonexceptional bits use log X≤H+D, so D/log X≥κ'/(1+κ')
where κ' is the applicable lower bound on D/H. Summing the
group inequalities gives the claims because Ση√Z=G√N,
the omitted terms are negligible and log v+2=O(log N).

[Lean](DoubleLabels.lean) checks the reduced fraction factorisation,
the two maxima and the quadratic inequality at the limiting threshold
([axioms](DoubleLabels.log)). The asymptotic proof is handwritten.
