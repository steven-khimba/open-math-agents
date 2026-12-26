# A strict global supplier entropy bound

Use the notation and rational abc input of
[GlobalSupplierEntropy](GlobalSupplierEntropy.md), together with
the truncated Vojta transfer in [EffectiveInputs](EffectiveInputs.md#a-transfer-above-one-third)
as localised in [GlobalFive](GlobalFive.md#high-multiplicities-replace-the-size-assumption-on-s).
The geometric input has not been independently verified here.
All logarithms are binary unless indicated.

**Conditional theorem.** For a unitary perfect number take S to
contain 2 and all odd primes with multiple suppliers, allowing
additional primes of the number. Write H_s=e_s log s, d_s=log s,
J_s=H_s+[s=2], B=Σ_S H_s and D=Σ_S d_s. Count each individual
payment w=ν_q(X_v+1)d_q to q in S. Then for every ε>0,

    E = Σ w log(J_q/w) ≥ (κ−ε) B − C_ε D,
    κ = −(3/7) log(3/7) − (4/7) log(4/7) + 8/7
      = 2.12808527889… .

This excludes four equal suppliers at every column when D/B tends
to zero. It gives no general upper bound on E or D/B.

## A self payment controls every other exit

Use the partition into trees from GlobalSupplierEntropy. Each
nonroot has a unique parent supplying its full power. A tree of
root power P=s^e and height H=log P has total exit weight T_s
between H and H+1. Its exits include the payments to s itself.

Suppose an exit pays Q=s^j to s, with log Q/H tending to x>1/3
as H tends to infinity. We claim, **unconditionally**, that x≤1/2
and any other exit in the tree of limiting share y satisfies

    4x+y ≤ 2.                                                       (1)

List the nonroot powers on the sending path bottom upwards as
X_1,…,X_d. There is at least one since s does not divide P+1.
Write

    X_1+1=a_1 Q,    X_i+1=a_i X_{i−1}  (2≤i≤d),    P+1=C_0 X_d.

The internal multipliers a_i for i≥2 are even since nonroots are
odd. We allow a_1=1 when Q is binary, and C_0=1 as well. In
particular Q≤P+2, hence j≤e for large P even at s=2. Put

    A_0=1,   A_i=∏_{k≤i} a_k,   R_i=Σ_{k=1}^i 1/A_k,   L=C_0 A_d.

The calculation of [EntropyGap §5](EntropyGap.md#5-the-return-path-cannot-dispose-of-its-other-half)
with full internal inputs gives

    P+1=L(Q−R_d),    0<R_d<2,    b=L−P/Q=(1+L R_d)/Q.

Thus L is asymptotic to P/Q and b is a positive integer of size
O(P/Q²). This proves x≤1/2. Define K=max(1,P/Q²). Since P and Q
are powers of the same prime, θ=bQ²/P has denominator at most K.
Moreover

    0<θ−R_d=(1+b R_d)/(P/Q)=O(1/Q).

For 0≤i<d, rational separation and the geometric tail give

    1/(K A_i) ≤ θ−R_i ≤ 2/A_{i+1}+O(1/Q).

The upper bound at i=d omits the tail. Hence either a_{i+1}≤4K
or A_i ≫ Q/K, in which case a_{i+1}≤L/A_i ≪ LK/Q. Also C_0 ≪ LK/Q
by the final bound. Since log K/H tends to 1−2x and log L/H
tends to 1−x, every multiplier has log at most (2−4x+o(1))H,
uniformly. Every other exit divides one such multiplier or belongs
to a subtree supplied by a factor of one. By cancellation that
subtree has exit weight at most the log of its input plus one.
This proves (1), including the exact binary payment case.

## Uniform control of two leading payments

For a payment to q put z=max(0,w−M d_q). For each fixed λ>0 we
can choose M and C_λ such that with A_s=(1+λ)H_s+C_λ d_s, the
decreasing z list of each tree, padded with zeros, satisfies

    2 Z_i ≤ A_s+Z_{i−1},       4z_1+z_2 ≤ 2 A_s,                  (2)

where Z_i is its prefix sum and Z_0=0. The first bound is the
selected-subset abc estimate of GlobalSupplierEntropy, since each
positive z removes at least one copy of the receiving prime.
Enlarge C_λ to ensure A_s≥T_s.

For the second bound take the two largest original w among exits
of multiplicity greater than M, padding with zero. They dominate
the first two z coordinatewise. If the bound with (1+λ)H_s in
place of A_s failed for arbitrarily large simultaneous lower
bounds on M and e_s, take a sequence with both tending to infinity
and limiting shares x≥y. The prefix estimate applied to the
leading payment gives x≤1/2 since d_q/H_s tends to zero for each
selected recipient. A violation requires x>1/3 and y>0. Pass to
a subsequence with the leading target either always s or always
different. In the first case (1) applies. In the second the
one-path transfer of EffectiveInputs gives 2x+y≤1, which implies
4x+y≤2. Here the localisation in GlobalFive uses only the root
and the selected recipients, all with log prime o(H_s), full
internal inputs and at most H_s+2 rows. This contradicts the
fixed slack λ in either case. Bounded source exponents are
absorbed by C_λ since the entire list weighs at most H_s+1.

## Three explicit prefix comparisons

Normalise z by A_s and write x=z_1/A_s. Let G(t) denote the list
(t/2,t/4,…). In each range below a unit-mass comparison list
dominates every prefix by (2).

| Range | Comparison list |
|---|---|
| 0≤x≤3/7 | 3/7, G(4/7) |
| 3/7≤x≤7/15 | x, 2−4x, G(3x−1) |
| 7/15≤x≤1/2 | x, 2/15, 2/15, G(1−x−4/15) |

Indeed in the last range both second and third entries are at
most 2/15. After the displayed initial entries the increasing
prefix update u↦(1+u)/2 gives every remaining comparison.
The middle comparison need not be decreasing. Sorting can only
increase its prefixes, so the convex-function inequality still
applies.

The entropy of G(t) is −t log t + 2t. In each range entropy is
concave in x, so only endpoints matter. The first list and the
left endpoint of the second give κ. At the right endpoint of
the second and both endpoints of the third the entropy exceeds
2.22, directly by substitution. For an exact comparison one can
exponentiate 1500 times the difference from 111/50, clearing all
rational exponents.

## Passing to incoming entropy

For integer r≥1 use f(u)=max(0,u(r+log u)), f(0)=0, and
h(u)=ru−f(u). Each comparison list has sum of h at least
κ−δ_r with δ_r tending uniformly to zero. Indeed h is concave,
so the same finite endpoint test applies, and the truncated
sums at each endpoint increase to its entropy. Convex prefix
comparison for f then yields

    Σ A_s h(z/A_s) ≥ (κ−δ_r) A_s − r(A_s−Σ z)

in each tree. As in [GlobalSupplierEntropy](GlobalSupplierEntropy.md#entropy-without-differentiating-a-nonuniform-estimate),
h has Lipschitz constant at most r+2. Replacing z by w, changing
the denominator from A_s to T_s and comparing the incoming and
outgoing entropies therefore gives

    E ≥ (κ−δ_r)B − O((r+2)(λB+C_λ D+Σ(w−z))) − O(log(B+1)).

For K'>1 at most K' payments per column satisfy w≥J_q/K'.
Each loses at most M d_q. All smaller payments together weigh
at most E/log K'. Thus Σ(w−z)≤M K' D+E/log K'. Choose r large,
then λ small, then K' large and absorb the logarithmic error
into εB and a constant times D. This proves the theorem.
