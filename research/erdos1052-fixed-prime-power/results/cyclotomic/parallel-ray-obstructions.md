# Restrictions on rational products of pure prime rays

Write a pure ray as \(p_{n+1}=2^{g_{n+1}}p_n-1\), with \(g_{n+1}\ge1\), and set \(s_0=0\), \(s_n=g_1+\cdots+g_n\). Define the mark word \(a_j=1\) if \(j=s_n\) for some \(n\ge1\), and \(a_j=0\) otherwise. Its binary value is \(x=\sum_{j\ge1}a_j2^{-j}\). Iteration of the recurrence gives
\[
\frac{p_n}{2^{s_n}}=p_0-\sum_{j\le s_n}a_j2^{-j}\longrightarrow\lambda=p_0-x.
\]
The ray abundance through \(p_n\) is \((p_0+1)2^{s_n}/p_n\), so rationality of the limiting abundance of several rays is equivalent to rationality of the product of their mantissas \(\lambda\). Each individual mantissa is irrational by `PrimeRayDeficit.lean`.

## Every ray eventually has one of two residue types

In the supplier forest only one ordinary prime can have a shift divisible by 3. If 3 is the distinguished prime, the finite 3-budget gives at most finitely many such shifts. Hence each pure tail can start sufficiently high that all endpoints are \(1\pmod3\) and exceed 5. The recurrence then makes each gap odd. For residues modulo 5, gap classes 1 and 3 modulo 4 give the following transitions, with a dash indicating a composite successor.

| Endpoint modulo 5 | Gap \(1\pmod4\) | Gap \(3\pmod4\) |
| --- | ---: | ---: |
| 1 | 1 | 2 |
| 2 | 3 | — |
| 3 | — | 3 |
| 4 | 2 | 1 |

Consequently, a ray eventually stays at 1 modulo 5 with every gap \(1\pmod4\), or at 3 modulo 5 with every gap \(3\pmod4\). It can move from the first type through residue 2 to the second at most once.

In particular, two rays with the same gap sequence from some aligned index must have the same eventual type. Their endpoint difference at aligned index \(n\) is the initial aligned difference multiplied by \(2^{s_n}\). Since the high endpoints agree modulo both 3 and 5, the initial aligned difference is divisible by 15. It is also even because both starting endpoints are odd. Thus a pair of aligned starts whose difference is outside \(30\mathbb Z\) cannot have a common infinite gap word.

## Rational affine relations between mark values

Suppose two or more pure prime rays have mark values \(x_1,\ldots,x_k\) that are rational affine functions of one of them, say \(x_i=u_i x_1+v_i\) with \(u_i,v_i\in\mathbb Q\). All \(u_i\) are nonzero by single-ray irrationality. This covers two mark words whose aligned difference is eventually periodic. A signed digit series with an eventually periodic word is rational by summing a geometric series. It also covers finitely many mark words whose tails are translations of the same word, since a translation multiplies its binary value by a power of 2 and changes an initial finite sum.

If \(\prod_i\lambda_i=R\in\mathbb Q\), then \(x_1\) solves the nonconstant polynomial
\[
\prod_{i=1}^k(p_{i,0}-v_i-u_iX)-R=0.
\]
It follows that each \(x_i\) is algebraic irrational. The following two classes are therefore excluded.

