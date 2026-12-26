# A higher power from the same forest

Let n be unitary perfect, a=v₂(n), X_p=p^v_p(n), t_p=v₂(X_p+1).
Use binary logarithms. For each odd prime q dividing n choose one
nontrivial incoming q-part M_q of a single X_p+1, allowing p=2.
Put G=∏ X_q/M_q over odd q. Alternatively follow whole payments
from 2 and stop before any recipient with multiple suppliers.
Write D for the product paid to those stops from 2 or reached rows.

**Result.** With the [external inputs](ArtinForest.md#inputs-and-provenance)
and for all sufficiently large a,

    log G + ∑_{odd p, t_p≥5} t_p ≥ a^0.36937,
    log D + ∑_{reached p, t_p≥5} t_p ≥ a^0.36937.                 (1)

The first result uses rational abc and base-2 Artin density. The
second uses just the density input. These are written implications.
The external proofs have not been independently rebuilt here.

This improves both occurrences of 0.32303 in [ForestMoment](ForestMoment.md).
It also improves the exponent in the [prime-pair chain alternative](SixSteps.md#a-necessary-chain-of-prime-pairs-for-arbitrary-a).
There is still no upper bound for the left sides that would imply
finiteness.

## Persistence of one child

Use the [setup](ForestMoment.md#setup-and-dependencies) there, with
c=0.53949, s=1.927, K=2^64. In particular the weight outside the
maximal regular runs is at most 3Z, there are at most 2Z runs and
their lengths h_i sum to at least a−3Z. We may assume Z<a/6.
At threshold T≥T₀=(log a)² retain runs of length at least T in
the ancestry forest. The piece below each retained run ends just
before the first retained runs below it. Let b be the weight of the
piece. A leaf of height h has b≥ch. Denote by S(T) the number of
pieces with exactly one child and b<cT. We use [estimate (5)](ForestMoment.md#why-cheap-split-pieces-are-sparse)

    KT S(T) ≤ 2(3Z+∑ min(h_i,KT)).                               (2)

In the whole case S is identically zero.

Suppose a run of height h has one child of height k. Put
m=min(sT,h,k). At every threshold u between T and m, the two runs
remain and the piece between them is unchanged. Raising a threshold
can only remove runs, and the sole boundary child remains in place.
Consequently

    cm ≤ b + cT 1_{b<cT} + c ∫_T^m 1_{b<cu} du.                  (3)

Indeed the integral counts the length above max(T,b/c) up to m,
when positive. Summed over the unary pieces at T the errors are at most

    cT S(T) + c ∫_T^{sT} S(u) du.

At fixed u each surviving piece still has its own distinct parent
run. No restriction on the number of children below that piece's
child is needed.

## A telescoping inequality

Write r=sT. For h≥T let

    P(h) = r + (r−h)₊,
    f_T(h) = min(r,h−r) − (r−h)₊ = min(2r,h)+min(r,h)−2r.

Put f_T(h)=0 for h<T. Some charges are negative. The following
three inequalities allow the P terms to cancel along every edge.

* At a leaf, f_T(h)+P(h)≤h.
* With one child k, f_T(h)+P(h)≤min(r,h,k)+P(k).
* With two or more children, f_T(h)+P(h)≤2r≤∑ P(k).

In fact the left side is min(2r,h) throughout. In the middle line
use P(k)≥r and P(k)+k≥2r. Multiply by c and use (3), the leaf
bound and nonnegativity of the other pieces. After summation the
root P terms can be discarded. The pieces are disjoint, giving

    c∑ f_T(h_i) ≤ 3Z + ∑_{h_i<T} h_i + cT S(T) + c ∫_T^{sT} S(u) du.   (4)

## Integrating

Fix 0<β<1. Use weight T^(β−2) and multiply all integrals by
β(1−β). A run of height h contributes C h^β on the left before
multiplication by c, if we extend down to zero, where

    C = (2s)^(1−β) + s^(1−β) − 2s(1−β) − 2β.

Indeed for d≥1 the integral of min(dT,h) up to h with this
normalisation is (d^(1−β)−β)h^β, by splitting at h/d.
The extension costs O_s(T₀^β) per run since |f_T(h)|≤2sT.
The short runs on the right contribute at most β∑ h_i^β.

By changing order of integration, the second error in (4) costs
at most (∫_1^s v^(−β) dv)≤s−1 times the integral of the first.
For a given u, integrate T^(β−2) from u/s to u, using v=u/T.
Now use (2) as in [ForestMoment](ForestMoment.md#integration).
This gives

    (cC − β − 2cs K^(−β)) ∑ h_i^β ≪ Z T₀^β.                      (5)

The bracket exceeds 0.000001 at β=0.36937. By continuity it is
positive for a fixed slightly larger β too. Using that larger β
and ∑ h_i^β≥(a/2)^β gives Z≫a^β/(log a)^(2β). The strict surplus
absorbs the logarithm and the fixed constants from the [path bounds](TwoSteps.md#consequences-for-two-forests),
proving (1).

## Checks

[Lean](RunThreshold.lean) checks the three local inequalities,
nonnegativity of P and the identity for f. [Axiom report](RunThreshold.log).
The [arithmetic check](check_run_threshold.py) uses rational lower
bounds on the two powers from positive log and exp series and checks
776,664 forest and threshold cases. [Output](run_threshold_checks.log).
The earlier [density constant check](check_forest_moment.py) gives
c<θ. These checks cover parts of the proof. Neither the global
argument nor the earlier number-theoretic inputs are certified by
these local tests.

## Local form for any group of odd primes

Let H be any set of odd primes dividing n. For each q in H pool
all incoming q-parts from outside H, including from 2, into I_q.
Keep each internal payment separate. Select the largest part at each
q, treating the pool as one part, and put G_H=∏_{q in H} X_q/M_q.
Let D_H be the product of odd payments leaving H. Write β₀=0.36937.
Then uniformly in H,

    ∑_{q in H} (log I_q)^β₀ ≪ 1 + log(D_H G_H) + ∑_{q in H, t_q≥5} t_q.    (6)

For the proof take each selected external pool I_q>1 as a separate
root input. Its selected descendants form a tree and these trees
are disjoint by uniqueness of the chosen parent. Cycles elsewhere
are irrelevant. In a tree use A=log I_q in place of a and E₀=1.
The cancellation formula becomes

    2^(V+∑ log E_v) = I_q ∏ J_v ∏(1+1/X_v).

The last product lies between 1 and 2. Thus V≥A−Z and if Z≤A
then V≤2A+1 and log X_v≤A+Z≤2A along every path. These bounds
suffice for the run modulus with cutoff ⌈5 log(4A)⌉ and all
subsequent estimates. The proof of (5) uses only these size
bounds, the tree identities and the same prime-power conditions.
It gives A^β₀≪Z for large A. For bounded A every nonempty tree
has a leaf with E_v≥2, so the estimate is uniform.

Across trees the total of Z is at most

    log D_H + 2 log G_H + ∑_{q in H}(t_q−1).

Indeed every unused internal payment is counted in G_H and each
J_v is counted there as well. Unselected external pools cost at
most log G_H in total even after taking powers β₀ of their logs,
since every nontrivial pool is at least 3. To bound the last sum,
use [the elementary path count](TwoSteps.md#two-elementary-accounting-inequalities)
on H, taking as exceptional the rows paying outside H or paying
any recipient with multiple parts after pooling. There are at most
log D_H+2 log G_H such rows, by counting k−1 unselected parts
at a recipient with k≥2. Every other row pays only whole children
in H. This proves (6).

### Odd-index application without a return bound

Use the high rows H and D,I,R from the [earlier odd-index note](../erdos1052-research/research/erdos1052/erdos1052-odd-index-binary-weight.md).
There every t_q=1 and ∏ I_q=S_H I with log S_H≥2a/3−O(log a).
At recipients with a pool one can select that pool. At the others
one can select any internal part. The leftovers then all go to
repeated bases, so the minimising G_H≤R. Subadditivity gives

    log(DR) ≫ (a+log I)^0.36937

for sufficiently large a, with no restriction on the size of I.
For this last estimate alone one can dispense with abc. Cut every
internal payment to a repeated base, exactly as in the earlier
note. The resulting tree roots have product S_H I R, all J_v=1,
and the sum of Z is log(DR). Apply the whole-tree estimate above
to those roots. Once again large exits or internal payments to
repeated bases can meet this lower bound.
