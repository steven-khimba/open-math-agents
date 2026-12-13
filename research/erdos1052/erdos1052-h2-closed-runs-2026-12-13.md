# Large costs halve along closed runs

Take any run of consecutive nonempty prefixes in any ordering of the
odd full powers of an even unitary perfect number. Use the
[cut notation](erdos1052-h2-cut-defects-2026-12-13.md). Call a cut
closed when F=1, so that its incoming product is 2^s+d. Assume only
that the cuts **in this run** are closed with d≤M. Put L=log₂(2M).
Let s₀ be the starting cost minus one, Δ the total cost of the added
rows and r their number. Then

    Δ ≤ O(√(s₀ L)) + 2^(M+O(L)),
    r ≤ O(log₂(2+s₀)) + 2^(M+O(L)).                           (1)

This localises the [defect bound](erdos1052-h2-defect-only-2026-12-13.md).
Neither the earlier nor the later defects or transfers are bounded.
In particular, for fixed M a closed final run covering more than
order √a of the total binary cost must contain a defect above M.

## The local divisor restriction

Above s≥C L for a sufficiently large absolute C the argument in
[large prefixes](erdos1052-h2-defect-cycles-2026-12-13.md) uses only
the two adjacent cuts to force the added power to be simple, with
log₂ R ≤ s/8 for its shared product R. It follows for any consecutive
pair of such transitions that the second shared product divides
the first: it divides the first times the newly added prime and is
strictly smaller than that prime. This uses the constant form of abc
as in the linked proof.

Let the three successive defects be d,f,g and the costs t,u. Write

    X=2^t d−f,     Y=2^u f−g,     Y | X.

Here X,Y denote shared products. The defects are odd and gcd(d,f)=1
since X divides 2^s+d and hence gcd(X,d)=1.

**If Y>4M² then t>u and 2u ≤ t+log₂(2M²).**

First X=Y is impossible. In that case both 2^t and 2^u exceed 4M,
so f=g by subtraction modulo the smaller power. Equal closed states
force g=f=1 and u≤2 by the adjacent cut lemma, impossible.

If t<u then 2^(u−t)f≤d+g/2^t≤2M by X≥Y. But Y divides
dg−2^(u−t)f² by eliminating the powers of two. This nonzero
odd difference has magnitude at most 2M², impossible. If t=u,
Y divides dg−f² so dg=f². Coprimality gives d=1 and then g=f².
As gcd(f,g)=1 this forces f=g=1 and X=Y, already excluded.

Finally if t>u then Y divides 2^(t−u)dg−f². The difference is odd
and its magnitude is at most 2^(t−u)M². Also Y≥2^(u−1) since
Y>g. This gives the claim.

## Summation

If the run starts below C L, its initial portion through the first
crossing costs O(L) by t=O(L+√(sL)) from the adjacent cut bound.
The first remaining cost therefore satisfies t₁=O(L+√(s₀L)).
The shared products form a divisibility chain, so those above 4M²
come first. In that portion each cost exceeds log₂(4M) by the
formula X=2^t d−f. Subtract log₂(2M²) from the costs. The positive
parts now at least halve at each successive step. There are at most
O(1+log₂(2+t₁)) steps before the cost drops below log₂(2M²)+1:
while the shifted cost is at least one it halves, and the original
costs strictly decrease. There are only O(L) more steps with smaller
cost. Summing the geometric part and the offsets costs
O(t₁+L log₂(2+t₁)+L²)=O(t₁+L²), using L log₂(2+t₁)=O(L²+t₁).

Once the shared product is at most 4M², there are O(L) distinct
constant blocks. The [periodic prime argument](erdos1052-h2-defect-cycles-2026-12-13.md)
applies to any such block. It uses no terminal condition and costs
at most 2^(M+O(L)) per block. This proves (1).

## Only the final closed run and its predecessor are needed

For any ordering, take the maximal closed suffix of nonempty prefixes
(the full odd set is closed). Let M bound only its defects and that
of the single preceding cut, if present. Then

    a ≤ 2^(M+O(log₂(2M))).                                     (2)

Indeed, if the first prefix is already in this suffix, its sole row
is 2d+1 and s₀=O(L). Otherwise apply the last-transition analysis
of the [defect-only proof](erdos1052-h2-defect-only-2026-12-13.md).
A repeated closing row gives s₀=O(L) using just the adjacent defects.
For a simple closing row the preceding cost parameter s satisfies
2^s<M and the closed incoming product divides the preceding O.
We must replace the old growth estimate, which used all earlier
defects.

Let the preceding prefix have k≤s+1 rows, sorted afresh by increasing
full powers x₁,…,x_k for this estimate only. Its half abundance is
1−d/O. For j from 0 to k put V_j=2∏_{i≤j}x_i. Half the abundance
of the first j rows is strictly below one, hence its shortfall is
at least 1/V_j. On removing the remaining rows from the full
prefix, the shortfall is at most d/O+Σ_{i>j} 1/(x_i+1), by the
reciprocal product inequality. If O≤2M V_j, stop. Otherwise j<k
and x_{j+1}+1≤2k V_j, so V_{j+1}≤2k V_j². The procedure stops
at latest at j=k. Thus

    log₂ O ≤ log₂(2M) + 2^k log₂(4k) = O(ML).

This bounds s₀ even with arbitrary earlier cuts. Now apply (1).
The new criterion still lacks a uniform bound on the selected
defects. In particular a suffix consisting of only the final cut
leaves the preceding defect to control.

The script experiments/h2_closed_runs.py checks the strict divisor
calculation on 128 synthetic triples. Equality of shared products
is excluded separately by the actual cut conditions, which arbitrary
integer triples need not satisfy.
