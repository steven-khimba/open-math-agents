# The Pratt-closure multiplicity bound for actual binary transfer

Let \(S=2^a+1\) and let \(T\) be the full set of odd seed primes and odd prime descendants under \(p\mapsto p+1\). This set is finite since every odd prime divisor of \(p+1\) is less than the odd prime \(p\). Define its integer collision product
\[
 P_T=S\frac{\prod_{p\in T}\operatorname{oddpart}(p+1)}{\prod_{p\in T}p}.
\]
Each prime in \(T\) divides \(S\) or an odd successor of another row in \(T\), so the denominator divides the numerator.

For an actual unitary perfect number, let \(F\) be its set of simple odd rows reachable from \(S\) through simple rows. Let \(D\) be its binary transfer to repeated bases and \(E\) the prime support of \(D\). Put \(O=T\setminus F\). Exact valuation accounting gives
\[
 S\prod_{p\in F}\operatorname{oddpart}(p+1)=D\prod_{p\in F}p.
\]
Every prime \(q\in O\setminus E\) has no payment from \(S\) or \(F\). A payment there would put a simple row in \(F\) or a repeated prime in \(E\). It therefore receives at least one valuation from an omitted row of \(T\). Also \(E\subset O\). Cancelling now gives
\[
 \frac{P_T\operatorname{rad}(D)}{D}
   =\frac{\prod_{p\in O}\operatorname{oddpart}(p+1)}
          {\prod_{p\in O\setminus E}p}\in\mathbb N.
\]
Thus \(D/\operatorname{rad}(D)\) divides \(P_T\) with no bound on width. If transfer dominates the simple cost, the exact binary budget gives \(\log_2\operatorname{rad}(D)+\log_2P_T>(a-1)/2\).

The product \(P_T\) is already above \(2^{a/2}\) in seed-only computations at \(a=64\) and \(a=128\), where it is \(40731508125\) and \(51072952609526203125\), respectively. These computations use only the seed and make no existence claim at either exponent. At Wall's \(a=18\) one obtains \(P_T=75\), \(D=125\) and \(\operatorname{rad}(D)=5\), with quotient 3 in the exact identity.
