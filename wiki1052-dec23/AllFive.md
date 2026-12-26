# The part coprime to ten for every binary exponent

Let a=wm≥1, where w is a power of two and m is odd. Write B=2^w,
Y=2^a+1 and choose any X_q=q^e with e≥v_q(Y) for each prime q>5
dividing Y. With binary logarithms put

    H_q = (X_q+1) stripped of 2 and 5,
    H = ∏ H_q,       V = ∏ (X_q/q^v_q(Y)),
    W = log w + ∑_{p^j|m, p prime, j≥1} log(p^j).

**Elementary bound.** For every a,

    log(VH) ≥ W − 7 Ω(m) − 2.                                      (1)

Here Ω counts prime divisors with multiplicity. For the minimum choice
of exponents V=1. In particular the part of σ*(2^a+1) coprime to 10
is at least a^(1−o(1)) as a grows through all positive integers.

**Arbitrary increased exponents.** Using the p-adic Subspace Theorem,
for each ε in (0,1) we have uniformly in the choices of X_q,

    log H ≥ (1−ε)W − O_ε(1+Ω(m)).                                 (2)

Thus H≥2^((1−o(1))W). Indeed W≥log a and the prime powers in the
sum are distinct, so Ω(m)=o(W) by the factorial bound. No effective
threshold for (2) is asserted.

**Application to #1052.** For a unitary perfect n let a=v₂(n) and
use the actual powers in n. The identity ∏(X_p+1)=2n, now including
all rows, gives

    H | [n/(2^a Y)]₁₀,

where brackets strip powers of 2 and 5. This follows by cancelling
the binary row and taking odd parts. It permits unrestricted splitting.
In particular the quotient outside 2 and 5 has logarithm at least
(1−o(1))W. This does not give a contradiction without further control
of that quotient.

## Order groups for w≥4

For w=1,2 use [FiveTransfer](FiveTransfer.md) for (1), absorbing log w
in the constant. Assume w≥4. Then B≡1 modulo 5 and v₅(B−1)=1.
For each d=p^j|m write g=d/p and

    F_j = (B^d+1)/(B^g+1),     P_j = F_j / δ,
    δ = p if p divides B+1, and 1 otherwise.

By order and lifting, P_j consists exactly of the prime powers with
order 2d at base B in B^d+1. The only possible earlier prime in F_j
is p since the alternating quotient reduces to p at −1. Its earlier
order divides both p−1 and 2d, hence is 2. In that case lifting puts
one copy in F_j. Also F_j>p since B≥16 and p≥3. Every q|P_j has
order 2wd at base 2 because w is a power of two. In particular
q≥2wd+1, v₂(X_q+1)=1, and distinct indices have disjoint support.
The same order statement at d=1 applies to the primes of B+1.

We will obtain a contribution ≥d/20 for each prime power, subject to
a total loss handled below for p|B+1, p≡−1 modulo 5. In intermediate
steps we sometimes require a contribution of order wd. Contributions
from different groups use distinct primes.

## Increasing exponents

If e>v_q(Y), the corresponding factor of V is ≥q. If q|m and
q|P_j, lifting gives e≥2. For e≥3 the elementary bound
H_q≥q/24 from FiveTransfer applies. For e=2 it also suffices unless
q≡±2 modulo 5. In that last case, when there is no extra factor
of V, q|m and e exceeds the exponent in P_j, use the replacement
from FiveTransfer at D=dq. Its proof is simpler here. The factor
Φ_(2D)(B) is 1 modulo 5 by the Möbius product since B≡1 modulo 5.
It contains q exactly once, with all other factors of order 2D.
One of these factors is a nonresidue modulo 5 to odd valuation.
If it divides m, repeat with the index multiplied by that prime.
Otherwise its full power either gives an extra factor of V or is
still a nonresidue, so its successor has no factor 5. In either
case the contribution is at least wD. The path terminates among
divisors of m. Each new index has at least two distinct prime
factors. Removing the largest one once recovers its predecessor,
so paths from different prime powers are disjoint.

Thus a group with any increased valuation relative to P_j already
gives ≥wd/12. If P_j is a nonresidue modulo 5, even an unchanged
group gives ≥wd, by choosing a nonresidue prime to odd valuation.

## Including the power of two w

Since B+1≡2 modulo 5, choose a prime r≡±2 modulo 5 to odd valuation
in B+1. If r∤m, then either V gains r or H_r≥r/2≥w. If r|m,
use the group d=r. In this group F₁≡1 modulo 5 and δ=r, so P₁
is a nonresidue. In the unchanged case this pays wr. In the increased
case the preceding paragraph pays at least wr/12, enough for w
and the assigned cost r/20 together. No other group has used the
prime r at index 1. In particular this argument never needs a
second copy of a contribution from d=r.

