# A strict improvement on the quarter coefficient

Write n=2^a ∏ q_i^e_i for a unitary perfect number, with odd full powers X_i=q_i^e_i in increasing order and m odd bases. All logs except ln are binary. Put H_i=log X_i, h_i=log q_i, L=log H_m and Q=Σ log e_i. Using the fixed-parameter [rational abc input](Height.md), the following bound holds as a→∞:

    Q ≤ mL − (1+κ)L² + o(a²) ≤ m²/[4(1+κ)] + o(a²),              (1)
    α = 1/(40 ln 2),     β = log(4/3)/3,     κ = αβ/[2(α+β)].

The coefficient 1/[4(1+κ)] is about 0.24647432, strictly below 1/4. The estimate is unrestricted in the number of repeated primes and their transfer pattern. It rules out the hypothesis of [NearEquality](NearEquality.md), not all possible infinite families.

The external input throughout is (1−η) log z ≤ log rad(xyz) + Z for coprime x+y=z, for each fixed η>0 sufficiently small and a constant Z=Z(η). We may take Z≥1 and η≤1/1000. Whenever the three integers have common divisor g, a bound for the radical after reduction of the form R/g gives (1−η) log z ≤ log R+Z, since restoring g drops a favourable η log g.

## Two consecutive gaps

Use [the adjacent cuts](Upward.md) with I_i,L_i the entering and leaving products for the suffix starting at i, D_i=L_i−I_i, X_i+1=A_i U_i with U_i paid to later rows, and J_i the part of X_i supplied from outside the suffix. Write K_i=J_i A_i. Use primes for subsequent indices when suppressing i. Then

    D X=I+K D',         K I'=I(X+1).

Eliminating both I and I' gives the new identity

    K D' X' = D X² + E,
    E = (D−K D') X + K(K' D''−D').                            (2)

Use the [shifted log sizes](Overlap.md)

    c=log(4m),   C=2c+1,    b_i=log I_i+C,   f_i=2b_i−b_{i+1},   p_i=f_i/b_i.

We have log(D_i K_i)≤f_i, 0≤p_i<2 and b_i−f_i−1≤H_i≤b_i. Indeed D_i≤2^c I_i/(X_i+1), b_i−f_i=log(U_i/J_i) and X_i+1≤2 X_i.

## A four-step alternative

A prime is introduced at step j when it first occurs in X_j(X_j+1), after counting all divisors of 2(2^a+1) as initially known. Fix a log threshold W≥1. Suppose i+4≤m and

    b_i ≥ 1000 (mW+C+Z+10).

Then either

    p_i+p_{i+1}+p_{i+2}+p_{i+3} ≥ 1/5,                         (3)

or one of i,i+1,i+2 introduces at least two primes with log greater than W.

Suppose neither conclusion holds. Throughout these four steps b grows by factors between 1.8 and 2. At any adjacent pair of the four steps, 2f+f'≤(2p+2p')b≤0.4b. Two applications of abc yield

    log rad(I U) ≥ 0.59 b,                                     (4)
    log rad(I) + h ≥ (1−η)log I − f − f' − Z.                  (5)

