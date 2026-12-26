# A uniform eighth contribution outside simple Mersenne primes

Let n be unitary perfect with a=v₂(n)≥3501. Remove all odd prime powers X=p^e exactly dividing n for which e=1 and p is a Mersenne prime. List the remaining odd full powers in increasing order X₁<X₂<…<X_m. Repeated powers of Mersenne bases remain in the list.

**Computer-assisted result.**

    Σ_{i>7} 1/X_i > 2^(−3502).                                  (1)

Consequently at least eight such powers occur and X₈ < (a−6) 2^3502, since each odd row costs at least one of a+1 factors of two in the product of successors. There is no assumption on n/8^a, the number of seed factors, the assignment of suppliers or v₂(a).

A separate consequence for the [rational product problem](MovingPrefix.md) is that every infinite product of distinct (1−2^(−t)) with 2^t−1 prime, if rational, has reduced denominator greater than 2^1800. This does not exclude larger denominators.

## One-sided inequalities

Put R_j=(1/2) ∏_{i≤min(j,m)} (1+1/X_i). Let P_K be the product of 1−2^(−t) over the removed simple Mersenne primes with t<K. Unitary perfection gives

    P_K = R_m (1+2^(−a)) / ∏_{removed t≥K}(1−2^(−t)).

In particular R_j<P_K≤1, strictly even when the list is exhausted. Taking the ratio R_j/P_K and bounding one minus a product of numbers in [0,1] by the sum of their individual losses gives

    P_K−R_j ≤ 2^(−a) + 2^(1−K) + Σ_{i>j} 1/X_i.                (2)

The geometric tail uses distinct indices. Suppose (1) fails. For K≤1080 and 0≤j≤7 we then have

    P_K−R_j ≤ 4·2^(−K) + Σ_{j<i≤min(7,m)} 1/X_i.

If a lower bound g for P_K−R_j exceeds 4·2^(−K), another row must exist when j<7, and

    X_(j+1) ≤ floor((7−j)/(g−4·2^(−K))).                       (3)

## Exact comparison with rational numbers

All possible exponents below 4253 are covered by

    2 3 5 7 13 17 19 31 61 89 107 127 521 607 1279 2203 2281 3217.

The [C replay](check_farey.c) uses trial division of the exponent and the necessary Lucas–Lehmer condition proved in [JointPrefix](JointPrefix.md). Splitting a square into its high and low p-bit parts and adding them preserves its residue modulo 2^p−1. The final test uses exact divisibility. Sufficiency is unnecessary since extra indices would only enlarge the search.

For a prefix value T=P/D in (0,1] and integer denominator cap N, find the largest fraction strictly below T of denominator at most N. Start with a/l=0/1 and b/r=1/1 satisfying

    a/l < T ≤ b/r,    bl−ar=1,   x=Pl−Da>0,    y=Db−Pr≥0.

When l+r≤N replace the left endpoint by the mediant if x>y and the right otherwise. The determinant stays one. Both programs batch runs by adding the largest admissible multiple of the opposite endpoint, preserving strictness on the left and the cap. The left multiplier is bounded by floor((x−1)/y) when y>0, the right by floor(y/x). Once l+r>N every strictly intermediate fraction has denominator at least l+r by the determinant identity. The desired gap is x/(Dl). The C check compares x 2^PREC with l 2^S for D=2^S. This also handles the empty prefix T=1.

Exhausting all 262,144 subsets gives these strict lower bounds on T minus any smaller rational with the indicated denominator cap.

| Cap | Gap | Replay |
|---|---|---|
| 2^1414 | 2^(−3500) | [135,070,971 batches](farey_small.log) |
| 2^1800 | 2^(−4240) | [176,044,208 batches](farey.log) |

For the infinite-product assertion take T from its prefix below 4253. The full value is strictly smaller and the gap is at most 2^(−4252), proving the claim by the second line. For finite n the second line also implies that whenever a≥4241 and the reciprocal tail after any prefix is ≤2^(−4242), its R_j has reduced denominator greater than 2^1800.

## Bounding the first seven denominators

The [Python replay](check_ladder.py) starts at R₀=1/2. For j=0,1,2,3 it takes K=64 and computes the gap to the least strictly larger candidate prefix by binary search in the sorted list of all subset products. If there is none the branch is impossible. It enumerates X₁,X₂,X₃ using (3), testing odd prime powers by trial division and requiring strictly increasing sizes. It excludes powers of the form 2^t−1. This is safe because an odd base to an even exponent has successor 2 modulo 8, and for odd exponent greater than one the successor has an odd factor (p^e+1)/(p+1)>1. Reusing the same base at different powers is harmless for this upper bound. Cases with no room for a strictly larger fourth row are discarded.

For each remaining triple, multiply the reduced denominator of R₃ by the bound on X₄. The maximum is 5,346,282,429,835. For the next three steps the programme only needs an upper bound N on the reduced denominator. At each step choose K=2 bitlength(N)+160, enumerate all prefix products below K, and use the minimum strict left gap with cap N as g. Multiply N by (3), which is valid since the next rational multiplier is (X+1)/X. The [exact run](ladder.log) gives

| j | K | Bit length of the resulting cap on the denominator of R_(j+1) |
|---|---|---|
| 4 | 246 | 143 |
| 5 | 446 | 460 |
| 6 | 1080 | 1414 |

Every adjusted gap is positive. Now apply the first C bound to R₇ and P_4253. Under the assumed failure of (1), (2) gives a gap at most 2^(−3501)+2^(−4252)+2^(−3502)<2^(−3500), a contradiction.

## Reproduction and limits

From this directory with GMP installed, run the following. On Homebrew add the include and library paths for GMP if needed. Keep assertions enabled.

    clang -O3 check_farey.c -lgmp -o /tmp/w1052farey
    /tmp/w1052farey
    clang -O3 -DBITS=1414 -DPREC=3500 check_farey.c -lgmp -o /tmp/w1052small
    /tmp/w1052small
    python3 check_ladder.py

The Python script checks the candidate list in farey.log against a literal list. The successful arithmetic runs are separate from the written proof. Two exploratory targets failed. A [larger denominator cap](farey_trial.log) with cap 2^2080 and precision 4200 failed on 983 masks. A [shorter prefix](farey_3200_trial.log) with K=3217, cap 2^1414 and precision 3200 failed on 681. These are counterexamples to the proposed separation bounds, not unitary perfect numbers.