- If one mark word has block complexity \(P(m)\) with \(\liminf_{m\to\infty}P(m)/m<\infty\), its binary value is transcendental by Adamczewski and Bugeaud. The mark word is its binary expansion because the value is irrational. This covers aperiodic automatic and Sturmian mark words and does not require long gaps. [Adamczewski and Bugeaud, *On the complexity of algebraic numbers I*](https://annals.math.princeton.edu/2007/165-2/p04)
- Suppose for some \(\delta>0\), infinitely many gaps on one ray satisfy \(g_{n+1}\ge\delta s_n\). Its approximation error satisfies
  \[
  0<\frac{p_n}{2^{s_n}}-\lambda\le 2^{1-s_{n+1}}.
  \]
  The approximants are reduced since \(p_n\) is odd. Along the specified subsequence and for large \(n\), the right side is smaller than \((2^{s_n})^{-1-\delta/2}\), which is impossible for algebraic irrational \(\lambda\) by Ridout's theorem on approximation with denominators that are powers of 2. For synchronized rays, this improves the threshold from a next mark exceeding about the sum of the current marks to a next mark exceeding the current mark of one ray by any fixed positive proportion. [Ridout, *Rational approximations to algebraic numbers*](https://doi.org/10.1112/S0025579300001182)

Thus a rational product in the class of rationally affine mark values requires every mark word to satisfy \(P(m)/m\to\infty\) and every ray to satisfy \(g_{n+1}/s_n\to0\). These restrictions leave arbitrary unrelated mark words and synchronized words with high complexity and sublinear relative gaps open.

There is a separate exclusion for unrelated mark words recognized by automata. If each mark set is \(k_i\)-automatic and the integers \(k_i\) are pairwise multiplicatively independent, its generating function \(A_i(z)\) is \(k_i\)-Mahler. Apply Adamczewski and Faverjon's Theorem 1.1(ii) at the common point \(z=1/2\) over \(\mathbb Q\). All values \(A_i(1/2)=x_i\) are irrational, so the theorem makes them algebraically independent. The polynomial \(\prod_i(p_{i,0}-X_i)-R\) rules out a rational mantissa product in this case. This uses independence of the bases in which the indices are read by the automata, even though all mark series are evaluated at \(1/2\). [Adamczewski and Faverjon, *Mahler’s method in several variables and finite automata*](https://annals.math.princeton.edu/2026/204-2/p01)

## Limitation of a fixed residue sieve

For any finite set of odd sieve primes, one can construct two disjoint increasing sequences with the pure recurrence, individually irrational mantissas, bounded gaps, sieve survival at every endpoint, and an exact rational mantissa product with power-of-two numerator.

Let \(M\) be the product of the sieve primes and take \(\ell\) divisible by 4 and by the orders of 2 modulo those primes. Choose \(k>\ell\), \(C_1=(2^\ell-1)2^r>2^k\), and \(C_2=C_1(2^k+1)\). The binary digits of either \(C_i\) contain only runs of exactly \(\ell\) ones. Let \(d\) exceed both binary lengths and be divisible by the order of 2 modulo the odd part of \(C_1C_2\). Split the powers of two using the parity of their index and put
\[
\lambda_1=C_1\prod_{n\ge0,; n\text{ even}}(1+2^{-d2^n}),\qquad
\lambda_2=C_2\prod_{n\ge0,; n\text{ odd}}(1+2^{-d2^n}).
\]
For each factor, expanding the product selects distinct subset sums of the corresponding powers of two. Their exponents are spaced by at least \(d\), so the binary expansion of \(\lambda_i\) consists of nonoverlapping shifted copies of the digits of \(C_i\) and has integer part \(C_i\). The fractional word has infinitely many ones and arbitrarily long zero intervals. In fact an unused power \(2^n\) leaves a gap between sums of smaller powers, all below \(2^n\), and sums with a larger power, all at least \(2^{n+1}\). Thus both mantissas are irrational.

Set \(p_{i,0}=C_i+1\) and use as the mark word the bitwise complement of the fractional word of \(\lambda_i\). Its value is \(p_{i,0}-\lambda_i\). The first mark is at 1, and all later gaps are 1 or \(\ell+1\). Both gaps have \(2^g\equiv2\pmod M\), so the recurrence preserves the residue 1 modulo \(M\) from the starts. The normalized endpoints lie in \((C_i,C_i+1]\). The inequalities \((C_1+1)2^k<C_2<C_2+1<C_1 2^{k+1}\) ensure the two intervals remain disjoint under any dyadic alignment, so the endpoint sequences never meet.

Multiplying the two infinite products gives
\[
\lambda_1\lambda_2
=C_1C_2\prod_{n\ge0}(1+2^{-d2^n})
=\frac{C_1C_2\,2^d}{2^d-1}.
\]
The last equality follows by telescoping the identity \((1-x)(1+x)=1-x^2\) at \(x=2^{-d}\). The choice of \(d\) cancels the entire odd part of the numerator.

For the sieve \(\{3,5\}\), the choice \((C_1,C_2,d)=(240,15600,300)\) gives prime starts 241 and 15601, gaps 1 or 5, and product \(2^{308}/B\), where \(B=(2^{300}-1)/14625\) is odd and squarefree. Its prime factors are
\[
7,11,31,41,61,101,151,251,331,601,1201,1321,1801,4051,8101,
100801,63901,268501,10567201,1182468601,13334701,1133836730401.
\]
A second choice \((C_1,C_2,d)=(990,15390,4860)\) gives prime starts 991 and 15391 with disjoint prime downward closures \(\{31,991\}\) and \(\{3,5,7,13,19,37,15391\}\), respectively, counting each odd supplier exactly once. Their disjoint dyadic intervals follow from \(991\cdot8<15390<15391<990\cdot16\).

These are models of the recurrence with a fixed sieve in place of primality at all later endpoints. The rational product persists even with separately irrational mark values and the specified numerator form. A proof for actual prime rays must impose additional restrictions.
