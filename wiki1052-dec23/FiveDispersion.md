# A uniform bound outside 2 and 5 for every odd binary exponent

Use binary logs. Let a be odd, Y=2^a+1 and choose for each prime q|Y any full power X_q=q^e with e≥v_q(Y). Let H_q be X_q+1 stripped of all factors of 2 and 5. Put

    V = ∏ X_q / Y,    L = log V + ∑ log H_q,
    W = ∑_{p^j | a, p prime, j≥1} log(p^j).

**Theorem.** For every odd a,

    W ≤ 2L + 18 Ω(a).                                                (1)

Consequently L≥(1/2−o(1))W uniformly, since Ω(a) distinct integers ≥2 have product at least (Ω(a)+1)!. In particular V∏H_q ≥ a^(1/2−o(1)). When a=p^k for a fixed odd prime this gives L≥(log p) k²/4−O_p(k). For prime a≥5 a single seed q has either X_q/q^v_q(Y)≥2a+1 or H_q≥a/24.

This trades some strength and flexibility in [SeedDispersion](SeedDispersion.md) for removal of its exceptional set in the case of 2 and 5. It is elementary. In the branch where only 5 is split, V=1 and every H_q is a product of unsplit nonseed full powers, distinct across seeds. In fact (1) only needs one chosen seed for each index p^j other than 3. The lower bound is not a bound on a.

## Exact order groups

For d=p^j|a, d≠3, let b=d/p and

    F=(2^d+1)/(2^b+1),    P=F if p≠3,    P=F/3 if p=3.

P>1 consists precisely of the full factors of 2^d+1 with ord_q(2)=2d. Indeed an earlier prime would divide 2^b+1 and hence the alternating quotient evaluated at −1 forces q=p. Modulo p the denominator is 3 by Fermat, and for p=3 lifting gives exactly one copy in F. Each q|P is 1 modulo 2d. These groups are disjoint. Also t=v₂(X_q+1)≤2, since q≡7 modulo 8 would make 2 have odd order.

If any member of a group has e>v_q(Y), charge its log extra factor to pay log d. Otherwise, if any q|P divides a, lifting gives e=v_q(P)+v_q(a)≥2. Choose one such q. If e≥3 then

    5^v₅(q^e+1) ≤ (q²+1)e,       H_q ≥ q^(e−2)/(8e) ≥ q/24.

For the first inequality a nontrivial 5-part comes from q+1 for odd e or q²+1 for e twice an odd integer, by lifting. Multiples of four give no 5-part. This pays log d up to log 24. When e=2 draw an arrow d→q to the index q|a and reserve H_q for the path argument below.

## Groups with no changes of valuation

In the remaining case ∏_{q|P} X_q=P. Choose q with m=v₅(X_q+1) minimum. Then P≡±1 modulo 5^m and

    2^(t−1) H_q 5^m = 1+kd,       k≥1.                             (2)

If p=5 then X_q≡1 mod 5 and m=0. Whenever m=0, (2) gives H_q≥d/2. For p≥7 and m≥1 the sign must be positive. Indeed 2^d,2^b are each 2 or 3 modulo 5, so 2^d+2^b+2 cannot vanish modulo 5. Therefore 5^m divides 2^(b(p−1))−1. The order of 2 modulo 5 is four, and v₅(2⁴−1)=1, so 5^(m−1) divides p−1. Now d≡1 modulo 5^(m−1), and (2) implies 5^(m−1) divides k+1. Hence k≥5^(m−1)/2, giving H_q≥d/20.

For p=3 and j≥2 put x=2^(3^(j−1)), so 3P=x²−x+1. We claim m≤2+v₅(j−1). If j is even, x≡3 mod 5. Only x²−x+4 can vanish, and four times it is (2x−1)²+15, of valuation one. For odd j, x≡2 mod 5. Only x²−x−2=(x−2)(x+1) can vanish. Its valuation is 1+v₅(3^(j−1)−1)≤2+v₅(j−1) by lifting at 2⁴ and 3⁴. Thus H_q≥d/(50·5^v₅(j−1)).

## Consecutive lifted squares

Arrows are strictly increasing and injective at their targets by exact order, giving disjoint paths. Consider a path d₀→q₁→…→q_k with k≥1. Put w_i=log q_i and h_i=log H_{q_i}. The reserved rows have X_{q_i}=q_i². At two consecutive rows q<r, let 5^m be the smaller 5-part of q²+1 and r²+1. Then 5^m divides r−q or r+q because 5 cannot divide both if m>0. Thus

    q²/(2 max(H_q,H_r)) ≤ 5^m ≤ 2r,
    2w_i ≤ w_(i+1) + 2 + h_i + h_(i+1).

Summing gives 2(∑w_i−w_k) ≤ ∑w_i−w₁ + 2(k−1)+2∑h_i. Since log d₀≤w₁, the whole path costs at most

    log d₀ + ∑ w_i ≤ 2w_k + 2(k−1) + 2∑ h_i.

Pay w_k by the terminal group estimate, which uses a fresh seed of order 2q_k. Isolated vertices also use their terminal estimate. No extra factor or H_q is charged across paths. Allow 2 log 50 per terminal, two per arrow, log 3 for the omitted index if present, and at most (log 5)Ω(a)/2 for the doubled 3-power errors by ∑_{i≤n}v₅(i)≤n/4. These total less than 18 Ω(a), proving (1).

## Checks

[Lean](FiveDispersion.lean) checks the square collision and path sum arithmetic ([axioms](FiveDispersion.log)). [Integer controls](check_five_dispersion.py) test valuations, the common-power inequality and two actual consecutive lifts at a=5·11·683 ([output](five_dispersion_v2.log)). An [earlier run](five_dispersion.log) used a wider ordinary factor range and a weaker 3-power check. The complete proof is written.
