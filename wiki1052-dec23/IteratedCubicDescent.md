# Iterated cubic descent gives an unconditional additive gap

All logs are binary. Let n be unitary perfect, a=ν₂(n) tending to
infinity, Y=2^a+1, R=log rad Y, L the log sum of prime divisors
of Y occurring once in n. Let T be the sum of ν₂(p+1) over simple
odd primes in n congruent to 3 modulo 4 and not dividing Y.
Put λ=log(3/2), k=ceil(√(2 log a / λ)), and

    g(a) = a (2/3)^k / k.

Then unconditionally, with an absolute implicit constant,

    log n ≥ max(5a, 13a/3 + 2R − 4L/3) − (2+1/k)T + Ω(g(a)).             (1)

Here +Ω means a positive constant times g(a) for all sufficiently
large a. Thus g(a)=a^(1−o(1)), larger than every fixed power
a^(1−ε) eventually. There is no effective numerical threshold
claimed here. The proof uses no abc or geometric hypothesis.

In particular log n≥5a+Ω(g(a)) for exactly four simple odd primes,
and for exactly five if the fifth prime divides Y or is 1 modulo
four. More generally the same holds if T=O(1). Indeed the
classifications [GlobalObstruction](GlobalObstruction.md) and
[FiveSimple](FiveSimple.md) make T bounded in the stated cases. When the fifth divides Y
this removes the cofactor alternative in [CubicDescent](CubicDescent.md).
The radical version of (1) retains the actual R. Replacing R
by a+o(a) using qualitative abc does not preserve the additive gain.

## Counting the unproductive output

Use [PolynomialSeedMass](PolynomialSeedMass.md) notation. B consists
of the odd nonseed bases congruent to 3 modulo 4. U consists of all
other odd bases, including all primes dividing Y, called seeds.
Write m for the total number of odd bases, e_p=ν_p(n),
H_p=e_p log p, v_p=ν₂(p^e_p+1), and use H_U,H_B for sums.
Set

    C = Σ_B max(0,H_p−b_p v_p),    b_p=1 if e_p=1, else 3.
    E = Σ_(nonseed U) H_p,
    F = Σ_(seeds e_p≥4) (e_p−2−1_(e_p odd)e_p/3) log p.

Let G be the total log of payments into U from B and odd-exponent
U rows, excluding the binary row. Every payment counts its full
multiplicity. Let J be the height of odd-exponent U rows. We have

    H_B = 3a−2T+C+O(m+1),    J = a+G+O(m+1).

The first assertion follows from v_p≤2 in U and bounded negative
parts in B. For the second, the indicated sources pay all of B
and G to U. Binary payments consume a+1−O(m) bits and all log
corrections log(1+p^(−e_p)) together are less than one.
Define

    D₁=C+H_U−log Y,          D₂=C+E+F+G.

Both are nonnegative and G≤H_U−log Y. Counting the first two
seed copies with the simple correction as in PolynomialSeedMass gives

    log n ≥ 5a−2T+D₁−O(m+1),
    log n ≥ 13a/3+2R−4L/3−2T+D₂/3−O(m+1).                        (2)

It suffices to treat log n≤8a.

## Iterating a loss of scale

Let W=1+C+G+m. For cubic B rows write p+1=2^v d, b=log d,
so v=v_p. The sum of 1+b on these rows is O(W), because
b≤log p−v+1. All noncubic B rows together have height O(W+T).
Indeed simple rows cost at most T+C, even exponents cost at
most C+3m, and odd exponents at least five have
H_p−3v_p≥2H_p/5−3. Let M(X) be the total height of cubic B
rows with v≤X. In particular

    M(2a) ≥ 3a−O(W+T).

For every 0<δ≤1,

    M(δX) ≥ (2/3)M(X) − O(W/δ+T).                                 (3)

