# A half transfer to a different prime forces every side factor to be small

**Proposed conditional theorem.** Use the rational-point case of
[OpenAI, truncated Vojta inequality, Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249)
with the sequence conventions of [PrefixTorus](PrefixTorus.md) and
[ReturnSurface](ReturnSurface.md#A-height-convention-over-a-small-coefficient-field).
This is a written argument. The external proof and the geometric
application have not been independently verified. Logs are binary.

Take a path of distinct odd full powers Q_0=X=s^f,...,Q_l in a
unitary perfect number. Set H=log X tending to infinity. Write

    Q_i+1 = o_i Q_{i+1}/j_i    (0≤i<l),       Q_l+1=Y.

Here j_i is the full power divided by the path payment. Assume

    log s + log(l+2) + Σ log j_i = o(H),
    log Y = (1/2+o(1))H,     ν_r(Y) log r = (1/2+o(1))H,

where r is a prime different from s with log r=o(H). Then

    max_{i<l} log o_i = o(H).                                      (1)

The other factors of Y have total log o(H). No bound on path length
other than the displayed condition is used.

## Two cuts on one path

Use the sequence field L, the small field k and a nonprincipal
ultrafilter as in PrefixTorus. Heights and local weights in the
proof below are divided by H and passed to the limit. Set δ=1/2.
Multiplying the path identities gives

    W = Y ∏ o_i / (X ∏ j_i) = ∏_{i=0}^l (1+1/Q_i).

The total log of the o_i is δ in normalised units. The last row
has height δ, and every preceding row has height at least δ in
the limit, uniformly, by tracing back payments with Σ log j_i=o(H).
More explicitly Q_i+1≥Q_{i+1}/j_i and the product of the abundance
factors on any subpath is at most 2. Thus −log(W−1)/H tends to δ
by bounding the product minus one above by twice the sum of the
reciprocals and below by the final reciprocal.

In fact h*(W)=1. To see the possible cancellation explicitly, put
N=X∏j_i, L₀=Y∏o_i, E=L₀−N, g=gcd(N,L₀). Their normalised log
sizes are 1,1,δ and γ respectively. Only s can contribute a
positive share of g. Since Y has negligible radical and negligible
s-part, log rad(L₀)/H is at most δ−γ in the limit, after removing
the repeated copies of s. Also log rad(E/g)/H≤δ−γ in the limit.
Rational abc for N/g+E/g=L₀/g gives 1−γ≤2δ−2γ, hence γ=0.
In particular the pole weight of W at s is 1, and its zero weight
at r is at least δ.

Suppose a side factor o_m has limiting log size b>0. Put

    A=∏_{i>m} o_i,     C=∏_{i≤m} o_i,      J=∏_{i>m} j_i,
    ε=lim log A/H,     0≤ε≤δ−b.

Expanding backwards below the cut gives J Q_{m+1}=AY−B with B
a positive integer of log size at most (ε+o(1))H. Indeed start
at the leaf with (A,J,B)=(1,1,1) and replace the triple by
(o_i A,j_i J,o_i B+j_i J) at each step. This gives B≤(l+1)AJ.
Define

    V=B/(AY),       F=W(1−V)=∏_{i=0}^m (1+1/Q_i).

Here V is nonconstant over k since it is positive and exponentially
small. Its normalised height is at most δ+ε<1. The height of Q_m
is δ+ε+b by subpath multiplication. As above, the archimedean
proximity −log(F−1)/H tends to δ+ε+b.

## The cut forces a curve

If W,V are algebraically independent over k, take their product of
projective lines and resolve the boundary of zeros and poles of W,V
and the zeros of F−1. The two top forms

    dlog V ∧ dlog W,       dlog V ∧ dlog(F−1)

are log sections. Poles of F−1 are covered by the original boundary.
Their ratio is F/(F−1). The section height inequality followed by
truncated Vojta therefore gives

    h*(F−1) ≤ δ+ε + h*(F−1) − (δ+ε+b).

Indeed the old prime support is covered by X,Y, the j_i, A,C,B,
of total radical log at most δ+ε in normalised units. New primes
divide the reduced numerator of F−1, whose log is its height
minus the archimedean proximity. This is impossible for b>0.
Thus V is algebraic over k(W).

## Three places rule out a nontrivial cover

Here is a useful separate lemma. If h*(W)=1 and W has normalised
pole weight 1 at s, zero weight at least 1/2 at r and proximity
at least 1/2 to 1 at infinity, with log(sr)=o(H), then **every
element of L algebraic over k(W) belongs to k(W)**.

Take the smooth projective curve over k of any such simple extension,
with W of degree d. Use the height functional μ of ReturnSurface.
On a curve μ(D)=deg(D)/d. Indeed μ is nonnegative on effective
divisors, every positive-degree divisor has an effective multiple
by Riemann–Roch, and μ(W*∞)=1. Comparing arbitrarily large
multiples of degree-zero divisors with a fixed positive divisor
gives zero on degree zero.

Take D to be the reduced inverse image of 0,1,∞. Write e_0,e_1,e_∞
for the maximum geometric multiplicities in these respective fibres.
The three local contributions to D at r, the real place and s
are bounded below in total by

    1/(2e_0) + 1/(2e_1) + 1/e_∞.

This follows from the divisor comparisons W*[i]≤e_i D and local
functoriality. The three places cost o(H) in the truncated count.
At all remaining places the count is bounded by the remaining
height of D. Truncated Vojta therefore gives

    1/(2e_0) + 1/(2e_1) + 1/e_∞ ≤ (2−2g)/d,                       (2)

where g is the genus. To spell out the relative-model detail,
descend the curve, map and boundary to a finitely generated field
of small coefficients and resolve a projective total model over
a smooth model of those coefficients. Include the horizontal
boundary and the exceptional and vertical divisors needed over
the bad base locus. On the smooth family over a dense open base
the canonical bundle restricts to the curve canonical bundle
and the boundary restricts to D. Vertical terms cost o(H), even
for local comparisons, by bounding them by pullbacks from the
base. The usual count ≤ height minus these three local terms
has only the additional log s+log r and fixed bad-prime errors.
This proves (2) also for moving primes and coefficients. No
rationality of the geometric points over 0,1,∞ is required.

Consequently g=0. Riemann–Hurwitz gives e_0+e_1+e_∞≤2d+1 by
keeping one point per fibre. Cauchy–Schwarz bounds the left side
of (2) below by (1+√2)^2/(2d+1), strictly greater than 2/d
for d≥2. Thus d=1, proving the lemma.

Apply the lemma to V. A nonconstant rational function of W over k
has normalised height its positive integral degree, by the curve
height formula (or the resultant bound). This contradicts
h*(V)≤1−b and proves (1).

## Four incoming transfers

Under [FourInputs](FourInputs.md), including P≤CA and its size
condition, there is some fixed p>1 for which

    ||H||_p = O(P+1+J+M_out+L₄),

where L₄ is the sum beyond the largest four individual arrivals
per target from the S-trees. This conclusion needs the geometric
input above in addition to the rational abc argument in FourInputs.

Otherwise take its diagonal sequence and choose a typical root and
the first two ranked payments with the stated limiting properties.
The first pays a different root r since its target has asymptotically
twice the height. The sending row has height H_s/2+o(H_s) and pays
that much to r. Its path satisfies the starting assumptions since
D_S+log(2a+2)+j_s=o(H_s). The second row sends H_s/4+o(H_s).
Neither ranked row can precede the other, since each spends all
but o(H_s) on its own transfer. At their divergence the side factor
on the first path has log size at least H_s/4−o(H_s) by tracing
the second path backwards. This contradicts (1). Only two ranks
are needed and this application does not use CompressedReturns.

The estimate does not control L₄, P or M_out in general. It does
not prove finiteness of unitary perfect numbers.

[Lean checks](HalfTransfer.lean) cover the gcd inequality, the
backward substitution, the independent-case numerical contradiction
and the degree inequality ([axioms](HalfTransfer.log)). The last
uses 7/10 in place of 1/√2. [Exact tests](check_half_transfer.py)
check all simple odd paths on the five known examples, including
partial inputs, and the degree inequality through degree 100
([counts](half_transfer.log)). These are local controls only.
