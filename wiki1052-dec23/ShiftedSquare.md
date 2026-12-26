# A choice of two consecutive-power comparisons

Use the notation and fixed-parameter rational abc input of [SquareGap](SquareGap.md). All logs except ln are binary. For the odd full powers X_i=q_i^e_i in increasing order write H_i=log X_i, h_i=log q_i, L=log H_m, Q=Σ log e_i, and a=v₂(n). The following improves the unrestricted constants:

    α = 1/(26 ln 2),     β = log(4/3)/2,     κ = αβ/(2(α+β)),
    Q ≤ mL − (1+κ)L² + o(a²) ≤ m²/[4(1+κ)] + o(a²),
    L ≤ m/(1+2κ) + o(a).                                         (1)

The last two coefficients are respectively below 0.244645 and 0.958055. This does not bound a. We also obtain a local restriction involving 1/e_i and 1/e_{i+1}, independent of the number of primes introduced.

## Identities and scales

In the suffix beginning at i let I be the entering product, D the leaving product minus I, J the part of X supplied from outside, A the part of X+1 paid outside, U=(X+1)/A, K=JA. The current row index is suppressed and primes denote successive indices. The positive integer D is odd since I is odd and all payments to 2 are external. K is even. Put

    c=log(4m),   C=2c+1,   b=log I+C,   f=2b−b',   p=f/b,   k=log K.

We use log(DK)≤f, H≤b, b'≤2b and H≥b−f+k−1, the last because b−f+k=log(X+1). For s=0 or 1,

    K D' (X'+s) = D X² + E_s,
    E_s = (D−K D')X + K(K'D''−(1−s)D').                         (2)

This is the elimination in SquareGap with s K D' added to both sides. Both errors are odd, so neither vanishes. We work at i≤m−3. With R=log rad(X'+s),

    log |E_s| ≤ f+f'+max(H,f'')+2,
    2(1−η) H ≤ 2f+2f'+h+R+max(H,f'')+2+Z.                       (3)

Indeed in abc the radical after reduction by g is at most D K D' q_i rad(X'+s) |E_s|/g. The largest term before reduction is at least X². The same favourable gcd cancellation as in SquareGap applies. Below put B₀=10(C+Z+10), so all additive constants are covered even for small rows.

## A bound using the actual exponents

Take s=0. When H≥f'' subtract H in (3) and use H≥b−f−1 and H≤b. When H<f'' use 2H≥2b−2f−2 instead. This gives respectively

    (1−2η)b ≤ 3f+2f'+h+h'+B₀,
    (1−2η)b ≤ 2f+f'+f''/2+(h+h')/2+B₀.

As h≤b/e and h'≤2b/e', both imply

    1−2η ≤ 3p+4p'+2p'' + 1/e + 2/e' + B₀/b.                    (4)

For example, even when many new large primes enter, a run with both exponents large must lose growth. Precisely, on any interval of r≥3 consecutive rows with all e≥M>3 and b≥V, the sum of d_j=−log(1−p_j/2) over its r−1 transitions is at least

    (r−3) (1−2η−3/M−B₀/V) / (18 ln 2).

Sum (4) over the r−3 windows and use d_j≥p_j/(2 ln 2). The bound remains true if its right side is negative.

## A bound with only two opportunities to introduce extra primes

Count prime introductions at the first occurrence in X_j(X_j+1), excluding all prime divisors of 2(2^a+1). Fix W≥1. Suppose neither step i nor step i+1 introduces two or more primes with log greater than W. Then

    1−2η ≤ 3p+6p'+4p'' + (4mW+B₀)/b.                            (5)

Call a base exceptional if h>log J+W, which implies that it is new above threshold. At such a step every prime in U above threshold divides I. Indeed it was seen before and its target is later. Thus log rad(IU)≤log rad I+mW.

**Case 1. The first base is exceptional.** Then log rad I'≤b+mW since I' divides IU. If the second base is exceptional too, log rad(I'U')≤b+2mW. Apply abc to I'+(D'+K'D'')=D'A'U', giving

    (1−η)log I' ≤ log rad(I'U')+2f'+f''+1+Z.