To prove this, each included row sends the odd factor p²−p+1,
worth 2 log p+O(1). The aggregate going to U is at most G.
Noncubic B targets absorb O(W+T). For a cubic B target r put
r+1=2^u D, B'=log D. The elementary [local divisibility
estimate](CubicDescent.md#a-local-divisibility-estimate) gives

    u ≤ A(1+b+(1+v/u)B')

for an absolute A. If u>δX, then either 1+b≥u/(2A)>δX/(2A),
or B'≥δu/(4A). In the first case the entire source height
3 log p≤3(X+b) is O((1+b)/δ). In the second the entire target
height is O(B'/δ). Charge each qualifying source or target only
once. This costs O(W/δ) even when multiple sources share the
same target. The remaining payments must fit inside M(δX),
which proves (3).

Start at X₀=2a and take X_(i+1)=δ_i X_i for 0≤i<k with

    δ_i = (2/3)^(k−i).

Then X_k=2a (2/3)^(k(k+1)/2)<1 for all sufficiently large a.
In the iterated inequality every W error gets multiplier
(2/3)^(k−1−i)/δ_i=3/2, and the T errors sum geometrically.
Since M(X_k)=0,

    a (2/3)^k ≪ k W + T.                                          (4)

## Removing the row-count error

We need m=o(D_j+g(a)) for each j. The trivial factorial bound
alone is insufficient here. Put l=log a. Uniformly for t≥l,
the B capacity with each prime copy capped at t bits satisfies

    Σ_B e_p min(log p,t) ≪ (t/l)(C+a^0.9).                         (5)

For even exponents use H_p≤C_p+3 where C_p is the individual
summand of C. For p≥a^(1/4) and large a the 3 is absorbed by C_p,
and the other bases contribute O(a^(1/4)) in errors.
For odd exponents with d=(p+1)/2^v_p≥a^(1/2), C_p≥e_p(l/2−1).
For the rest there are O(a^(3/4)) bases by counting (v_p,d)
up to v_p≤a^(1/4) and using Σ v_p=a+1 above it. For each such
base H_p≤C_p+3v_p, and capping reduces the last term to O(t)
since v_p≤log p+1. This proves (5). In particular
|B|≪(C+a^0.9)/l by taking t=l and ignoring p<a^(1/4).

For D₁, cap each copy at l bits. Every U row with p≥a^(1/4)
sends at least l/4−2 capped bits to odd primes, since its odd
output has at least that log and the sum of capped logs dominates
the capped sum. The U targets can absorb at most H_U−log Y from
odd sources, and the B targets satisfy (5). Hence
m≪(D₁+a^0.9)/l.

For D₂ let P(t) be the log sum of seeds with log p≤t. We claim

    P(t) ≪ (t/l)(C+a^0.9)+E+F+G+m,     t≥l.                       (6)

For clarity, cap each copy at 2t. A square seed of log size x
sends at least min(2x,2t)−1 capped bits and absorbs at most
min(x,2t) from odd rows. Subtracting these capacities pays for
all square seeds of size x≤t up to O(m). Nonseed U targets cost
at most E. Higher seeds of exponent at least four cost O(F)
including their own contribution to P(t). Cubic seeds absorb at
most 2 min(x,2t) from odd rows. This and their own contribution
are bounded by three times min(x,2t), which their odd output
covers up to a constant factor and O(1) per row. The same holds
for simple seeds of size x≤t, which cannot absorb any odd input.
All these cubic and simple outputs cost at most G in U and the
bound (5) with cap 2t in B. This proves (6).

Count seeds up to log size l using P(l) and discarding the
O(a^(1/4)) bases below a^(1/4). Count the next bands
2^i l<log p≤2^(i+1)l by P(2^(i+1)l)/(2^i l), for
0≤i<ceil(3√l). The tail has at most (a+1)/(l 2^(3√l))
seeds, which is o(g(a)). Nonseed U rows above a^(1/4) number
at most 4E/l. Together with the B count this gives

    m ≪ (D₂+a^0.9)/√l + m/l + o(g(a)).

Absorb m/l. Since a^0.9=o(g(a)), both desired estimates follow.

Finally W≤1+D_j+m for either j. Equation (4) now gives
D_j+T/k≫g(a). The O(m+1) errors in (2) are o(D_j+T/k) and adding
T/k to each left side of (2) proves (1).

This is a sublinear additive bound. It still permits unbounded a,
and a large T can consume the gain.

[Finite controls](check_iterated_cubic.py) check terminal scales,
the geometric error multipliers, samples of the local divisibility
inequality, and exact supply balances on the five known examples
([output](iterated_cubic.log)). These are checks on ingredients.
The proof of the asymptotic statement is written, not formalised.
