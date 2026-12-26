# A fixed improvement beyond three quarters

With a=v₂(n), b=v₃(n), E=a log 2+b log 3, Δ=log n−2E, there
exists an absolute ε>0 such that every sufficiently large unitary
perfect n satisfies

    Δ ≥ (3/4+ε) log E.                                           (1)

The assertion concerns E→∞. Bounded a gives only finitely many
n by the valuation at 2 and the elementary integer-gap bound in
[Height (2)](Height.md). We use classical p-adic logarithmic
forms and the Subspace Theorem, without abc or Vojta.

## Two possible sources for the missing abundance

Use [SecondDeficiency](SecondDeficiency.md), including all notation.
For the estimates before its final comparison we can take

    Δ≤(3/4+ε)log E,     0<ε<1/250.

Indeed the preliminary reduction applies with δ=1/4−ε.
The bound B≪√p there is now B≪p^(1/2+2ε)≤p^0.51 for large p.
All arguments through H≥p use only B=o(p), including the exact
exclusion of N=0. In particular j,A≪B, q₁=2jp+1, B=kP,
q₀=2kp+1, K=Pq₀−A is supported on 2 and 3, and

    H=P q₀ q₁−K(q₁+1) ≥ p.

Thus the missing log abundance is at least c/(pjB) for some
absolute c>0. The rows at 2 and 3 contribute exponentially little.
By the geometric spacing in SecondDeficiency, at least one of the
following must occur, with absolute implied constants.

* A remaining binary seed q₂ satisfies q₂≪pjB.
* A ternary seed Q satisfies Q≪pjB.

In the second case take the smallest ternary seed. We exclude
the first case throughout B≤p^0.51 and then exclude the second
for a sufficiently small fixed ε.

## Binary alternative

Put u=u₁ and h=v₃(q₁+1), so jp+1=u·3^h. Write
q₂+1=2v·3^(h+d) with d>0. By the geometric spacing proof,

    v·3^d=u+tp,       t a positive integer.

The ratio (q₂+1)/(q₁+1) is O(B), hence t≪Bu/p. Also u≤2P,
v≤4P/u since the two stripped factors multiply into P.
It follows that

    p^0.49 ≪ u ≪ p^0.51,     t,k,v,P/u ≪ p^0.02,
    j ≪ p^0.51,              3^h ≫ p^0.49.

Write U=v·3^(d−h)=u(u+tp)/(jp+1). The two identities give

    c=(u²−U)/p=jU−tu,           ju−t=c·3^h,
    j² U = tc·3^h + jc + t².                                     (2)

Here U≍tu/j≪p^0.53/j, so c is positive and O(p^0.02).
The denominator of U in lowest terms is at most max(1,v/U)
which is O(p^0.04) since v/U≪vj/(tu). Thus c has denominator
O(p^0.04) by jU−tu, and numerator O(p^0.06).

We need j≥p^0.20. Otherwise 3^(d−h)=U/v≫p^0.27, so U and c
are integers. The last identity in (2) forces the positive integer
jc+t²≪p^0.22 to be divisible by 3^min(d−h,h)≫p^0.27, impossible.

Now define the positive rational

    C=4(B/u)² c (v/t)³.

Its numerator and denominator in lowest terms are each O(p^0.16).
Indeed P/u has denominator at most two and kP/u=B/u≪p^0.02,
so the exponents in this bound are 0.04+0.06+0.06. We have

    C·3^(3d)/(2pB)² = (1−U/u²)(1+u/(pt))³,
    K²/(2pB)² = 1+O(1/p).

The second identity uses A,P≪B. In the first,
U/u²≪t/(ju)≪p^(−0.67), whereas u/(pt)≫p^(−0.53)
and u/(pt)≪p^(−0.49). Thus

    0 < C·3^(3d)/K² − 1 ≪ p^(−0.49).                             (3)

For completeness write this ratio X/Y in lowest terms. Its
height max(X,Y) is O(p^4) since 3^d=(u+tp)/v≪p^1.02 and
K≪p^1.51. The part of XY outside 2 and 3 is O(p^0.32).
Apply [Schlickewei's theorem, Bilu Theorem 2.3](https://arxiv.org/pdf/0907.2098#page=4)
to the forms X−Y,Y at infinity and X,Y at 2 and 3.
Their product of absolute values is

    |X−Y|/X · [XY] outside 2 and 3 ≪ p^(−0.17),

at most max(X,Y)^(−0.03) for large p. Only finitely many ratios
can occur, contradicting (3) on any unbounded sequence. This
excludes the binary alternative.

## Ternary alternative

The smallest ternary seed Q=2br+1 has minimum w=v₂(Q+1)
by geometric spacing. As Q+1=2^w z with z≤P,

    2^w ≫ p²/B ≥ p^1.49.

Here b≡3 mod 8. As in [InverseDigits (2)](InverseDigits.md),
3^b≡−5 mod 2^(w+2) and 2^(w−1)|br+1. In particular r
is odd. Raising the first congruence to r and using
3^(br+1)≡1 mod 2^(w+1) gives

    2^(w+1) | 3·5^r+1.

By [Yu's 2-adic estimate as stated by Brindza and Erdős, Lemma 2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6600AEB6CBA4CE2449231E9796E82BDC/S1446788700033255a.pdf#page=5)
there is a fixed C₀≥1 such that
v₂(3·5^r+1) ≤ C₀ log(2r). Use the odd integers −3 and 5,
exponents 1 and r, and auxiliary prime 3. Their product with
these exponents is negative, so cannot be 1. The degree condition
is nine. Indeed X³+3 is Eisenstein at 3 and its discriminant
is −243. Thus 5 is unramified in the first cubic field and
X³−5 is Eisenstein at any place above 5.

Consequently r≫p^κ for κ=1/(C₀ log 2)>0. Yet
r≪jB/p≪B²/p≪p^(4ε). Fix
ε=min(1/500,κ/8) to obtain the contradiction proving (1).
The numerical value of C₀ is not estimated here. In particular
this argument does not assert a coefficient of 0.752.

## Scope

This excludes a fixed interval above the former endpoint. It
does not exclude the rest of the isolated squares or provide
an upper bound on Δ for arbitrary solutions.

[Local arithmetic checks](check_second_deficiency.py) and [output](second_deficiency.log)
exercise finite identities. They do not prove the asymptotic estimates.
