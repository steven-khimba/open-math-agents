# Every unitary perfect number other than 6 has a simple non-Mersenne prime

Let \(n\) be unitary perfect, and let \(a=v_2(n)\). An odd prime is simple if its exponent in \(n\) is one. Except for \(n=6\), there is a simple odd prime in \(n\) which is not Mersenne. If \(a\ge3\), the smallest such prime \(q\) satisfies

\[
 q<28(a+1),\qquad
 q<11(a+1)\quad(a\ge4),\qquad
 q<8(a+1)\quad(a\ge6).
\]

These inequalities allow arbitrary repeated bases, exponents, and numbers of rows. The prime need not be outside the binary forest.

## Abundance of the remaining odd rows

The product of abundance factors from all Mersenne bases, even allowing every exponent to be one, is bounded above by

\[
 P=\frac43\frac87\frac{32}{31}\frac{128}{127}\frac{2047}{2045}.
\]

For this bound keep the first four possible indices \(2,3,5,7\) and allow every integer index \(d\ge11\) in the tail. The sum of \(1/(2^d-1)\) over the tail is at most \(2/2047\). The logarithm of its abundance product is bounded by the same sum, and \(\exp(t)\le1/(1-t)\) for \(0\le t<1\).

For non-Mersenne repeated bases the exponents are at least two. The logarithm of their abundance product is thus bounded above by

\[
 S=\sum_{p\in\{5,11,13,17,19,23,29,37,41,43,47,53,59,61\}}\frac1{p^2}+\frac1{124}.
\]

The listed primes are exactly the non-Mersenne odd primes through 61. The midpoint inequality for the convex function \(x\mapsto x^{-2}\) bounds the remaining sum over all odd integers \(j\ge63\) by \(\tfrac12\int_{62}^{\infty}x^{-2}\,dx=1/124\). It follows that the combined abundance of all odd rows except simple non-Mersenne rows is at most \(U=P/(1-S)<16/9\).

If \(a\ge3\), the binary abundance is at most \(9/8\), and hence these factors alone fall short of two. For a quantitative bound let \(x=2/((1+2^{-a})U)>1\). The simple non-Mersenne abundance is at least \(x\). Its logarithm is at most \((a+1)/q\), since the dyadic cost identity gives at most \(a+1\) odd rows. On the other hand \(\log x\ge2(x-1)/(x+1)\), as follows by differentiating the difference. At \(a=3,4,6\) this lower bound exceeds respectively \(1/28,1/11,1/8\) by exact rational arithmetic, and it increases with \(a\).

## Small binary exponents

If \(a=1\), the seed \(2^a+1=3\) forces the base 3. An odd exponent at 3 uses both available dyadic units, and the abundance equation forces \(n=6\). An even exponent at 3 leaves only one further odd row. Its combined odd abundance with 3 is at most \((10/9)(6/5)=4/3\), attained only at \(3^2\) and 5, so a further row must be the simple non-Mersenne prime 5.

If \(a=2\), the seed forces 5. If 5 is repeated it has abundance at most \(26/25\), with cost one. There are at most two other odd rows. One row contributes at most \(4/3\), or two rows each have cost one and values at least 9 and 13 in order, since their values are \(1\bmod4\) and their bases differ from 5. In either case the resulting odd abundance is less than the required \(8/5\). So 5 is simple.

The case \(a=0\) cannot occur for a unitary perfect number: if \(n\) were odd then the valuation of its successor product would require exactly one odd prime-power component, whose abundance is less than two.
