# Charging a second new prime against growth

Use the [fixed-parameter rational abc input](Height.md), which has not been independently rebuilt here. For a unitary perfect n let a=v₂(n), m the number of odd bases, H_i=log₂ X_i for the odd full powers in increasing order, L=log₂ H_m, Q=Σ log₂ e_i for the odd exponents. The bounds below supersede [SharedPrime](SharedPrime.md).

    ρ=81/1000,   α=ρ/(1−ρ),   β=log₂(4/3)/2,   κ=αβ/(2(α+β)).
    L ≤ m/(1+2κ) + o(a) < 0.941741 m + o(a),
    Q ≤ mL − (1+κ)L² + o(a²) ≤ 0.242500 m² + o(a²).

Here and below the strict comparison concerns the leading constants. This still allows unbounded a.

## Local inequalities

Take suffix notation b_i, f_i=2b_i−b_{i+1}, p_i=f_i/b_i and K_i=J_i A_i from [ShiftedSquare](ShiftedSquare.md). Suppress i and use primes for subsequent steps. Set d=log₂ D, k=log₂ K. Recall d+k≤f, H≥b−f+k−1, H≤b. Fix η>0 sufficiently small in abc with additive constant Z. Put W_i=b_i/(a+2)^3. On steps after H exceeds a sufficiently large polynomial in a+Z+2 classify the row as follows.

* A when the base divides J or its log is at most W_i.
* F otherwise if no previously unseen prime of log above W_i divides U_i.
* B in the remaining case.

As before the seed primes and 2 start seen, then step i reveals the divisors of X_i(X_i+1). A previously seen base divides J. Hence B reveals at least two primes above the local threshold. In F the primes above threshold dividing U also divide I.

At each i≤m−3 with neither of the first two labels B the following constraints hold with t=99999/100000.

    AA   tb ≤ 2f+2f'   or   2tb ≤ 3f+2f'+f''
    AF   tb ≤ 2f+3f'+f''
    FA   tb ≤ f+f'+f''
    FF   tb ≤ f+2f'+f''.

For F first, log rad I'≤b+mW_i since I' divides IU. For FA use I'+K'D''=D'X'. The second base is small or already divides I', so log rad(I'X')≤b+mW_i+W_{i+1}. The radical also costs at most d'+k'+d''≤f'+f'' in logs. The common gcd can be charged to K'D'', as in SharedPrime. This gives b'≤b+f'+f'' plus errors. FF follows from case 1 in ShiftedSquare with the larger of the two thresholds.

For A first, SharedPrime gives

    2H ≤ k+f+f'+d'+R+max(H,f'') + error.

Here R=log rad(X'+s), with s=0 for A next and s=1 for F next. In AA, d'+R≤f'+W_{i+1}. If H≥f'' subtract H, otherwise substitute the lower bound for 2H. This gives the two AA options. AF is exactly the second case of SharedPrime. All errors are O(ηb+Z+log(4m)+m max(W_i,W_{i+1})), with absolute constants. Since b'≤2b and m≤a+1, the displayed slack suffices for fixed small η and then large a. No lower bound on η is needed.

## Finite inequality

Write D_i^*=−log₂(1−p_i/2) for the growth loss, distinct from the integer gap D_i. For any contiguous interval of n such high steps with B-count N,

    Σ D_i^* + 2ρN ≥ ρ n − O(1).                                      (1)

Here are full details of the integer [certificate](check_price.py). A state consists of the present label and two bin indices for p,p'. Use bins of width 1/256 starting at zero, with the last extended to 2. Let P,Q,R denote the ordinary upper endpoints, at most 1, for p,p',p''. For a constraint ut b≤xf+yf'+f'' test

    ut ≤ xP+y(2−P)Q+(2−P)(2−Q)R.

The first AA option omits the third term. Passing to these endpoints preserves feasibility. In each coordinate the expression is affine. At p=2 it is 2x≥ut and at q=2 it is xp+2y(2−p)≥ut, so raising either coordinate towards 2 preserves the inequality. A coordinate above 1 can be replaced by 1 because x≥u and y≥u/2, and when R=1 the expression is at least u in all the rules containing it (for u=2 both x,y≥2). The rule without R ignores it. Thus the allowed third bins form a suffix. The program computes its first index by integer division.

For a bin starting at v use the lower price floor(10⁶ Σ_{j=1}^{10}(v/2)^j/(j ln 2)), replacing ln 2 by a rational upper bound from its atanh series. The code constructs a bounded integer potential V on states and verifies for every allowed transition

    V(current) ≤ price + 81000 (2·1_B−1) + V(next).

The suffix minimum includes every possible next label and compatible third bin, with the second bin becoming first. Summation gives (1), allowing bounded endpoint terms if the last two transitions have no local constraints. The [run](price.log) covers 196,608 states and the potential lies in [−162000,0]. This is an exact finite verification using integer NumPy arrays and rational scalar arithmetic. It does not formalise the abc deductions.

## Integrating without charging a row twice

Let l(y) count H_i≤2^y and R(y) count log₂ q_i>2^y. Let M(y) count steps introducing at least two primes above that threshold. Use (7) and (8) of [SquareGap](SquareGap.md). In particular

    l(y) ≥ y + Σ_{i≤l(y), i<m} D_i^* − O(log(a+2)),
    R(y) ≥ L−y+2β M(y)−O_η(log(a+2))−m log₂(1+η).

The first bound also holds at L by using b_m≥H_m. The second holds above y₀=O_η(log(a+2)), chosen large enough for the local estimates.

Take y₀≤z≤y≤L and apply (1) to steps with 2^z<H_i≤2^y, i<m. Denote the loss sum there by D and the B-count by N. Telescoping b_{i+1}/b_i shows n−D≥y−z−O(log(a+2)). Indeed the first b after scale z is at most log₂(2^a+1)+Σ_{H_i≤2^z}(H_i+1)+O(log m), and the terminal b is at least 2^y, including at the peak. Thus

    D ≥ α (y−z−2N) − O(log(a+2)).                                 (2)

For Q, average (2) over a starting scale z in [y₀,L] with cumulative distribution

    P(z≤x) = min(1, βx/[α(L−x)])    for y₀≤x<L,

putting the initial mass at y₀ and taking the endpoint value 1. If L≤y₀ there is nothing to prove. At each y use the saving zero for y<z. The actual low count loss bounds this average since it dominates every chosen subinterval loss. Integrating over y, the positive term gives

    ∫_{y₀}^L α(L−x) P(z<x) dx
        = κ L² − O_η(log²(a+2)).

Indeed this is the area under min(α(L−x),βx), up to the omitted initial segment. Each B at scale x=log₂ H_i costs at most 2α(L−x)P(z<x)≤2βx. Its two revealed primes exceed W_i≥2^x/(a+2)^3, so it contributes at least 2β(x−O_η(log(a+2))) through the integrated high count. The total uncovered error is O_η(a log(a+2)) plus mL log₂(1+η). Since Q is the integral of m−l(y)−R(y) from zero to L, first let a grow and then η decrease to zero. Completing the square gives the stated Q bound.

For L alone take y=L and z=y₀+3 log₂(a+2) in (2), again dismissing smaller L. Thus m−L≥α(L−2N)−O_η(log(a+2)). The high count at y₀ gives m−L≥2βN−O_η(log(a+2))−m log₂(1+η). Take the weighted average with weights β/(α+β) and α/(α+β) respectively and pass to the same limits.

Run python3 wiki1052-dec23/check_price.py from the workspace root with NumPy to reproduce the certificate and rational constant bounds.
