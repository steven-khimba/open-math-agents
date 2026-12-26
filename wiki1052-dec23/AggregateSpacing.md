# A uniform approximation bound across all seed rows

All logs are binary. Let n be unitary perfect, a=v₂(n), Y=2^a+1, and E=max(0,log(n/8^a)). No restriction on the odd part of a or external abc input is needed.

## Two consequences

1. Consider the good seeds of [SeedWeights](SeedWeights.md), for any a. These are primes p dividing Y for which all odd factors of X_p+1, X_p=p^v_p(n), are Mersenne primes greater than 3 occurring once in n. Ignore p=3. For each such seed write its Mersenne indices as t_i, with no bound on their number. Pick **a separate real number x≥0 for each seed** and nonnegative integers c_i. Suppose on a selected family of rows, with N total indices,

       Σ c_i ≤ R N,         Σ |t_i−c_i x| ≤ H N,          R≥1, H≥0,

   where both sums extend over that whole family. Then

       Σ t_i ≪ a √(R(1+H+log R)/log a).                          (1)

   This holds without a bound on n/8^a. In particular two-child good seeds with average index difference o(log a) account for o(a) bits, even for a power of two. The same holds for any arity with bounded average multiplier and mean absolute error o(log a). Multipliers and errors need not be uniformly bounded on individual rows.

2. Assign every nonseed odd prime q to one odd supplier of q. Consider all children of seed primes in this assignment, using t_i=v₂(X_q+1) in place of a Mersenne index. If the two average bounds hold on this entire set, then

       a ≪ R(1+H+log R) (E + √(a/log a))².                      (2)

   Thus fixed R,H force n/8^a ≥ 2^(c√a) for some c>0 and sufficiently large a. For bounded n/8^a one needs R(1+H+log R) ≫ log a in **every** assignment. In particular even the best choice of a separate median in each row incurs mean absolute deviation ≫ log a when all c_i=1.

These are restrictions on distribution, not a proof of finiteness. They allow widely dispersed indices. The first bound replaces the odd-part condition of [PatternSpacing](PatternSpacing.md) for actual good seeds. That earlier result also applies to synthetic factors without prime indices.

## One row with arbitrary arity

Use the [VariableBranching](VariableBranching.md) setting

    P | Y,     P w = U ∏ (B_i 2^t_i−1) − 1,

where P is an odd prime power, U≥2, w and B_i positive integers, t_i≥1 and the number k of children is positive. Write

    T=Σ t_i,    A=k+1+log(U w ∏ B_i),
    C=max(1,Σ c_i),    J=A+log C+Σ|t_i−c_i x|.

We claim

    T ≤ A + 16 √(a C J).                                        (3)

Put S=√(a C J), r=S/a. If 16S≥a use T≤a+A, which follows from P≤2^a+1 and P w≥2^(T−k). Otherwise let L=floor(C/r), so C/(2r)≤L≤C/r. There are integers 1≤Δ≤L, n₀≥0 with |Δx−a n₀|≤a/L, by pigeonholing the fractional parts of m x/a for 0≤m≤L. Set n_i=c_i n₀. Then

    W=Σ|Δt_i−a n_i| ≤ Ca/L+LJ ≤ 3S.

To use the precise obstruction (2)–(3) of VariableBranching, the logarithm of the denominator also needs control when C is large. Indeed

    Δ(A+2+log Δ) ≤ (C/r)(J+2+log(1/r))
                  ≤ S(2+log(1/r)) ≤ a/2.

Here J≥2 and u(2+log(1/u)) increases on (0,1/16] with endpoint value 6/16. Thus W+Δ(A+2+log Δ)<a. This implies both conditions of (3) there, so (2) there must fail. Consequently log P ≤ AΔ+W+log Δ ≤ 5S, since Δ≤L≤S/J. Finally T≤log P+k+log w≤log P+A. This proves (3). There is no assumption that x is an integer or that the c_i are positive.

## Summation

On any nonempty collection of occupied rows let A*,C*,J* be the sums of the corresponding parameters. Cauchy–Schwarz gives

    Σ T ≤ A* + 16√(a C* J*).                                    (4)

There are at most N rows. Thus C*≤(1+R)N. Since log C≤log R+C/(R ln 2), summing gives J*≤A*+O(N(1+H+log R)).

For (1), every good seed other than 3 occurs once by [OddExponent](OddExponent.md), so P=p, w=1, U≤4 and every B_i=1. The odd indices are distinct primes across all these rows by the supplier identity. Their sum is ≤a+1 since each simple Mersenne prime contributes exactly its index to the valuation of the product of successors. The elementary prime counting bound π(z)=O(z/log z) gives N≪√(a/log a) by counting below √(a log a) and using the sum above it. Hence A*=O(N) and (4) proves (1).

## All seed children

Write m for the number of odd bases, s for the seed count and h_q=oddpart(X_q+1). The same distinct-index estimate applies to all simple Mersenne primes in n. By [SeedChildren](SeedChildren.md), s≪E+√(a/log a). The [size identity](ScaleDensity.md) gives log(V H₀)≤E+2s with V=∏_{p seed}X_p/Y and H₀=∏_{q nonseed}h_q. Every nonseed other than a simple Mersenne prime has h_q≥3 by the elementary factorisation of odd powers plus one. Thus

    m + log(V H₀) ≪ E+√(a/log a) = Z.

At each seed p take P=p^v_p(Y), w=X_p/P, and U=(X_p+1)/∏_{assigned q}q. This is an even integer. Each child has B_q=(q+1)/2^t_q integral and ≤h_q. By [SeedExpansion](SeedExpansion.md), the sum of logs of all odd unassigned remainders is ≤E+3m. The binary parts at seeds cost ≤2s in total, the w cost log V, and the B_q cost ≤log H₀. Thus A*=O(Z), including the overheads of unoccupied seeds if desired.

In fact the total T of assigned seed children is at least a−O(Z). Multiply the equalities X_p+1=U∏q over seeds and use ∏ X_p≥Y, log q≤t_q+log B_q and the preceding overhead bounds. This includes seeds without children. Now (4) gives

    a ≤ O(Z) + O(√(a R(1+H+log R)) Z).

This proves (2), also when no rows are occupied since then a=O(Z). For fixed R,H the √(a/log a) part of Z is negligible against √a, giving the exponential conclusion.

## Removing the largest child of every seed

One consequence needs no preselected pattern. In the regime E=o(√a), let b be the number of occupied seeds, and let D be the sum of child indices left after deleting a largest child in every occupied seed. Then

    D ≫ a/b ≫ √(a log a)     when R₀=n/8^a is bounded,

and the first inequality still holds for E=o(√a). Indeed set x to the largest index on each row, c_i=1 at that child and zero at all others. Then C*=b, J*=A*+D. Since ΣT≥a−O(Z), (4) gives b(A*+D)≫a. We have b A*=O(Z²)=o(a), proving the claim. In particular even many singleton rows cannot cover the budget by themselves. In fact (4) on singleton rows alone bounds their total by O(Z√a)=o(a).

## Verification

[Lean](AggregateSpacing.lean) checks the scalar error bound, numerical obstruction and a quadratic comparison ([axioms](AggregateSpacing.log)). [Exact controls](check_aggregate_spacing.py) use actual seed powers with synthetic multipliers and rational approximations, including several children and power-of-two exponents a ([counts](aggregate_spacing.log)). They round log costs upwards and exercise local inequalities. The resultant argument inherited from VariableBranching and the general summation are written proofs.
