# Simple-descendant repayment of a square row

In a unitary perfect number, suppose an odd prime-power row \(p^2\) supplies a simple prime \(q\), and some simple descendant of \(q\) supplies \(p\) along a path of simple rows. The only possible such path is \(3^2\to5\to3\). In particular a square row with \(p\equiv1\pmod4\) receives no valuation from its own simple descendant trees. These statements allow arbitrary other inputs and side branches.

Select one valuation returned at the endpoint of the path. Write its full multiplier as an even integer, including any unselected valuations and other outputs. Folding the path back towards its root gives
\[
 q=Ap-B,\qquad A\ge2\text{ even},\qquad 0<B<A.
\]
Here \(A\) is the product of the even path multipliers. Its path abundance is exactly \(Ap/q\), by cancellation of the simple rows. Also \(B=A-1\) holds only if every path multiplier is 2. At the endpoint the difference \(A-B\) is its multiplier minus one, and extending backwards by multiplier \(m\) replaces the difference by \(m(A-B)-1\). Thus a difference of one propagates backwards only when every multiplier equals 2.

Put \(W=(p^2+1)/(2q)\), a positive odd integer since \(v_2(p^2+1)=1\). The path and original square row have combined abundance strictly below 2, since the binary row has abundance strictly above one. Hence
\[
 \frac{Ap}{q}(1+p^{-2})<2,\qquad AW<p.
\]
Because \(q\mid p^2+1\) and \(Ap\equiv B\pmod q\), we also have \(q\mid A^2+B^2\). If \(W\ge3\), then \(2A<p-1\) and
\[
 0<A^2+B^2<2A^2<A(p-1)<q,
\]
which contradicts divisibility. Therefore \(W=1\) and \(q=(p^2+1)/2\). Now
\[
 2B+1=(2A-p)p.
\]
The coefficient \(2A-p\) is a positive odd integer, and \(2B+1<2A<2p\), so it equals one. This yields \(A=(p+1)/2\) and \(B=A-1\). Every multiplier is therefore 2 and \(p=2^J-1\), where \(J-1\) is the number of simple rows in the selected path. In particular already at this point \(p\equiv1\pmod4\) is impossible. In the remaining case the cycle contains exactly the prime chain
\[
 1+2^i(p-1),\qquad 0\le i\le J-1.
\]
It is precisely `vertex (J-1) i` in the checked Lean theorem [`OMA.Erdos1052PureHalf.no_prime_chain`](erdos1052-pure-half-chain.lean). That theorem excludes all \(J\ge3\). At \(J=2\) the path is \(3^2\to5\to3\), which occurs in 90.

An exact check independently enumerated paths through odd prime factors of successive simple-row outputs for every prime \(p<2000\). The only path paying \(p\) back whose abundance with \(p^2\) is less than two was the path through 5 at \(p=3\).

## At least two outside valuations for an odd repeated exponent

Suppose \(p^e\) has odd exponent \(e\ge3\). Retain its simple descendant rows that return to \(p\), and all their simple ancestors. For each retained root \(q_i\), let \(H_i>0\) be the number of returned units and \(A_i\) the product of even multipliers after removing those selected units. The distinct simple root trees are disjoint by uniqueness of the incoming valuation at a simple row. The total retained abundance is less than 2. Cancellation gives
\[
 \prod_i q_i> \tfrac12(\prod_i A_i)p^{\sum_i H_i}.
\]
Each root is at least as large as a returning row in its tree, which is at least \(2p-1>p+1\). Thus the distinct roots divide \((p^e+1)/(p+1)<p^{e-1}\). If there are \(k\ge1\) retained trees, then \(\prod_i A_i\ge2^k\). The lower bound therefore shows \(e-\sum_i H_i>1+(k-1)\log_p2\). At least two valuation units must therefore come from outside these simple descendant trees.

More generally, put \(d=2^{v_2(e)}\) and retain only root trees returning at least \(d\) units each. Their roots are prime and exceed \(p^d\) by individual cancellation and the abundance bound, so they cannot divide \(p^d+1\) (the only intervening integer is even). The same comparison against \((p^e+1)/(p^d+1)\) gives \(e-\sum_i H_i>d+(k-1)\log_p2\) if there are \(k\ge1\) such trees. This last assertion does not bound the combined return of the discarded trees.
