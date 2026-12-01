# Paired high-cost rows in the transfer density bound

Suppose an odd transfer T of bit length b arises from the residual balance of a unitary perfect number, and the residual group has at most K rows. For integers K >= 3 and b >= 2K, the number of such odd transfers in the bit-length-b block is at most

    100 * 2^K * 2^(b - 2b/(K*2^(K-1))).                         (1)

The original covering argument gives a saving exponent b/(K*2^(K-1)). This deduction doubles it. Both arguments leave a sparse exceptional set and neither by itself excludes that set.

## Residual input and a simple row's supplier

The residual rows w=q^e satisfy product(1+1/w)=2^b/T, and their dyadic costs v2(w+1) sum to b. Every prime q dividing T occurs as a repeated residual base, with exponent e>=2. Thus a simple residual row q has q not dividing T. The full valuation balance at q then forces a different residual row w to have q | (w+1): all odd supplies from the binary group to residual bases are accounted for in T. The source w differs from q since q does not divide q+1. As w is odd, 2q divides w+1, so w>=2q-1.

A row with maximum cost c has c>=b/K. Because b>=2K, c>=2. We distinguish its exponent e.

* If e=1, put q for the row. Its cost implies q>=2^c-1. Its different supplier satisfies w>=2q-1. Their combined log abundance is at most 1/q+1/(2q-1) <= 2/q <= 2^(2-c) <= delta_s, where delta_s=2^(2-b/K)<=1. Remove both rows; the remaining log abundance is in E_{K-2}.
* If e>=2, then c>=2 implies e is odd and hence at least 3. The prime base satisfies q>=2^c-1, and its row q^e >= (2^c-1)^3. Its log abundance is at most delta_r=2^(3-3b/K)<=1. Remove the row; the remaining log abundance is in E_{K-1}.

Here E_m denotes sums of at most m terms log(1+1/w), with arbitrary integers w>=3, including the empty sum. The prior cover proves E_m is coverable by 5*2^m*delta^(-1+2^(-m)) intervals of length delta for 0<delta<=1.

## Counting transfer values

Consecutive z(T)=log(2^b/T) values in the bit-length-b block have spacing at least 2^(-b). Enlarging each cover interval by delta at each end gives length 3delta. Thus at most 1+3delta*2^b transfer values lie in an enlarged interval. For K>=3, delta_s*2^b>=1 and delta_r*2^b>=1. Therefore the simple-row case contributes at most

    20 * 2^(K-2) * 2^b * delta_s^(2^(-(K-2)))
      <= 80 * 2^(K-2) * 2^(b - b/(K*2^(K-2))),

and the repeated-row case contributes at most

    20 * 2^(K-1) * 2^b * delta_r^(2^(-(K-1)))
      <= 160 * 2^(K-1) * 2^(b - 3b/(K*2^(K-1))).

The simple-case saving is 2b/(K*2^(K-1)), and the repeated-case saving is larger. Adding the two displayed estimates yields (1). Odd transfer spacing is at least as large as the integer spacing used here.

## Two-row edge case

For K=2 and b>=4, the same supply and removal argument holds, with E_0={0} in the simple case. The bound is

    1 + 3*2^b*delta_s
      + 10*delta_r^(-1/2)*(1+3*2^b*delta_r).

This form keeps the grid term 1 explicitly because delta_r*2^b can be less than 1. K=1 is not needed for (1); it can be treated separately. The bound is a union of possible high-cost-row types, so it remains valid if several rows tie for maximum cost.

For L = log₂ b, taking K = floor(L − 2 log₂ L + 1) gives 2^K <= 2b/L² and 2b/(K 2^(K−1)) >= 2L²/(L+1). The corresponding proportion tends to zero, and its reciprocal sum over all dyadic blocks converges. This remains an exceptional-set result, and a uniform bound requires further information about the exceptional transfers.

The residual supplier step and the grid bounds were independently checked. The proof assumes the binary-group decomposition and its valuation balance as stated in the existing transfer analysis.

## When the supplier has even exponent

Suppose the high-cost simple row is the prime q, with v₂(q+1) at least two, and its residual supplier is w=p^e. If e is even, w is an odd square, so (w+1)/2 is 1 modulo 4. The simple base q is 3 modulo 4 and its incoming valuation is exactly one. Hence (w+1)/2 has another prime factor r congruent to 3 modulo 4, occurring to an odd exponent. The prime r differs from q and p. It is also a residual base: if repeated this is part of the transfer decomposition, and if simple its supplier w lies in the residual group. Thus an even-exponent supplier forces a third residual row. Its size is not controlled by this congruence, so the two-row density cover remains the applicable general bound.

A third row cannot be required from residual balance alone in the odd-exponent supplier case. For T=27, the residual rows 7 and 27 have exact valuation balance: 3³ enters from T, 27 supplies 7, and 7 sends no odd factor. Their total cost is five and their abundance is (8/7)(28/27)=32/27. The transfer 27 is excluded by a separate global search, so this is a residual-ledger model rather than a unitary perfect number.

In the even-exponent case, the extra factor also gives w+1 at least 2qr, and hence at least 6q. If the supplier w is simple instead, its own incoming factor must come from another residual row v with v+1 at least 2w. That row is different from q because w>q+1. Thus q, w and v are three distinct large rows, with w at least 2q−1 and v at least 2w−1. The unresolved two-large-row possibility has an odd repeated supplier, as illustrated by the residual ledger above.
