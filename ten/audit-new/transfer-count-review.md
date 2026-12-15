# Review of the unrestricted transfer count

## Verdict

The first three sections of `frontier-new/transfers.md` are sound as paper arguments.  They give necessary counting restrictions, not a bound on the exponent of an individual transfer.  The Rankin argument yields

\[
 \#\{D\in[2^K,2^{K+1}):D\text{ is attainable for some }a\le K^B\}
 \le 2^{(1-1/B+o(1))K}
\]

for every fixed `B >= 1`.  The separate union-of-trees argument gives density zero when `a <= A(K)`, where `log A=o(K)`.

## Checks

1.  Expanding an occurrence labelled by an odd prime `p` replaces frontier log-mass `log_2 p` by at most

    \[
    \log_2\operatorname{oddpart}(p+1)
       \le \log_2p-\log_2(3/2).
    \]

    The initial frontier mass is below `a+1`.  Since every node is eventually expanded, including a leaf whose odd successor part is one, this bounds the total number of occurrences by `(a+1)/log_2(3/2)`.  Repeated labels only reduce the number of distinct candidate bases.

2.  For an actual transfer, membership in `supp(D)` fixes the stop rule.  A repeated base cannot occur as a simple internal row, so every reached occurrence of a support prime stops.  Conversely, a reached non-support prime must be the unique simple row at that base and is expanded.  If a non-support label were reached twice, or arrived with multiplicity greater than one, the candidate support would simply be unrealizable because a simple row has receiving capacity one.  Thus this possible collision does not create two transfers with the same support.  Multiplying all stopped occurrences recovers their full transfer valuations.

3.  For a fixed `a`, let `N=O(a)` be the number of distinct candidate labels.  Replacing them by the smallest possible primes only enlarges the Euler product, so `p_i >= i+1` suffices.  Rankin's bound is

    \[
    \#D\le (2Q)^\sigma\prod_{i\le N}(1-p_i^{-\sigma})^{-1}
       \le (2Q)^\sigma\exp(O_\sigma(N^{1-\sigma})).
    \]

    With `N=O(K^B)` and fixed `epsilon>0`, take
    `sigma=1-1/B+epsilon`.  Then `N^(1-sigma)=O(K^(1-B epsilon))=o(K)`.  The polynomial sum over `a` is also `2^o(K)`.  Letting fixed `epsilon` tend to zero in the resulting limsup proves the displayed `o(1)` exponent.  For `B=1`, this means taking `sigma=epsilon`; it correctly gives `Q^o(1)`, not a literal uniform bound obtained by setting `sigma=0`.

4.  Across `a<=A`, the union has `O(sum_{a<=A}a)=O(A^2)` labels.  Candidate integers divisible by a union label `p>A^3` number

    \[
    O\!\left(\sum_p(Q/p+1)\right)=O(Q/A),
    \]

    since `log A=o(K)` also makes `A^2=o(Q/A)`.  All remaining candidates are `A^3`-smooth.  Summing prime-power valuations over integers below `2Q` gives total logarithm `O(Q log A)`, hence only `O(Q log A/K)` such integers in the dyadic interval.  The resulting proportion `O(1/A+log A/K)` tends to zero.

## Scope and suggested clarification

The only structural step not covered by `Transfer.lean` is the support-determines-stopping assertion.  Its paper proof is valid, but the text would be more robust if it explicitly mentioned the capacity-one collision point in check 2.  `Transfer.lean` certifies the potential decrease, not the interpretation of the occurrence tree or the analytic Rankin and smooth-number estimates.
