# A valuation bound for several returns on one path

Use binary logs in the first two sections. Let n be unitary perfect,
a=ν₂(n) and w=ν₂(a). Use any directed spanning tree from 2 as in
[PathSpacing](PathSpacing.md). In each branch from 2 choose at most
k odd vertices, all on one descending path in that branch. Keep their
payments h=ν₂(Q+1), where Q is the full power of the vertex in n.
Let F be the sum of all omitted payments and J the sum of log I on
the chosen paths up to their last marks, where I is Q divided by its
incoming edge value. Empty choices cost nothing in J.

For 1≤k and w≥4k we obtain with absolute constants

    F + 2J ≫ a^(1/(k+1)) w^(k/(k+1)) / k².                  (1)

For a power of two this gives √(a log a) for one payment and
a^(1/3)(log a)^(2/3) for two comparable payments, up to constants.
For one payment this improves the earlier √(a log log a) in that
regime. For two incomparable marks the [older bound](TwoReturns.md)
still applies. Large omitted payments or additional inputs are
allowed, so this does not bound a.

## Exact path inequality

Write X for the first edge, a power of an odd prime q dividing
2^a+1. The order of 2 modulo q divides 2a but not a, so
X≡1 mod 2^w and X>2^w. Along the path let Y_i be the incoming
edge with Y_1=X, and set Y_(last+1)=1. Define O_i by

    I_i Y_i + 1 = O_i Y_(i+1).

Write W=∏ I_i and V=∏ O_i / 2^T, where T is the sum of all
marked payments on this path. The path ends at a mark. Put
L=log(4WV). If there are m marks, then

    w ≤ m L + log V.                                          (2)

Indeed at mark j let S_j be the cumulative marked payments,
S_0=0. Substituting along the prefix through that mark gives

    C X + B = 2^S_j A Y_(i+1),

where C is the prefix product of I, A is the prefix product of O
after removing marked powers of two, and B is positive. Each term
of B takes the O factors strictly before a stopping vertex and the
I factors strictly after it. Dividing by C times the product of O
strictly before the mark bounds the sum by 1+1/2+1/4+… since
every preceding O is even. Thus B+C ≤ 4WV 2^S_(j−1).
The left side after replacing X by 1 is divisible by
2^min(w,S_j). Consequently

    min(w,S_j) ≤ S_(j−1) + L.

Up to and including the first crossing of w this gives
min(w,S_j) ≤ jL. If there is no crossing, the final identity
WX+B=2^T V gives w<T+log V, proving (2) also in that case.

## Summation

Set D=log(WV). By (2), w≤2k+(k+1)D, so D≥w/(4k)≥1.
The number of unmarked vertices on the path is at most log V.
In the local polynomial bound (2) of [TwoReturns](TwoReturns.md)
the complexity parameter is therefore at most 1+k+2D≤4kD.
It follows that

    T ≪ k a^(k/(k+1)) (4kD)^(1/(k+1)) + 4kD
      ≪ k² (a/w)^(k/(k+1)) D.

The first edges multiply to a divisor of 2^a+1. Multiplying
2^T V/(WX)=∏(1+1/Q) across the disjoint paths gives at most 2.
Since ΣT=a+1−F, this implies ΣD≤F+2J+log(1+2^(−a)).
Summation proves (1), including the case F≥a/2 directly.

## A related bound at any starting prime

Now use natural logs and the single-return notation of
[PathSpacing](PathSpacing.md), with N=e log p and M=ν_p(e) log p.
For M>0, the omitted weight plus twice the extra input logs
is ≫ √(N M) for large N. To see this take 2d=ord_X(p) for the
whole first prime power X=q^f. Thus d divides e, p^d≡−1 mod X
and c=e/d is odd. Since p differs from q, the p-part of d divides
q−1 by Euler's theorem, hence divides X−1. For a path compressed
as CX+B=A p^h write H=h log p and V=log(4AC). Then

    min(H,ν_p(d) log p) ≤ log(B+C) ≤ V.

If H>4V this implies M≤V+log c≤cV. The local collision in
PathSpacing gives c H²≤14 NV, so M H²≤14 NV². Smaller H satisfy
the same estimate with 16 in place of 14 since M≤N. Sum and
apply (3) of PathSpacing and its bound for ΣV to conclude.

[Lean](PowerPath.lean) checks the local divisibility estimate and
the real inequality for scaling the collision ([log](PowerPath.log)).
[Integer checks](check_power_path.py) test (2) and the prefix
identities on actual and synthetic paths ([counts](power_path.log)).
All actual examples have w≤1. Synthetic paths test w up to 128
without assuming they come from perfect numbers. The global proofs
are on paper and (1) uses the earlier polynomial estimate.
