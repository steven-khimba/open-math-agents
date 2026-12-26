# Counting exceptional rows after cancelling smaller powers

For a unitary perfect n let X_p=p^v_p(n), a=v₂(n), and H=max_p log X_p,
using binary logarithms. A split prime receives parts of its full
power from multiple X_p+1. Count an odd row p once if it supplies
any split odd prime or t_p=v₂(X_p+1)≥9. Call the count R. Put θ
equal to Artin's constant divided by ln 2 and λ=1+1/θ.

**Result.** Uniformly as H tends to infinity,

    R ≥ (1/log(λ(1+λ)) − o(1)) log H.                             (1)

The coefficient is approximately 0.289105. The earlier coefficient
was 0.256912 for the sum of the two counts with overlap. This uses
the [path height estimate](EightSteps.md#a-uniform-height-estimate-on-each-path)
and its base-2 Artin density input. Individual payments, multiplicities
and branching are unrestricted.

**Refinement.** Fix 0<α<1/2. For each of the R rows put
w=log(X_p+1), d=(X_p+1)/2^t_p. Let M count those with log d≤w^α.
With the extra input in [DenseDivisibility](DenseDivisibility.md),

    log H ≤ R log(λ(1+λ)) − M log((1+λ)/2) + o(R).                (2)

If all but o(R) of the counted rows have such small odd parts,
the coefficient in (1) increases to 1/log(2λ), about 0.397969.
A further [scale bound](PathScales.md) applies when most paths,
including those at branches, satisfy the small odd part condition.

## Exact cancellation

Keep each odd row's link to its sole odd child when it pays the
child's full power with its entire odd output and t_p≤8. This
partitions the odd rows into paths, each read upwards by
y ↦ 2^g y−1, 1≤g≤8. Include 2^a as a singleton. All R counted rows
are path bottoms. The [path count](EightSteps.md#applying-the-forest-estimates)
with the union in place of the sum gives k≤2(R+4)+1 paths.

Order the paths by increasing bottom X. Just before a path let U/V
be the reduced product of 1/2 and the abundances (Y+1)/Y over
previous rows. Each proper prefix is strictly below one. Since
a step at least doubles the input minus one, the sum of 1/(Y+1)
on one remaining odd path is at most 2/(X−1)≤4/(X+1) for X≥3.
The binary singleton is harmless, and 6/(X+1) also works for X=2.
By taking the reciprocal product on the remaining rows,

    1/V ≤ 1−U/V ≤ 6k/(X+1),         w=log(X+1)≤log V+log(6k).

For the current path let P be its top and s the sum of its step
sizes, excluding the bottom's own cost. Its abundance is

    2^s (X+1)/P.

Let C be the product of odd payments from X to full powers
strictly smaller than X. Every such recipient is in the prefix
since its path bottom is at most its own value. For each recipient
the odd valuation left in V is exactly the part of its full power
still unpaid by the prefix. This follows by taking valuations of
the prefix product using ∏(X_p+1)=2n. Therefore C divides V as
well as X+1, giving for the next reduced denominator V'

    V' divides V P/C.

Write F=log V+log(6k). Since P≤2^s X this yields

    F' ≤ F + s + w − log C.                                        (3)

Here w−log C for an odd row is precisely its own binary cost plus
the log of the payments to larger full powers. Payments to smaller
powers have disappeared, even when their recipients are split.

## Multiplying the costs

Fix λ'>λ. The height bound of EightSteps gives
log P≤λ' w+O(1). Since P−1≥2^s(X−1), this gives
s≤(λ'−1)w+O(1). For each uncounted odd bottom, all its odd payments
are whole and hence go to smaller full powers, so w−log C=t_p≤8.
Thus (3) multiplies F by at most λ' up to an additive constant.
For each counted bottom the corresponding factor is 1+λ'. The
binary singleton costs at most a factor two. Adding a sufficiently
large fixed constant to F absorbs the additive constants. There
are at most R+8 uncounted odd bottoms. The maximum row log height
is bounded by λ' times the maximum F plus O(1). Consequently

    H ≪ log(6k) [λ'(1+λ')]^R.

This implies R tends to infinity with H. Taking logarithms and
then λ' decreasing to λ proves (1).

## Short paths above nearly pure powers of two

For a bottom X=2^t d−1 with d odd and log d≤w^α, we claim that
for every 2α<ν<1,

    s ≪_{α,ν} w^ν.                                                 (4)

It suffices to handle large w, so t≥2. The path has a bounded
number of nonunit steps by EightSteps. If there are no 60 successive
ones, s is bounded. Otherwise the portion after the last maximal
run of at least 60 ones has bounded cost. Write z for its input.
The same [height proof](EightSteps.md#a-uniform-height-estimate-on-each-path)
gives log z≤log X+2^65, so the cost r before that run is bounded
since z−1≥2^r(X−1).

Write z=2^r X−b with 0≤b<2^r by composition. Then

    z−1 = 2 [2^(r+t−1) d − (2^r+b+1)/2].

For r=0 the subtracted integer is 1. For r>0 the step into z
is nonunit by maximality, so r≥2 and b≡1 modulo 4. Thus the
subtracted integer is odd and bounded in both cases. Apply
[the dense divisibility lemma for runs](DenseDivisibility.md#application-to-chains-of-odd-prime-powers)
with ε small enough that (2+ε)α<ν. The run length is O(w^ν),
proving (4). In particular when d is bounded we obtain the
stronger s ≪ (log(2w))^A with a constant depending on the bound
for d.

In (3) the M selected rows can now use a factor 2+η for any
fixed η>0 up to an additive constant. Taking limits as before
proves (2).

## A separate check for Mersenne primes

Here there is also a route to s=t^o(1) as an upper bound using just
the Artin density input for paths avoiding bases ≤61 and starting
at a Mersenne prime X=2^t−1 with prime t>61. A maximal run of ≥60
ones must be initial. Indeed, otherwise descend from its input by
inverse steps starting with a nonunit. The [prefix calculation](check_mersenne_runs.py)
checks all 82,415 nonempty surviving prefixes. At primes p≤61 with
2 primitive the run input is 1 modulo p. An earlier value Y=2^t−1
requires Y+1≡2^t modulo p with t coprime to p−1 and congruences
consistent on pairwise common divisors of p−1. No prefix passes.
The [reverse check](replay_mersenne_runs.cpp) tracks direct residues
and only asks for compatible classes modulo 60. The two
[depth](mersenne_runs.log) [counts](replay_mersenne_runs.log) agree,
with no possibilities at depth 143.

An initial run of length h forces p−1 to divide t−1 for all
primitive-root primes up to h−O(log h) except at most two, by
[AllRuns](AllRuns.md#uniform-modulus-by-excluding-two-squares).
Thus h/log h ≪ τ(t−1) for large h. The elementary divisor bound
τ(m)=m^o(1) gives h≤t^o(1). The remaining cost is bounded by the
finite nonunit bound and short runs.

## Checks

[Exact tests](check_path_prices.py) verify 5,095 prefixes across
1,275 covers of the known examples, including 2,035 nontrivial
cancellations. They also test 31,414 splitting congruences for the
analytic lemma. [Output](path_prices.log). [Local Lean checks](DenseDivisibility.lean)
and [axiom report](DenseDivisibility.log). These do not certify
the external theorems, asymptotics or the entire written argument.