If the second base is ordinary, apply abc to I'+K'D''=D'X'. The radical bound instead gives

    (1−η)log I' ≤ log rad I'+f'+f''+h'+Z
                 ≤ b+2mW+2f'+f''+Z.

Since b'=2b−f these both suffice for (5).

**Case 2. The first base is ordinary.** Use s=0 for an ordinary second base and s=1 for an exceptional second base. In either case

    log D' + R ≤ 2f'+f''+1+mW.

For the ordinary case use h'≤log J'+W. For the exceptional case the previously seen primes of U' divide gcd(I',U'), which divides D'+K'D'' by D'A'U'=I'+D'+K'D''. Hence R≤log A'+mW+1+f'+f''. Including log D' gives the claim.

Retaining log D' explicitly in the radical estimate of (3) and using h≤k+W yields

    2(1−η)H ≤ 2f+3f'+f''+k+max(H,f'')+3+2mW+Z.

When H≥f'', use H≥b−f+k−1 after subtracting H and moving 2ηH to the right, which is bounded there by 2ηb. This gives

    (1−2η)b ≤ 3f+3f'+f''+4+2mW+Z.

Otherwise use 2H≥2b−2f+2k−2 and divide by two to get the weaker but sufficient bound

    (1−2η)b ≤ 2f+1.5f'+f''+4+2mW+Z.

Since f'/b≤2p' and f''/b≤4p'', this proves (5).

## Integrating

Apply the scale inequalities (7) and (8) of [SquareGap](SquareGap.md). Choose y₀ of order O_η(log(a+2)) large enough there and with 2^y₀≥(a+2)²(4m+B₀+1). For x in [2y₀,L−3) take the last i with log b_i≤x. Then i+3≤m, b_i>2^(x−1), and each index is chosen on a set of length at most one. Set W=2^(x−y₀).

Use S for the x where neither of the first two steps introduces multiple primes above W, and P for the complement. On S the last error in (5) is o(1) uniformly as a grows. For x≤y−3, each of the three steps belongs to the low rows at scale 2^y. On integrating (5) over such x in S, a fixed p_j receives weight at most 3+6+4=13. Thus the loss term in (7) of SquareGap is at least

    α (1−2η−o(1)) · length {x in S : x≤y−3}.

On P each extra introduction step is used on length at most two, giving the saving β · length {x in P : x≥y+y₀} in (8) there. The remaining integration is identical: integrate the minimum of α(1−2η−o(1))(L−x) and βx, with endpoint and shift errors O_η(a log(a+2)). The peak bound follows by using the two endpoint estimates separately as in SquareGap. Let η tend to zero after the large-a limits. This proves (1).

## Peak bound from the reciprocal exponents

Let S=Σ 1/e_i. There is also the estimate

    L ≤ m + m log(1 − max(0,m−3S)/(18m)) + o(a).               (7)

To see this take V=(a+2)²(B₀+1) and start immediately after the last b_i≤V. For fixed η, b₁≤V eventually. If b_m≤V the estimate is immediate since log V=O_η(log(a+2)). Otherwise there are n≥1 remaining rows and the first has b≤2V. Summing (4) gives

    9 Σ p_i ≥ n−3S−2ηm−O(1),

over the n−1 remaining transitions. Concavity of log(1−p/2), padding with zeros to m terms, bounds the log of the final b by

    log(2V) + n + m log(1−max(0,n−3S−2ηm−O(1))/(18m)).

The expression increases with n on [0,m], since the derivative away from the kink is at least 1−1/(17 ln 2). Use n=m and let η decrease after taking limits. This proves (7). For S=o(m) the leading coefficient is log₂(17/9)≈0.91754. The unrestricted estimate (1) remains useful when there are many simple rows.

## Checks

[Lean](ShiftedSquare.lean) checks the identity for both shifts, the fact that its error cannot vanish, and the final ordinary-case inequality. The [axiom output](ShiftedSquare.log) contains only standard axioms. [Exact tests](check_shifted.py) exercise the two identities for each of 7,187 triples across subsets of known examples and check weighted window multiplicities on synthetic walks. [Output](shifted.log) includes rational-series upper bounds on both constants. This is a written argument with selected checks, not a complete formalisation.
