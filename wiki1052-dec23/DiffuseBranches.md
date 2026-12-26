# Where repeated powers must send their extra weight

**[Uniform test for distinct Mersenne factors](MersenneLift.md).** For every odd prime p and 1<e<2^128, the odd part of p^e+1 can be a product of distinct Mersenne primes only for p=e=3. The [elementary replay](mersenne_lift.log) covers 1,299,291 residue cases. [Local Lean checks](MersenneLift.log).

**Proposed conditional theorem for Erdős 1052.** Use the truncated
Vojta and finite-cover inputs of [SharedTerminals](SharedTerminals.md),
including the written geometric deductions there. These inputs
have not been independently checked. Logs are binary.

Take unitary perfect n, a=ν₂(n) growing, X_y=y^e_y the full powers,
H_y=log X_y and t_y=ν₂(X_y+1) for odd y. Call the primes dividing
2^a+1 seeds S. Split the odd nonseeds T into B, those dividing
X_q+1 for at least one seed q, and R, the rest. Write T_R=Σ_R t_z.
Consider the near equality regime of [ThirdReturn](ThirdReturn.md),

    log n = 3a + T_R + o(a).                                        (1)

Define the extra log weight of the odd powers by

    Q = Σ_{odd y} (e_y−1) log y.

For any fixed K≥1 and L>0, take all pairs y,z with

* y in B, e_y odd and at least three,
* z in R, e_z=1 and z divides X_y+1,
* L log a < t_z and log z < H_y/K.

Then

    Σ_pairs t_z ≥ Q − o(a)
                = 2a + T_R − log rad(n) − o(a).                      (2)

The equality on the right is up to o(a). Each z has a unique
supplier, so the sum contains no duplicate. One can additionally
require log oddpart(z+1) ≤ ε t_z for any fixed ε>0. In particular,
a positive proportional radical shortfall in (2) forces repeated
suppliers with arbitrarily many such targets. For any fixed d one
can delete the d largest targets of **each** repeated supplier
and keep the same lower bound, even with the two size restrictions.

This addresses the loss from retaining just one target per source in
[DiffuseMatching](DiffuseMatching.md). It allows unbounded numbers
of rows on both sides. A lower bound on the weight missed by small
lists does not give a contradiction when the actual lists are long.

## The exact accounting

Put Y=2^a+1, V=∏_S X_q/Y, W=∏_R oddpart(X_z+1), and
Z=∏_T oddpart(X_y+1)/∏_R X_z. All three are positive integers
by the incoming valuation identity. By the exact product in
[ThirdReturn](ThirdReturn.md#counting-every-prime-beyond-the-second-step),

    log(V W Z)=o(a).

Indeed the omitted abundance products are bounded and the seeds
supply at most two binary units each. There are m=o(a) odd primes
by the factorial bound and (1). The extra weight of seeds is
log V + log(Y/rad(Y))=o(a) using the line case at 2^a.

Keep as targets only the primes z in R with e_z=1 and t_z≥2.
The discarded members of R have total H_z=o(a), since for each
one X_z≤4 oddpart(X_z+1)^2. For e_z≥2 use 2^t_z≤z+1≤2√X_z,
and for t_z=1 use X_z<2 oddpart(X_z+1). For kept targets write
u_z=log oddpart(z+1). Then Σ u_z≤log W=o(a) and the total absolute
difference between log z and t_z is o(a).

Assign each kept target to its unique supplier y in T. Let U_y
denote their total log prime weight in that row. The total unused
odd output is

    Σ_T (log oddpart(X_y+1)−U_y) = log Z + Σ_discarded H_z = o(a).

All even exponents in T have U_y=0 since their shift cannot have
a prime factor 3 modulo 4. Their total full height is therefore
o(a). Repeated rows in R have total full height o(a) by the same
discard estimate above. Thus Q is accounted for up to o(a) by
the odd repeated rows in B alone. Call this set D.

## A bounded number of large targets in each row

For any selection of at most d kept targets per row, d fixed, let
P_y be their total log prime weight. Uniformly in the selections,

    Σ_{y∈D} max(0, P_y−(log y−t_y)) = o(a).                          (3)

Here is the local argument that permits summation. For every ε>0
there are η>0 and H₀ such that whenever H_y≥H₀ and the selected
targets have Σ u_z≤η H_y, we have P_y≤log y−t_y+ε H_y.
Otherwise take a sequence of rows with η tending to zero and
normalise by H_y. Keep just the targets with positive limiting
log rates. Each has t_z/H_y tending to that same positive rate.
If no target remains the bound follows from t_y≤log(y+1).
Otherwise e_y is bounded by [SaturatedPaths (2)](SaturatedPaths.md)
with starting power X_y, target z and small prime set {2}.
On this scale z+1 has negligible log radical. Apply the
[single supplier inequality (3)](SharedTerminals.md#one-budget-for-all-payments-from-y).
Its proof uses only the individual divisibilities, fixed exponent,
positive rates and negligible radical of the selected shifts.
It needs no size comparison with a, nor concentration of the
other rows of n. This contradicts the fixed loss ε.

Rows below H₀ cost O(m)=o(a), with the constant allowed to depend
on ε,d. Rows failing the u_z test have total H_y≤log W/η=o(a)
by unique supply. On the remaining rows sum εH_y≤ε log n and
then let ε tend to zero. This proves (3).

## The part outside every bounded list

For any such lists,

    Σ_D (U_y−P_y) ≥ Σ_D (H_y−t_y−log y+t_y) − o(a) = Q − o(a).

In fact 3Σ_D P_y + 2Σ_D t_y ≤ Σ_D U_y+o(a) since H_y≥3 log y.
Hence at least two thirds of the odd output from D must lie
outside the lists, up to o(a). Include in the lists every target
with log z≥H_y/K and the d largest targets per row. Their number
per row is bounded because U_y≤H_y for odd y. Thus both deletions
are allowed together.

Finally among the kept z with t_z≤L log a and u_z≤(log a)/2
there are at most O_L(√a log a) possibilities by writing
z=2^t_z oddpart(z+1)−1. Their total t_z is o(a). Those with
t_z≤L log a and larger u_z have total t_z at most 2L log W=o(a).
The additional cutoff u_z≤εt_z costs at most log W/ε in lost
binary weight. This proves (2) after replacing log z by t_z.
The identity log n=log rad(n)+a−1+Q gives the radical form.

For example, if Q≥γa, take K large relative to d/γ. Rows with
at most d qualifying targets contribute at most d log n/K+o(a).
This forces a positive fraction of a from rows with more than d
qualifying targets. Alternatively delete their d largest qualifying
targets directly by the same bounded-list estimate.

[Lean](DiffuseBranches.lean) checks five numerical implications
([output](DiffuseBranches.log)). [Finite checks](check_diffuse_branches.py)
verify the exact ledger for all five known examples and 8,864
partitions of 2,216 synthetic rows ([output](diffuse_branches.log)).
They do not verify (3) or the asymptotic hypotheses.