For (4) use I+(D+K D')=D A U and bound the radical after reduction by rad(I U) D A (D+K D')/g. The extra log cost is at most 1+2f+f'. For (5) use I+K D'=D X, with extra cost log(D K D')≤f+f' beyond rad(I) q_i. All constants fit by the size hypothesis.

At either of the first two steps the row base must satisfy

    h ≤ log J + W.                                             (6)

Otherwise the base is new above threshold, since if previously seen it divides J. No prime in U above threshold can then be new. Each previously seen prime of U divides I since its target is later, so

    log rad(I') ≤ log rad(I U) ≤ b+mW ≤ 1.001 b ≤ 0.557 b'.

But then (5) at the next step implies h'>log J'+W, since 2f'+f''≤0.4b' and log J'≤f'. The same argument at this next step gives log rad(I'U')≤log rad(I')+mW<0.59 b', contradicting (4). This proves (6).

Apply (2) at the first step. If E=0 then X divides K D' by coprimality with X', impossible because log(K D')≤f+f'≤0.4b and H≥0.8b−1. Also

    log |E| ≤ H + f + f' + 3,

by bounding the four summands separately, using f''≤4b/5≤H+1. Apply abc to (2), moving E across if negative. Before reduction the largest term is at least X². The radical after reduction is at most D K D' q_i q_{i+1} |E| /g. Thus by (6),

    2(1−η)H ≤ H + 3f + 2f' + 2W + 3 + Z.

Indeed log(D K D')+h+h'≤2f+f'+2W since log(D' J')≤f'. Using H≥b−f−1 gives

    (1−2η)b ≤ 4f + 2f' + 2W + 4 + Z ≤ 0.8b + 2W + 4 + Z,

a contradiction. This proves the alternative.

## Integrating the two kinds of loss

Let l(y) count H_j≤2^y, R(y) count h_j>2^y, and M(y) count steps introducing at least two primes above the log threshold 2^y. Let d_j=−log(1−p_j/2)≥p_j/(2 ln 2). For 0≤y<L,

    l(y) ≥ y − log b₁ + Σ_{j≤l(y), j<m} d_j.                  (7)

This follows by taking logs in b_{j+1}=2b_j(1−p_j/2), since b_{l(y)+1}≥H_{l(y)+1}>2^y. From the scale argument in [Height](Height.md), for y above an O_η(log(a+2)) starting scale,

    R(y) ≥ L−y−O_η(log(a+2))−m log(1+η)+log(4/3) M(y).        (8)

Indeed the log potential starts at most y+O_η(log(a+2)). The multiplicative increase with k new primes above threshold is at most 1+η+k, bounded by (1+η)2^k times 3/4 when k≥2. The total k is at most R(y).

Take a starting scale y₀≥0 of size O_η(log(a+2)) large enough for (8), for 2^y₀≥b₁ and for 2^y₀≥4000(m+C+Z+10). If L≤2y₀+5 the desired estimate already follows from Q≤mL. For x in [2y₀,L−4), use the last i with log b_i≤x. This exists, and i+4≤m by b_m≥2^L and doubling. We have b_i>2^(x−1), and b_{i+j}≤2^(x+j). Apply (3) and its alternative with W=2^(x−y₀).

Partition this x interval into S where (3) holds and its complement P. Each possible i occurs on a set of length at most one since x lies between log b_i and log b_{i+1}. For x in S the sum of d_j over the four steps is at least 1/(10 ln 2). For x≤y−4 all these steps have H_j≤2^y. A fixed j belongs to at most four possible windows, so the extra sum in (7) is at least

    α · length {x in S : x≤y−4}.

For x in P with x≥y+y₀ at least one of the first three steps is counted by M(y). Each step occurs in at most three such windows. Thus the last term of (8) is at least

    β · length {x in P : x≥y+y₀}.

Integrate m−l(y)−R(y) over 0≤y≤L to obtain Q, since each prime contributes exactly the length between log h_i and log H_i. The interval below y₀ costs at most m y₀. The two savings together on [y₀,L] are at least

    ∫_S α (L−x−4) dx + ∫_P β (x−2y₀) dx
       ≥ ∫₀^L min(α(L−x), βx) dx − O_η(L log(a+2))
       = κ L² − O_η(L log(a+2)).

Finally m≤a+1 and L≤m+log b₁. The remaining errors are O_η(a log(a+2))+mL log(1+η). First take a→∞, then η→0. Completing the square gives (1).

## A second consequence for peak height

The same argument separately gives

    L ≤ m/(1+2κ) + o(a).

Indeed at y=L all rows are low. For (7) at this endpoint use b_m≥2^L and sum the losses through m−1, giving m≥L−log b₁+Σ d_j. All windows in S contribute, so m−L≥α |S|−O(log a). At y=y₀ all windows in P contribute to (8), hence m−L≥β |P|−O_η(log(a+2))−m log(1+η). Multiply the first inequality by β/(α+β), the second by α/(α+β) and add. Since |S|+|P|=L−O_η(log(a+2)), the claim follows after letting η decrease. The small L case is immediate.

## Verification scope

[Lean](SquareGap.lean) checks (2), a numerical inequality forcing a new base in the next row, and the final incompatible inequalities of the four-step argument. The [Lean output](SquareGap.log) lists only the standard axioms. The [exact replay](check_square.py) checks (2) on every consecutive triple in every subset of the five examples, using the corresponding external inputs. It also checks the window multiplicities on synthetic walks and encloses the coefficient by a rational logarithm series. See [output](square.log). No example with zero E occurred, so the divisibility proof of that case matters. Neither the full argument nor the external abc proof was checked by this Lean file.