## Unchanged groups

Suppose all X_q in the group are exactly the powers in P_j. Set
h=min v₅(X_q+1) over that group. For h=0 a minimiser has H_q≥wd.
For p=5 this always holds by order. Otherwise h>0 implies
P_j≡±1 modulo 5^h. For p≠5, lifting gives

    v₅(F_j−1)=1+v₅(p−1),

by writing F_j−1=B^g(B^(g(p−1))−1)/(B^g+1). For δ=1 the sign
must be positive. For δ=p and p≡1 modulo 5, the sign is also
positive and v₅(F_j−p)=v₅(p−1). Both imply d≡1 modulo 5^(h−1).
For a minimiser, 5^h H_q=1+kd for some positive integer k. Hence
5^(h−1)|k+1 and H_q≥d/10. The case δ=p with p≡±2 modulo 5
was already covered by the nonresidue argument.

## The exceptional sign at a divisor of B+1

Fix p|B+1, p≡−1 modulo 5, J=v_p(m)>0. Write

    h_j=v₅(F_j+p),      1≤j≤J.

For every unchanged group with h>0 the sign must be negative and
h≤h_j. Thus its log contribution is at least log d−h_j log 5.
The same lower bound holds for increased groups since w≥4 and
wd/12≥d/5. If v₅(p+1)>1 all h_j=1 by v₅(F_j−1)=1.

Otherwise set x_j=B^(p^(j−1)). For i<j we have

    v₅(F_j−F_i) = v₅(x_j−x_i) = 1+v₅(p^(j−i)−1)
                 ≤ 2+v₅(j−i).

For the first equality clear the unit denominators. After removing
x_j−x_i the remaining coefficient is

    (x_i+1) (x_j^p−x_i^p)/(x_j−x_i) − (x_i^p+1),

which is 2p−2 modulo 5, a unit. The other steps are lifting, using
v₅(p+1)=1 for even differences. Choose j₀ maximising h_j. Each
other h_i is at most 2+v₅(|i−j₀|), also valid in the all-ones case.
Summing the factorial valuations on both sides gives

    ∑_{i≠j₀} h_i ≤ 9(J−1)/4.

For the omitted group use the prime p from B+1 itself, distinct
from r above. Its exponent e in the chosen X_p satisfies e≥J+1.
Since p≡−1 modulo 5, the 5-part of p^e+1 is at most (p+1)e,
so H_p≥p^(e−1)/(4e)≥p^J/(4(J+1)). This pays for p^j₀.
The total logarithmic loss over these J groups is at most

    (9/4)(J−1) log 5 + 2 + J ≤ 7J.

The other groups lose at most log 20 per index. This proves (1).

## Removing V

For each ε>0 all but finitely many positive integers q satisfy

    5^v₅(q²+1) ≤ q^(1+ε).

Indeed choose a square root i of −1 in the 5-adics. When 5|q²+1,
one of q±i is a unit and the other has valuation v₅(q²+1).
Apply [Schlickewei's theorem as stated by Bilu, Theorem 2.3](https://arxiv.org/pdf/0907.2098#page=4)
to (q,1) with forms X,Y at infinity and X±iY,Y at 5, separately
for each sign. A violation gives product <q^(−ε). Each of the
finitely many resulting proper rational subspaces contains at most
one such point. Consequently for e=2 we have H_q ≫_ε q^(1−ε)
since q is odd and v₂(q²+1)=1.

Now rerun both the w≥4 proof and FiveTransfer for w=1,2. Whenever
any exponent exceeds that in its exact-order group, e≥2. Use the
square estimate for e=2 and H_q≥q/24 for e≥3, without any charge
to V or replacement path. In the base group r∤m an increased
exponent is handled the same way. In the combined group d=r
use q≥2wr+1 to cover (wr)^(1−ε) up to a constant. For an exceptional
p≡−1 the increased groups contribute at least
(1−ε)log d−O_ε(1), and the unchanged groups retain the preceding
loss bounds. All other allocations are unchanged, proving (2).

## Verification

[Finite controls](check_all_five.py) check the valuation formulas,
a genuine overlap, and small direct comparisons. [Results](all_five.log).
[Lean](AllFive.lean) checks only the difference identity, its unit
coefficient and the final real inequality. [Axiom output](AllFive.log).
The general proof is written mathematics. Priority has not been checked.
