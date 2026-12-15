# A growth penalty for few repeated bases

This continues the [linear reduction](../frontier-new/linear.md). Let M bound only the defects of the final closed suffix and its immediate predecessor in an arbitrary order. Let r count the distinct repeated odd bases in that predecessor (take zero if absent). Put L=r+3 and ε=1/(256 L 2^L). With binary logarithms, the paper conclusion under the same earlier inputs is

    a ≪ M^(5/8) + (log(2M))² M^(1−ε/(4L)).             (1)

The implicit constant is absolute. For fixed r this is a power saving over linear. In particular any unbounded family with M=O(a) needs r≥(1−o(1))log₂ log₂ a. This does not assume the reverse-greedy rule. The growth estimate for the exceptional closing step below is elementary. The final splice uses the previous abc-based estimates and the finite word certificate.

## Setup

Only simple closure needs work. In the [cut notation](../../research/erdos1052/erdos1052-h2-defect-only-2026-12-13.md), let p close a predecessor J of k rows with half-abundance 2^s p/O in lowest terms, d=O−2^s p. Then 2^s<M, k≤s+1, the sum of the k dyadic costs is s+1, and the next denominator 2^S+f divides O. The entire odd output of J to outside J is exactly p. In particular, output of any subset of J goes to rows of J or to p.

Sort J afresh by increasing full powers x₁,…,x_k. Set

    U_j=∏_{i≤j}(x_i+1),   V_j=2∏_{i≤j}x_i,   E_j=V_j−U_j,
    δ_j=E_j/V_j,          H_j=log₂ V_j,       G_j=H_j+8.

Each E_j is a positive integer. No bound on intermediate reduced defects in this new order is assumed. The final δ_k=d/O.

## Grouping and loss

Start at j=0. Stop as soon as δ_j≤2δ_k. Otherwise δ_j−δ_k≤∑_{i=1}^{k−j}1/(x_{j+i}+1) by the reciprocal product inequality. Since ∑_{i≥1}2^(−i−1)=1/2, some i≥1 satisfies x_{j+i}≤2^(i+1)/δ_j. Take the least such i and advance by i. Then

    H_{j+i} ≤ (i+1)H_j + i(i+1).

For i≥2 this gives G_{j+i}≤(7/4)^i G_j. Indeed i+1≤(7/4)^i and i(i+1)+8≤8(7/4)^i, first checked at two and then propagated by multiplication by 7/4. The latter propagation uses 4((i+1)(i+2)+8)≤7(i(i+1)+8). A singleton always satisfies G_{j+1}≤2G_j. Call it good if log₂ x_{j+1}≥(1−ε)H_j. Every other singleton satisfies G_{j+1}≤(2−ε)G_j.

## Near doubling forces distinct destinations

Suppose L consecutive good singletons start at j with H_j≥64 L (s+4). For every start i in this run,

    log₂ E_i ≤ ε H_i + 2,

since x_{i+1}≤4 V_i/E_i. Write H=H_j. Throughout these starts H_i≤2^L(H+8)≤2^(L+1) H, so log₂ E_i≤H/(128L)+2.

Consider only the first L−1 additions, so both adjacent E values satisfy this bound. For x=x_{i+1} one has

    E_i x = U_i + E_{i+1},
    gcd(x+1,U_i) ∣ E_i+E_{i+1},   gcd(x+1,V_i) ∣ E_{i+1}.

The first divisibility follows by adding E_i to both sides, the second from the definition of E_{i+1}. Thus any two of these new x+1 values share at most H/(128L)+3 bits of gcd. The total odd output paid to earlier rows divides gcd(x+1,V_i), by actual valuation conservation. Removing that output and at most s+1 binary bits leaves more than H/2 bits, since log₂(x+1)≥(1−ε)H and H≥64L(s+4).

No later simple row in J can receive an odd factor of x+1 because its prime would exceed x and x+1 is even. The only possible recipients left are the r repeated bases or p. At least one of these r+1 bases therefore receives more than H/(2(r+1)) bits from x+1. Two such additions cannot choose the same base, since their gcd would have more than H/(2(r+1)) bits, exceeding H/(128L)+3. There are L−1=r+2 additions. This contradiction proves the run bound.

## Total cost

At the stopping index j*, O≤2d V_{j*}. Before crossing the size threshold 64L(s+4), G is O((s+4)²), since L≤s+4. For a first crossing by i the group estimate gives O((i+1)(s+4)²), which is O((s+4)²(2−ε)^i) uniformly. If there is no crossing, use the threshold itself.

In the remaining m rows let b count all rows in nonsingleton groups and all nongood singletons. Runs of good singletons have length at most L−1, hence m≤Lb+L−1. The growth factor is at most 2^m(1−ε/2)^b ≤ 2·2^((1−ε/(4L))m). The crossing cost fits the same exponent since 2−ε ≤ 2^(1−ε/(4L)). As k≤s+1 and 2^s<M, this proves S≤log₂ O≪(log(2M))² M^(1−ε/(4L)). The other entry cases have S=O(log(2M)). Apply [the closed-run estimate](../frontier-new/spacing.md) and absorb √(S log(2M)) into S+log(2M). This proves (1).

If M=O(a), then log M and log a are asymptotic by the prior linear bound. Taking any fixed η>0 and assuming r≤(1−η)log₂ log₂ a along a subsequence makes ε log₂ M/(4L) grow faster than log₂ log₂ M, contradicting (1).

## Verification status

[Growth.lean](Growth.lean) checks the raw defect update and divisibilities, the overlap cap and an auxiliary group inequality. The full estimate and the assembly with earlier inputs are paper arguments only. The computed controls are separate.
